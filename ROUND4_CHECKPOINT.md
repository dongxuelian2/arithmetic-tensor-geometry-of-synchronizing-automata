# Round 4 Checkpoint & Tomorrow Restart Archive

**Paused at:** 2026-12-16 23:30 (UTC+8)  
**Git branch:** `research/round4-unified-theorem-transfer` (branched cleanly from `research/round3-unified-atg-theory`)  
**Baseline verification:** `py -3 src/verify_theorems.py` — **ALL 24 VERIFICATION SUITES PASSED**

---

## 1. Environment, Secrets & Quota Snapshot

- **Python executable:** Always use `py -3` on this Windows host (`Python 3.13.1`, with `openai`, `httpx`, `aiohttp`, `numpy`, `scipy`, `sympy`, `networkx`, `z3`, `mpmath`). Do **not** use bare `python` (resolves to a broken Cygwin shim).
- **Untracked local files (`.gitignore`d):**
  - `.env.local` — holds `STEP5_API_KEY`, `STEP5_BASE_URL`, `STEP5_COST_URL` (loaded automatically by `tools/step5_orchestrator.py`; never committed or logged).
  - `.round4_workspace/` — holds calibration results, Step 4 verification scripts, `make_wave1_manifest.py`, `wave1_tasks.json` (48 workers), `wave1/Wxx/` partial outputs, and `verify_wave1/` scripts.
- **Tracked orchestrator:** [`tools/step5_orchestrator.py`](tools/step5_orchestrator.py) (patched with truncation guard: if `content_chars == 0`, status is recorded as `truncated_no_content` so resume automatically retries it).
- **Step 5 API Quota Snapshot (after clean stop of all processes):**
  - **Used:** `21.6526 / 1000.0000 CNY` (**`978.3474 CNY` remaining**, ~97.8% budget available)
  - **Calls:** `45` total (`26` success, `19` failed/transient retries)
  - **Tokens:** `1,199,796` total (`86,031` input, `1,113,765` output, `1,056,637` reasoning)

---

## 2. Step 5 API Calibration & Engineering Lessons

Tested `step-5` (`https://co.air-outer.com/v1`) on a non-trivial SNF proof (`SNF(C_m^2) = diag(1,...,1,m^2)`):

| Config | Parameters | Status | Latency | Reasoning Tokens | Content Chars |
| --- | --- | --- | --- | --- | --- |
| `A_default` | `max_tokens=16384` (no `reasoning_effort`) | `ok` | 32.57s | 4,487 | 898 |
| `B_high` | `max_tokens=16384, reasoning_effort="high"` | `ok` | 9.91s | 794 | 977 |
| `C_xhigh` | `max_tokens=32768, reasoning_effort="xhigh"` | `ok` | 14.12s | 1,350 | 876 |
| `D_max_64k` | `max_tokens=64000, reasoning_effort="max"` | `ok` | 91.39s | 10,929 | 932 |

