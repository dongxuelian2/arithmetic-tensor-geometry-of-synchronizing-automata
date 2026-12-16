"""Reproducible computational experiments for Round 1."""

from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter
from typing import Any, Dict, List

import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT_DIR, "src")
RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
sys.path.insert(0, SRC_DIR)

from arithmetic_invariants import (
    co_synchronization_matrices,
    matrix_adelic_upper_bound,
    pair_contraction_spectral_radius,
    transition_lattice_profile,
)
from automata import (
    cerny,
    cpr4,
    enumerate_canonical_binary_sync,
    exact_rt,
    kari6,
)
from tensor_krylov import tau_spectrum


def run_cerny_spectrum() -> Dict[str, Any]:
    print("Running Experiment 1: Cerny spectrum & scaling...")
    data: Dict[str, Any] = {"families": [], "rho2_scaling": [], "c2_adelic": []}

    for n in [3, 4, 5, 6]:
        trans = cerny(n)
        include_Z = n <= 5
        spec = tau_spectrum(trans, max_r=min(4, n), primes=(2, 3, 5), include_Z=include_Z)
        compute_snf = n <= 5
        prof = transition_lattice_profile(trans, max_length=2 * n - 2, compute_snf=compute_snf)
        target_dim = n * n - n + 1
        L_Q = next(e["L"] for e in prof if e["rank_Q"] == target_dim)
        L_Z = None
        if compute_snf:
            L_Z = next(
                e["L"] for e in prof if e["rank_Q"] == target_dim and e["snf_nontrivial"] == []
            )
        data["families"].append(
            {
                "n": n,
                "rt": spec["rt"],
                "L_Q": L_Q,
                "L_Z": L_Z,
                "tau_Q": spec["tau_Q"],
                "tau_Fp": spec["tau_Fp"],
                "tau_Z": spec["tau_Z"],
                "sigma_Q": spec["sigma_Q"],
                "per_state_q0": spec["per_state"][0],
            }
        )

    for n in range(3, 25):
        rho2 = pair_contraction_spectral_radius(cerny(n))
        gap = 1.0 - rho2
        data["rho2_scaling"].append(
            {
                "n": n,
                "rho_2": round(rho2, 8),
                "gap": round(gap, 8),
                "n3_times_gap": round((n ** 3) * gap, 6),
            }
        )

    for n in [3, 4, 5]:
        mats = co_synchronization_matrices(cerny(n), max_length=8)
        rows = []
        for L in range(1, len(mats)):
            C = mats[L]
            S = smith_normal_form(Matrix(C.tolist()))
            snf = [abs(int(S[i, i])) for i in range(n) if S[i, i] != 0]
            loss1, oai1, sharp1 = matrix_adelic_upper_bound(C.tolist(), lam=1.0)
            frob_sq = sum(int(x) ** 2 for row in C.tolist() for x in row)
            det_abs = abs(int(Matrix(C.tolist()).det()))
            slope_gap = (0.5 * math.log(frob_sq) - (1.0 / n) * math.log(det_abs)) / L
            rows.append(
                {
                    "L": L,
                    "snf": snf,
                    "adelic_loss_lam1": round(loss1, 6),
                    "sharpened_bound_lam1": round(sharp1, 6),
                    "openai_bound_lam1": round(oai1, 6),
                    "slope_gap_per_step": round(slope_gap, 6),
                }
            )
        data["c2_adelic"].append({"n": n, "by_L": rows})

    return data


