"""Reusable asynchronous 48-worker Step 5 research orchestrator.

Reads API credentials strictly from environment variables or a local untracked
``.env.local`` file. Never writes secrets to logs, task records, or outputs.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import random
import time
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

from openai import APIConnectionError, APIError, APITimeoutError, AsyncOpenAI, RateLimitError


DEFAULT_BASE_URL = "https://co.air-outer.com/v1"
DEFAULT_COST_URL = "https://co.air-outer.com/desk/v2/open/cost"
QUOTA_HARD_STOP_CNY = 930.0


def load_env_local(repo_root: Path) -> None:
    """Load key=value pairs from .env.local into os.environ without overwriting."""
    env_file = repo_root / ".env.local"
    if not env_file.exists():
        return
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        os.environ.setdefault(key.strip(), val.strip())


def fetch_quota_used_cny(cost_url: str, api_key: str) -> Optional[Dict[str, Any]]:
    """Query the StepThesis quota endpoint and return usage summary."""
    req = urllib.request.Request(cost_url, headers={"Authorization": f"Bearer {api_key}"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        usages = payload.get("data", {}).get("usages", [])
        if usages:
            u = usages[0]
            return {
                "used": float(u.get("used", 0.0)),
                "total": float(u.get("total", 1000.0)),
                "total_calls": u.get("total_calls", 0),
                "total_tokens": u.get("total_tokens", 0),
                "output_tokens": u.get("output_tokens", 0),
                "reasoning_tokens": u.get("reasoning_tokens", 0),
            }
    except Exception:
        return None
    return None


class AdaptiveGate:
    """Dynamic concurrency controller reacting to rate limits and transient errors."""

    def __init__(self, max_concurrency: int, min_concurrency: int = 12) -> None:
        self.max_concurrency = max(1, max_concurrency)
        self.min_concurrency = min(self.max_concurrency, max(1, min_concurrency))
        self.current_limit = self.max_concurrency
        self.active = 0
        self.consecutive_ok = 0
        self._cond = asyncio.Condition()

    async def acquire(self) -> None:
        async with self._cond:
            await self._cond.wait_for(lambda: self.active < self.current_limit)
            self.active += 1

    async def release(self) -> None:
        async with self._cond:
            self.active = max(0, self.active - 1)
            self._cond.notify_all()

    async def record_success(self) -> None:
        async with self._cond:
            self.consecutive_ok += 1
            if self.consecutive_ok >= 10 and self.current_limit < self.max_concurrency:
                self.current_limit = min(self.max_concurrency, self.current_limit + 8)
                self.consecutive_ok = 0
                self._cond.notify_all()

    async def record_backoff(self) -> int:
        async with self._cond:
            self.consecutive_ok = 0
            self.current_limit = max(self.min_concurrency, self.current_limit // 2)
            return self.current_limit


EFFORT_FALLBACK_LADDER: List[Optional[str]] = ["max", "xhigh", "high", "medium", None]


def _downgrade_effort(current: Optional[str]) -> Optional[str]:
    if current in EFFORT_FALLBACK_LADDER:
        idx = EFFORT_FALLBACK_LADDER.index(current)
        if idx + 1 < len(EFFORT_FALLBACK_LADDER):
            return EFFORT_FALLBACK_LADDER[idx + 1]
    return None


async def run_worker(
    task: Dict[str, Any],
    client: AsyncOpenAI,
    gate: AdaptiveGate,
    out_dir: Path,
    default_model: str,
    default_max_tokens: int,
    default_reasoning_effort: Optional[str],
    override_effort: Optional[str],
    max_retries: int,
    force: bool,
    stop_event: asyncio.Event,
) -> Dict[str, Any]:
    worker_id = str(task["worker_id"])
    wdir = out_dir / worker_id
    wdir.mkdir(parents=True, exist_ok=True)
    meta_path = wdir / "meta.json"
    resp_path = wdir / "response.md"
    reas_path = wdir / "reasoning.txt"
    task_path = wdir / "task.json"

    # Never copy secrets into task.json
    safe_task = {k: v for k, v in task.items() if "key" not in k.lower() and "secret" not in k.lower()}
    task_path.write_text(json.dumps(safe_task, indent=2, ensure_ascii=False), encoding="utf-8")

    if not force and meta_path.exists() and resp_path.exists():
        try:
            prev = json.loads(meta_path.read_text(encoding="utf-8"))
            if (
                prev.get("status") == "ok"
                and prev.get("content_chars", 0) > 0
                and resp_path.stat().st_size > 0
            ):
                return prev
        except Exception:
            pass

    model = task.get("model", default_model)
    max_tokens = int(task.get("max_tokens", default_max_tokens))
    reasoning_effort: Optional[str] = (
        override_effort if override_effort is not None else task.get("reasoning_effort", default_reasoning_effort)
    )
    if isinstance(reasoning_effort, str) and reasoning_effort.lower() in ("none", "default", ""):
        reasoning_effort = None
    messages: List[Dict[str, str]] = []
    if task.get("system_prompt"):
        messages.append({"role": "system", "content": str(task["system_prompt"])})
    messages.append({"role": "user", "content": str(task["user_prompt"])})

    last_err = ""
    last_truncated = False
    t_start = time.time()
    for attempt in range(1, max_retries + 1):
        if stop_event.is_set():
            meta = {
                "worker_id": worker_id,
                "squad": task.get("squad", ""),
                "title": task.get("title", ""),
                "status": "halted_quota",
                "attempts": attempt - 1,
                "elapsed_s": round(time.time() - t_start, 2),
            }
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            return meta

        await gate.acquire()
        try:
            kwargs: Dict[str, Any] = {
                "model": model,
                "messages": messages,
                "max_tokens": max_tokens,
            }
            if reasoning_effort:
                kwargs["reasoning_effort"] = reasoning_effort

            resp = await client.chat.completions.create(**kwargs)
            choice = resp.choices[0]
            msg = choice.message
            content = msg.content or ""
            reasoning_content = getattr(msg, "reasoning_content", None) or ""
            usage = resp.usage
            rtok = getattr(getattr(usage, "completion_tokens_details", None), "reasoning_tokens", None)

            if len(content.strip()) == 0:
                last_truncated = True
                (wdir / f"reasoning_truncated_attempt{attempt}.txt").write_text(reasoning_content, encoding="utf-8")
                next_effort = _downgrade_effort(reasoning_effort)
                print(
                    f"[{worker_id}] attempt {attempt}/{max_retries} truncated (content_chars=0, effort={reasoning_effort}); "
                    f"downgrading effort->{next_effort}"
                )
                reasoning_effort = next_effort
                if attempt < max_retries:
                    await asyncio.sleep(random.uniform(0.3, 1.0))
                    continue

                resp_path.write_text(content, encoding="utf-8")
                reas_path.write_text(reasoning_content, encoding="utf-8")
                meta = {
                    "worker_id": worker_id,
                    "squad": task.get("squad", ""),
                    "title": task.get("title", ""),
                    "status": "truncated_no_content",
                    "model": model,
                    "reasoning_effort": reasoning_effort,
                    "attempts": attempt,
                    "elapsed_s": round(time.time() - t_start, 2),
                    "finish_reason": choice.finish_reason,
                    "prompt_tokens": getattr(usage, "prompt_tokens", None),
                    "completion_tokens": getattr(usage, "completion_tokens", None),
                    "reasoning_tokens": rtok,
                    "content_chars": 0,
                    "reasoning_chars": len(reasoning_content),
                }
                meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
                return meta

            resp_path.write_text(content, encoding="utf-8")
            reas_path.write_text(reasoning_content, encoding="utf-8")
            await gate.record_success()

            meta = {
                "worker_id": worker_id,
                "squad": task.get("squad", ""),
                "title": task.get("title", ""),
                "status": "ok",
                "model": model,
                "reasoning_effort": reasoning_effort,
                "attempts": attempt,
                "elapsed_s": round(time.time() - t_start, 2),
                "finish_reason": choice.finish_reason,
                "prompt_tokens": getattr(usage, "prompt_tokens", None),
                "completion_tokens": getattr(usage, "completion_tokens", None),
                "reasoning_tokens": rtok,
                "content_chars": len(content),
                "reasoning_chars": len(reasoning_content),
            }
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            return meta
        except (RateLimitError, APITimeoutError, APIConnectionError, APIError, Exception) as exc:
            last_err = f"{type(exc).__name__}: {exc}"
            new_lim = await gate.record_backoff()
            backoff = min(60.0, (2.0 ** min(attempt, 5)) + random.uniform(0.2, 2.0))
            print(f"[{worker_id}] attempt {attempt}/{max_retries} failed ({type(exc).__name__}); "
                  f"limit->{new_lim}, sleep {backoff:.1f}s")
            await asyncio.sleep(backoff)
        finally:
            await gate.release()

    meta = {
        "worker_id": worker_id,
        "squad": task.get("squad", ""),
        "title": task.get("title", ""),
        "status": "truncated_no_content" if last_truncated else "failed",
        "attempts": max_retries,
        "elapsed_s": round(time.time() - t_start, 2),
        "error": last_err[:500],
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return meta


async def orchestrate(args: argparse.Namespace) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    load_env_local(repo_root)

    api_key = os.environ.get("STEP5_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("STEP5_API_KEY missing. Set it in environment or .env.local.")
    base_url = os.environ.get("STEP5_BASE_URL", DEFAULT_BASE_URL).strip()
    cost_url = os.environ.get("STEP5_COST_URL", DEFAULT_COST_URL).strip()

    manifest_path = Path(args.manifest).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    tasks: List[Dict[str, Any]] = manifest["tasks"] if isinstance(manifest, dict) else manifest

    out_dir = Path(args.out_dir).resolve() if args.out_dir else manifest_path.parent / manifest_path.stem.replace("_tasks", "")
    out_dir.mkdir(parents=True, exist_ok=True)

    quota_before = fetch_quota_used_cny(cost_url, api_key)
    print(f"Starting Step 5 orchestrator: {len(tasks)} tasks, concurrency={args.concurrency}, "
          f"max_tokens={args.max_tokens}, reasoning_effort={args.reasoning_effort}, override_effort={args.override_effort}")
    if quota_before:
        print(f"Quota before run: {quota_before['used']:.2f} / {quota_before['total']:.2f} CNY")
        if quota_before["used"] >= QUOTA_HARD_STOP_CNY:
            print("Quota hard-stop reached before launch; aborting.")
            return 2

    client = AsyncOpenAI(api_key=api_key, base_url=base_url, timeout=600.0, max_retries=0)
    gate = AdaptiveGate(max_concurrency=args.concurrency, min_concurrency=12)
    stop_event = asyncio.Event()

    coros = [
        run_worker(
            task=t,
            client=client,
            gate=gate,
            out_dir=out_dir,
            default_model=args.model,
            default_max_tokens=args.max_tokens,
            default_reasoning_effort=args.reasoning_effort,
            override_effort=args.override_effort,
            max_retries=args.max_retries,
            force=args.force,
            stop_event=stop_event,
        )
        for t in tasks
    ]

    results: List[Dict[str, Any]] = []
    completed = 0
    for fut in asyncio.as_completed(coros):
        res = await fut
        results.append(res)
        completed += 1
        print(f"[{completed}/{len(tasks)}] {res['worker_id']} ({res.get('squad','')}) -> {res['status']} "
              f"in {res.get('elapsed_s',0)}s | ctok={res.get('completion_tokens')} rtok={res.get('reasoning_tokens')}")
        if completed % 10 == 0:
            q = fetch_quota_used_cny(cost_url, api_key)
            if q:
                print(f"  [Quota check @ {completed}] used={q['used']:.2f} / {q['total']:.2f} CNY")
                if q["used"] >= QUOTA_HARD_STOP_CNY:
                    print("  [Quota Guard] Hard-stop threshold reached; halting remaining dispatches.")
                    stop_event.set()

    await client.close()
    quota_after = fetch_quota_used_cny(cost_url, api_key)
    results.sort(key=lambda r: r["worker_id"])

    summary = {
        "manifest": str(manifest_path),
        "out_dir": str(out_dir),
        "total_tasks": len(tasks),
        "ok_count": sum(1 for r in results if r["status"] == "ok"),
        "truncated_count": sum(1 for r in results if r["status"] == "truncated_no_content"),
        "failed_count": sum(1 for r in results if r["status"] == "failed"),
        "halted_count": sum(1 for r in results if r["status"] == "halted_quota"),
        "total_prompt_tokens": sum((r.get("prompt_tokens") or 0) for r in results),
        "total_completion_tokens": sum((r.get("completion_tokens") or 0) for r in results),
        "total_reasoning_tokens": sum((r.get("reasoning_tokens") or 0) for r in results),
        "quota_before": quota_before,
        "quota_after": quota_after,
        "workers": results,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Finished: {summary['ok_count']}/{summary['total_tasks']} ok, "
          f"truncated={summary['truncated_count']}, failed={summary['failed_count']}, "
          f"ctok={summary['total_completion_tokens']}, rtok={summary['total_reasoning_tokens']}")
    if quota_after:
        print(f"Quota after run: {quota_after['used']:.2f} / {quota_after['total']:.2f} CNY")
    return 0 if (summary["failed_count"] == 0 and summary["truncated_count"] == 0) else 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Asynchronous Step 5 parallel research orchestrator.")
    parser.add_argument("--manifest", required=True, help="Path to wave tasks JSON manifest.")
    parser.add_argument("--out-dir", default=None, help="Output directory for per-worker artifacts.")
    parser.add_argument("--concurrency", type=int, default=48, help="Initial maximum concurrency.")
    parser.add_argument("--model", default="step-5", help="Model name.")
    parser.add_argument("--max-tokens", type=int, default=32768, help="Max output tokens.")
    parser.add_argument("--reasoning-effort", default=None, help="Default reasoning_effort if task omits it.")
    parser.add_argument("--override-effort", default=None, help="Force reasoning_effort for all tasks (use 'none' to omit).")
    parser.add_argument("--max-retries", type=int, default=5, help="Retries per worker.")
    parser.add_argument("--force", action="store_true", help="Re-run already completed workers.")
    args = parser.parse_args()
    raise SystemExit(asyncio.run(orchestrate(args)))


if __name__ == "__main__":
    main()