**Critical Operational Lesson from Wave 1:**
Running hard open-problem prompts at `reasoning_effort="xhigh"` / `"max"` caused **7 of 20 completed workers** (`W02, W05, W06, W26, W28, W43, W46`) to spend all `64,000` output tokens on `reasoning_content` (`content_chars=0`, `finish_reason="length"`).
- **Fix applied:** `tools/step5_orchestrator.py` now marks empty-content completions as `truncated_no_content` and refuses to skip them on resume.
- **Tomorrow recommendation:** Resume Wave 1 using `--reasoning-effort high` (or omit `--reasoning-effort` to use `step-5`'s default medium/adaptive budget, which still allocates ~4.5K–50K reasoning tokens without exhausting 64K before emitting the answer), and inspect/override per-task `"reasoning_effort"` in `.round4_workspace/wave1_tasks.json` for any task hardcoded to `"max"`/`"xhigh"`.

---

## 3. Verified Phase 1 Mathematical Breakthroughs (Gemini + SymPy/Exact Checks)

All items below were computed and verified independently in Phase 1 (scripts preserved in `.round4_workspace/`):

1. **Open Problem 9(1) — Exact Closed Form for $\mathbf{1}^T N_2(\mathcal C_n)\mathbf{1}$ & $\mathbb E[T_{\text{reset}}(\mathcal C_n)]$ (`[Proved Symbolically]` / `[Computational Evidence]`):**
   - Discovered and proved (verified symbolically in SymPy and against exact `Fraction` linear solves for $n = 2..11$ in `W10` + Gemini probes):
     $$E_{\mathcal C_n}(\{t, t+d\}) = 2d\bigl(2n(n-1) - (2n-1)d\bigr) - 2t \qquad (1 \le d \le n-1,\; 0 \le t \le n-1-d),$$
     yielding the exact total pair-merge sum
     $$\mathbf 1^T N_2(\mathcal C_n)\mathbf 1 = \frac{n(n-1)^2(2n^2 + n - 4)}{6},$$
     and exact maximum pair-merge time $M_n = \frac{n^2(2n-3)}{2}$ (even $n$) / $\frac{(n-1)^2(2n+1)}{2}$ (odd $n$).
   - Verified via exact `Fraction` subset-chain solves ($n = 2..8$) that:
     $$\mathbb E[T_{\text{reset}}(\mathcal C_n)] = \frac{2}{3}(n-1)(n+1)(2n-3),$$
     and verified for $n = 3..6$ that every cyclic interval $I_{0,k} = \{0, \dots, k-1\}$ obeys the exact telescoping identity $\mathbb E[T_{\text{reset}}(I_{0,k})] = \mathbb E[T_{\text{reset}}(\mathcal C_n)] - \mathbb E[T_{\text{reset}}(\mathcal C_{n-k+1})]$. (Remaining: write down the formal inductive/martingale proof of this telescoping law for all $n$.)

2. **Open Problem 9(2) — Exponential $(1 - \rho_2)^{-1}$ Lower Bound (`[Proved Unconditionally]`):**
   - Refuted $(1 - \rho_2(\mathcal A))^{-1} = O(n^3)$ for strongly connected synchronizing binary DFAs!
   - Both `Doubleton(m)` and `ShortRet(m)` ($n = 2m$) exhibit exponential scaling (`ShortRet(9)`, $n=18$: $(1-\rho_2)^{-1} = 152,900.72$; `Doubleton(9)`, $n=18$: $93,102.51$).
   - **6-line unconditional proof on `Doubleton(m)`:** Every word $w \in \{u, h\}^L$ avoiding the contiguous factor $h^m$ preserves the set $\Omega_0 = \{\{x,y\} \subset \{0,\dots,m-1\} : x \ne y\}$ without merging, giving $\rho_2(\text{Doubleton}_m) \ge \lambda_m / 2 \ge 1 - 2^{-(m+1)}$, hence $(1 - \rho_2(\text{Doubleton}_m))^{-1} \ge 2^{n/2}$ (in fact $\ge 2^{n/2 + 1} - O(1)$).

3. **Audit Target 1 (`Thm 16.2`, $\mathcal P_{p,k}$):**
   - Confirmed `Lemma 16.2` is sound, and $\mathcal P_{p,k}$ achieves global $\tau_1^{\mathbb Q} = \sup_\ell \tau_1^{\mathbb F_\ell} = \tau_1^{\mathbb Z/p^k\mathbb Z} = 1 < 2 = \tau_1^{\mathbb Z/p^{k+1}\mathbb Z} = \tau_1^{\mathbb Z}$ for tested $(p, k) \in \{(2,1), (2,2), (2,3), (3,1), (3,2), (5,1)\}$.
   - Repaired the buggy "unit columns $I_{m+1}$ at depth 2" claim: proved explicitly for all $m = p^k \ge 2$ that $(a_0 a_{m+3})^{-1}(0) = \{m + 2\}$ is an exact depth-2 singleton, which together with depth-1 preimages spans $\mathbb Z^n$ integrally. Also confirmed `max_pair_dist = 2` (and `W01` found a length-4 reset word).

4. **Audit Target 2 (`Thm 17.3(2)`, $-\Delta_*|_V \succ 0$ on $\mathcal C_n$):**
   - Discovered exact analytical structure of the Perron eigenvector $v$ of $B_2(\mathcal C_n)$: $v_{\{i,j\}} = c\, r^{(i+j)/2}\sin((j-i)\theta)$ ($0 \le i < j \le n-1$, $r = 2\rho_2 - 1$, zero phase $\phi = 0$ to $10^{-15}$).
   - Identified $\sin(|i-j|\theta) = \frac{1}{2}|e^{2ii\theta} - e^{2ij\theta}|$ (strictly conditionally negative definite by Schoenberg's theorem!), giving $-S$ exact signature $(n-1, 1, 0)$ and $\mathbf 1^T (-S)^{-1}\mathbf 1 < 0$. Verified for all $n = 3..25$ that $w^T(-S)^{-1}w < 0$ ($w = D_r^{-1}\mathbf 1$) and $\lambda_{\min}(-\Delta_*|_V) > 0$ (which automatically implies $\det(C_{2,L}(\mathcal C_n)) \ne 0$ for large $L$).

5. **Audit Target 3 (`Thm 14.1(3)`, Bockstein Criterion):**
   - Tested on `PurePP_n6`, `P_{2,1}`, `P_{2,2}`, `P_{3,1}`: in `P_{2,2}` (`D_min = 4`, `SNF = 16`), $2\omega$ has components in $2^{-3}\mathbb Z/\mathbb Z$ with $\varepsilon(2\omega) = 1/2$ of order $2$, pinning down the exact Bockstein/Pontryagin formulation over $p^{-e}\mathbb Z/\mathbb Z$.

6. **Audit Target 4 (`Note 18 §3`) & `TwoBlock` Degree-2 Ranks:**
   - Confirmed `Note 18 §3` line 76 has an inverted direction: as $h - t$ decreases ($7 \to 0$ on `TwoBlock(4,2,1)`), $|E(P_{h-t})|$ decreases ($13 \to 0$) and $\dim \mathcal L_{h-t}(\mathcal A)$ **expands** ($32 \to 45$), not shrinks.
   - Observed `TwoBlock(4,2,1)` and `TwoBlock(5,2,1)` share identical `|E|`, `imgs`, `rk1`, `rk2` trajectories (`rk1 = t + 1`, `rk2 = 1,2,3,4,6,9,13,19`).

7. **Audit Target 5 (`Note 17 §1`, $C(n,k)$ Homotopy):**
   - Verified for all $3 \le n \le 8, 2 \le k < n$ that $C(n,k)$ equals the nerve of $n$ evenly spaced open arcs of angular length $\frac{2\pi(k-1/2)}{n}$ on $S^1$, bridging directly to Kozlov (1999) and Adamaszek (2012 *JCTA*, 2013 *Israel J. Math.*) / Adamaszek–Adams (2017 *Pacific J. Math.*).

---

## 4. Wave 1 Worker Ledger (48 Workers in `.round4_workspace/wave1_tasks.json`)

### A. Verified Confirmed (`[VERIFIED-CONFIRMED]` — 5 workers checked by `.round4_workspace/verify_wave1/`)
- **`W10`** (Squad 2): Closed-form exact formula for $E_{\mathcal C_n}(\{i, j\})$, $M_n$, and $\mathbf 1^T N_2(\mathcal C_n)\mathbf 1 = \frac{n(n-1)^2(2n^2+n-4)}{6}$. Verified exact against `Fraction` linear solves for $n=2..11$ (`verify_w10_w47.py`).
- **`W16`** (Squad 2): Explicit 3-state strongly connected synchronizing DFA attaining exact Wielandt equality $\rho(E_2^{\text{signed}}) = \rho(B_2) = \frac{1+\sqrt{17}}{2}$ via diagonal gauge conjugation $E_2 = -D B_2 D$, plus critical-SCC phase-coboundary characterization. Verified exact (`verify_w16_w35.py`).
- **`W24`** (Squad 3): Exact per-state `tau_r^Q` and `rt_q` profiles plus explicit degree-3/4/5/6 preimage separation witnesses for `CPR4` and `Kari6`. Verified exact (`verify_w24.py`).
- **`W35`** (Squad 5): Explicit 4-state 4-letter strongly connected synchronizing DFA (`rt=2`) with **zero** pairwise mod-2 rank drops ($\operatorname{SNF}(M_u M_v^T) = [1, 1]$ for all 3 pairs) yet a **genuine 3-way mod-2 rank drop** in $\Delta_{\mathcal A}^{(3)}(a,b,c)$ ($\operatorname{SNF}(F_1) = [1, 1, 2]$, $\operatorname{rank}_{\mathbb Q}=3 > 2=\operatorname{rank}_{\mathbb F_2}$). Verified exact (`verify_w16_w35.py`).
- **`W47`** (Squad 6): Degree-2 Reynolds anchor projection $\mathcal R_H(\mathcal I_{\le 2})$ and stochastic lift $K_f$ separating collision weights ($f = [0,1,1,3]$ gives $K_f(H_2) = \frac{1}{3}H_1 + \frac{2}{3}H_2$). Verified exact (`verify_w10_w47.py`).

### B. Completed Responses Pending Independent Verification (`[STEP5-PENDING-VERIFICATION]` — 8 workers)
- **`W01`** (Squad 1): Audit of `Thm 16.2` ($\mathcal P_{p,k}$) — confirms Lemma 16.2, flags the 2 proof gaps (depth-2 spanning + synchronizability), proposes a length-4 reset word (check tomorrow!).
- **`W07`** (Squad 1): Line-by-line audit of `Notes 06–09` — raises 9 concrete repair items (cone homogenization in Note 08, no-stall lemma & $r-2$ in Cor 8.3, non-strict Thm 9.2, invariant basis fix in Note 09, etc.).
- **`W14`** (Squad 2): Tropical-to-Spectral transfer via tail/first-passage generating function vs full resolvent pole at $t = 1/k$.
- **`W27`** (Squad 4): Claims $\tau_1^{\mathbb F_p}(A, q) \le n - 1$ whenever $\tau_1^{\mathbb Q}(A, q) < \infty$ (via Krylov dimension stabilization in $\mathbb F_p^n$, ruling out $\Omega(n^2)$ gaps and tightening `Thm 16.4` to $\Delta_1(n) = \Theta(n)$). Verify edge cases tomorrow!
- **`W32`** (Squad 4): SNF & Bockstein cokernel invariants (`(C_L, x_L)` vs $\operatorname{Tor}(C_L)$ alone) and exact functoriality scope under congruences/products.
- **`W33`** (Squad 5): Intrinsic unconditional axioms for Automaton-Native ATG on $\Delta_{\mathcal A, \mu}^{(r)}$ (distinguishing suffix-monotone entropies from non-monotone adelic deficits).
- **`W38`** (Squad 5): Quantitative geometric-cost-to-synchronization-length bounds and entropy-vs-pair-merge barrier diagnosis.
- **`W48`** (Squad 6): Recovery audit of `F01`–`F08` under restricted DFA classes (identifying gaps in generic blanket claims).

### C. Truncated at 64K Reasoning Tokens (`content_chars=0`, `reasoning.txt` preserved — 7 workers)
- `W02, W05, W06, W26, W28, W43, W46`.
- Note: These now have `"status": "truncated_no_content"` behavior via the patched orchestrator (or overwrite their `meta.json` / run with `--force` or let the updated script check `content_chars == 0`; note their existing `meta.json` from before the patch still says `"status": "ok"` with `"content_chars": 0`, which the patched resume check in `tools/step5_orchestrator.py` already refuses to skip!).

### D. Remaining Unstarted Wave 1 Workers (28 workers)
- `W03, W04, W08, W09, W11, W12, W13, W15, W17, W18, W19, W20, W21, W22, W23, W25, W29, W30, W31, W34, W36, W37, W39, W40, W41, W42, W44, W45`.

---

## 5. Tomorrow's Exact Restart Playbook

1. **Lower per-task `"reasoning_effort": "max"`/`"xhigh"` overrides in `.round4_workspace/wave1_tasks.json` to `"high"`** (optional 1-liner in Python so none of the 35 remaining/truncated workers exhaust 64K reasoning tokens with empty `content`), then run **one command** to auto-resume the remaining 35 Wave 1 workers (13 already-complete workers are skipped automatically):
   ```powershell
   cd E:\math\arithmetic-tensor-geometry-of-synchronizing-automata
   py -3 tools/step5_orchestrator.py --manifest .round4_workspace/wave1_tasks.json --out-dir .round4_workspace/wave1 --concurrency 48 --max-tokens 64000 --reasoning-effort high
   ```
2. **Spawn/run `step5-research-coordinator`** to verify all 48 Wave 1 outputs (`verify_wave1/`) and produce `.round4_workspace/wave1_digest.md`.
3. **Verify & formalize Phase 1 + Wave 1 discoveries** (e.g., $\mathcal C_n$ $\mathbb E[T_{\text{reset}}]$ proof, `Doubleton(m)` exponential $(1-\rho_2)^{-1}$, `W35` 3-way arithmetic rank drop, `W16` Wielandt equality, `W27` $\tau_1^{\mathbb F_p} \le n-1$, and all Rounds 1–3 audit fixes).
4. **Design and run Wave 2** (48+ targeted Step 5 workers using the remaining ~978 CNY quota) focusing on the highest-leverage breakthroughs from Wave 1 (theorem-transfer bridges, `TwoBlock`/Problem 4 degree-2/4 budgets, Conjecture 5.1 & Problem 6(2), and remaining Problem 3 binary/global sub-questions).
5. **Write formal Round 4 notes (`notes/19+`), update `src/`, expand `src/verify_theorems.py`, update `THEORY_INDEX.md` & `RESEARCH.md`, run full security/verification checks, and submit PR.**