def run_extremal_and_sampling() -> Dict[str, Any]:
    print("Running Experiment 2: Extremal benchmarks & random/exhaustive surveys...")
    benchmarks = []
    for name, trans, max_r, inc_Z in [
        ("Cerny_3", cerny(3), 3, True),
        ("Cerny_4", cerny(4), 4, True),
        ("CPR4", cpr4(), 4, True),
        ("Cerny_5", cerny(5), 5, True),
        ("Cerny_6", cerny(6), 6, False),
        ("Kari6", kari6(), 6, False),
    ]:
        spec = tau_spectrum(trans, max_r=max_r, primes=(2, 3), include_Z=inc_Z)
        rho2 = pair_contraction_spectral_radius(trans)
        prof = transition_lattice_profile(trans, max_length=2 * len(trans[0]), compute_snf=False)
        max_dim = max(e["rank_Q"] for e in prof)
        L_Q = next(e["L"] for e in prof if e["rank_Q"] == max_dim)
        benchmarks.append(
            {
                "name": name,
                "n": spec["n"],
                "rt": spec["rt"],
                "sigma_Q": spec["sigma_Q"],
                "tau_Q": spec["tau_Q"],
                "L_Q": L_Q,
                "rho_2": round(rho2, 6),
            }
        )

    # Exhaustive n=3 binary synchronizing DFAs
    classes_n3 = enumerate_canonical_binary_sync(3)
    sigma_dist_n3: Counter = Counter()
    rt_dist_n3: Counter = Counter()
    for trans, rt in classes_n3:
        spec = tau_spectrum(trans, max_r=3, primes=(2, 3), include_Z=True)
        sigma_dist_n3[str(spec["sigma_Q"])] += 1
        rt_dist_n3[str(rt)] += 1

    # Seeded random sampling for n=4 and n=5
    rng = np.random.default_rng(20261216)
    random_stats = {}
    for n, target_count in [(4, 300), (5, 300)]:
        sigma_cnt: Counter = Counter()
        max_rt = 0
        samples_checked = 0
        trials = 0
        while samples_checked < target_count and trials < 5000:
            trials += 1
            trans = [rng.integers(0, n, size=n).tolist() for _ in range(2)]
            rt = exact_rt(trans)
            if rt is None:
                continue
            samples_checked += 1
            max_rt = max(max_rt, rt)
            spec = tau_spectrum(trans, max_r=n, primes=(2,), include_Z=False)
            sigma_cnt[str(spec["sigma_Q"])] += 1
        random_stats[f"n={n}"] = {
            "seed": 20261216,
            "trials": trials,
            "sync_samples": samples_checked,
            "max_rt_seen": max_rt,
            "sigma_Q_distribution": dict(sorted(sigma_cnt.items())),
        }

    return {
        "benchmarks": benchmarks,
        "exhaustive_n3": {
            "total_isomorphism_classes": len(classes_n3),
            "rt_distribution": dict(sorted(rt_dist_n3.items())),
            "sigma_Q_distribution": dict(sorted(sigma_dist_n3.items())),
        },
        "random_surveys": random_stats,
    }


def run_arithmetic_torsion_search() -> Dict[str, Any]:
    print("Running Experiment 3: Searching arithmetic torsion gaps (F_p / Z vs Q)...")
    rng = np.random.default_rng(12345)
    results: Dict[str, Any] = {"seed": 12345, "by_n": {}}

    for n, num_trials in [(4, 1500), (5, 1200)]:
        sync_ge_n = 0
        fp_gaps_by_r = {1: 0, 2: 0, 3: 0}
        z_strict_above_max_fp = 0
        examples: List[Dict[str, Any]] = []

        for _ in range(num_trials):
            trans = [rng.integers(0, n, size=n).tolist() for _ in range(2)]
            rt = exact_rt(trans)
            if rt is None or rt < n:
                continue
            sync_ge_n += 1
            spec = tau_spectrum(trans, max_r=3, primes=(2, 3, 5, 7), include_Z=True)
            for q_res in spec["per_state"]:
                q = q_res["q"]
                if q_res["rt_q"] != rt:
                    continue
                for r in [1, 2, 3]:
                    tQ = q_res["Q"][r]
                    tZ = q_res["Z"][r]
                    tFp = {p: q_res["Fp"][p][r] for p in (2, 3, 5, 7)}
                    max_fp = max(v for v in tFp.values() if v is not None)
                    if max_fp > tQ:
                        fp_gaps_by_r[r] += 1
                        if len(examples) < 12:
                            examples.append(
                                {
                                    "n": n,
                                    "trans": trans,
                                    "q": q,
                                    "rt": rt,
                                    "r": r,
                                    "tau_Q": tQ,
                                    "tau_Z": tZ,
                                    "tau_Fp": tFp,
                                }
                            )
                    if tZ > max(tQ, max_fp):
                        z_strict_above_max_fp += 1
                break  # inspect canonical minimal-rt target state

        results["by_n"][f"n={n}"] = {
            "trials": num_trials,
            "sync_rt_ge_n": sync_ge_n,
            "fp_gaps_by_r": fp_gaps_by_r,
            "z_strict_above_max_fp_2357": z_strict_above_max_fp,
        }
        if "examples" not in results:
            results["examples"] = []
        results["examples"].extend(examples)

    return results


def write_summary_md(cerny_data: Dict[str, Any], ext_data: Dict[str, Any], gap_data: Dict[str, Any]) -> None:
    lines: List[str] = []
    lines.append("# Experimental Results Summary\n")
    lines.append("Reproduced via `python experiments/run_all_experiments.py`.\n")
    lines.append("## 1. Černý Family Spectrum (`cerny_spectrum.json`)\n")
    lines.append("| $n$ | $\\operatorname{rt}(\\mathcal C_n)$ | $L_{\\mathbb Q}$ | $L_{\\mathbb Z}$ | $\\tau_1^{\\mathbb Q}$ | $\\tau_2^{\\mathbb Q}$ | $\\tau_3^{\\mathbb Q}$ | $\\sigma_{\\mathbb Q}$ |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for fam in cerny_data["families"]:
        lz = fam["L_Z"] if fam["L_Z"] is not None else "—"
        lines.append(
            f"| {fam['n']} | {fam['rt']} | {fam['L_Q']} | {lz} | {fam['tau_Q']['1'] if '1' in fam['tau_Q'] else fam['tau_Q'][1]} | "
            f"{fam['tau_Q']['2'] if '2' in fam['tau_Q'] else fam['tau_Q'][2]} | {fam['tau_Q']['3'] if '3' in fam['tau_Q'] else fam['tau_Q'][3]} | {fam['sigma_Q']} |"
        )
    lines.append("\n### Pair-Contraction Spectral Gap $1 - \\rho_2(\\mathcal C_n)$\n")
    lines.append("| $n$ | $\\rho_2(\\mathcal C_n)$ | $1 - \\rho_2(\\mathcal C_n)$ | $n^3(1 - \\rho_2(\\mathcal C_n))$ |")
    lines.append("| --- | --- | --- | --- |")
    for row in cerny_data["rho2_scaling"]:
        if row["n"] in (3, 4, 5, 6, 8, 10, 12, 16, 20, 24):
            lines.append(f"| {row['n']} | {row['rho_2']:.6f} | {row['gap']:.6f} | {row['n3_times_gap']:.4f} |")

    lines.append("\n## 2. Extremal Benchmarks & Surveys (`extremal_automata.json`)\n")
    lines.append("| Automaton | $n$ | $\\operatorname{rt}$ | $\\sigma_{\\mathbb Q}$ | $L_{\\mathbb Q}$ | $\\rho_2$ | $\\tau_r^{\\mathbb Q}$ |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for b in ext_data["benchmarks"]:
        lines.append(
            f"| `{b['name']}` | {b['n']} | {b['rt']} | {b['sigma_Q']} | {b['L_Q']} | {b['rho_2']:.6f} | `{b['tau_Q']}` |"
        )
    lines.append(
        f"\n- Exhaustive binary synchronizing DFAs on $n=3$: **{ext_data['exhaustive_n3']['total_isomorphism_classes']}** isomorphism classes; "
        f"$\\sigma_{{\\mathbb Q}}$ distribution: `{ext_data['exhaustive_n3']['sigma_Q_distribution']}`."
    )
    for k, v in ext_data["random_surveys"].items():
        lines.append(
            f"- Random binary synchronizing DFAs ({k}, {v['sync_samples']} samples, max $\\operatorname{{rt}}={v['max_rt_seen']}$): "
            f"$\\sigma_{{\\mathbb Q}}$ distribution `{v['sigma_Q_distribution']}`."
        )

    lines.append("\n## 3. Arithmetic Torsion Gaps (`arithmetic_torsion_gaps.json`)\n")
    for k, v in gap_data["by_n"].items():
        lines.append(
            f"- {k} ({v['sync_rt_ge_n']} synchronizing samples with $\\operatorname{{rt}} \\ge n$): "
            f"$\\mathbb F_p > \\mathbb Q$ gaps by degree `{v['fp_gaps_by_r']}`."
        )
    if gap_data.get("examples"):
        lines.append("\nSample verified gaps ($\\tau_r^{\\mathbb F_p} > \\tau_r^{\\mathbb Q}$):\n")
        for ex in gap_data["examples"][:6]:
            lines.append(
                f"- $n={ex['n']}$, `trans={ex['trans']}`, $q={ex['q']}$, $\\operatorname{{rt}}={ex['rt']}$, $r={ex['r']}$: "
                f"$\\tau^{{\\mathbb Q}}={ex['tau_Q']}$, $\\tau^{{\\mathbb Z}}={ex['tau_Z']}$, $\\tau^{{\\mathbb F_p}}={ex['tau_Fp']}$"
            )

    with open(os.path.join(RESULTS_DIR, "SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    os.makedirs(RESULTS_DIR, exist_ok=True)
    cerny_data = run_cerny_spectrum()
    with open(os.path.join(RESULTS_DIR, "cerny_spectrum.json"), "w", encoding="utf-8") as f:
        json.dump(cerny_data, f, indent=2)

    ext_data = run_extremal_and_sampling()
    with open(os.path.join(RESULTS_DIR, "extremal_automata.json"), "w", encoding="utf-8") as f:
        json.dump(ext_data, f, indent=2)

    gap_data = run_arithmetic_torsion_search()
    with open(os.path.join(RESULTS_DIR, "arithmetic_torsion_gaps.json"), "w", encoding="utf-8") as f:
        json.dump(gap_data, f, indent=2)

    write_summary_md(cerny_data, ext_data, gap_data)
    print("All experiments completed and saved to experiments/results/.")


if __name__ == "__main__":
    main()
