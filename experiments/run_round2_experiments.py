"""Reproducible Round 2 cross-theory computational experiments."""

from __future__ import annotations

import json
import math
import os
import sys
import time
from typing import Any, Dict, List

import numpy as np

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT_DIR, "src")
RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
sys.path.insert(0, SRC_DIR)

from arithmetic_invariants import pair_contraction_spectral_radius
from automata import (
    backward_preimage_levels,
    cerny,
    exact_rt,
    is_strongly_connected,
    pair_distances,
)
from conic_and_torsion import (
    preimage_polytope_l2_margin,
    search_pure_prime_power_torsion,
    snf_torsion_analysis,
)
from extremal_database import get_core_atlas, torsion_deg1_prime
from representation_tropical import (
    augmentation_radical_profile,
    cerny_secular_rho2,
    expected_pair_merge_times,
    mixing_spectral_radius,
    renyi2_fiber_entropy_stats,
    s2_isotypic_decomposition,
)
from simplicial_topology import (
    SimplicialComplex,
    backward_preimage_complex_filtration,
    merge_independence_filtration,
)
from tensor_krylov import modular_extension_witness, phi_upto_r, tau_spectrum, truncated_incidence_dim


def run_extremal_cross_theory_atlas() -> Dict[str, Any]:
    print("[Exp 1/4] Running Cross-Theory Extremal Atlas...")
    records: List[Dict[str, Any]] = []
    for entry in get_core_atlas():
        name = entry["name"]
        trans = entry["trans"]
        n = entry["n"]
        k = entry["k"]
        rt = exact_rt(trans)
        sc = is_strongly_connected(trans)
        dists = pair_distances(trans)
        pair_diam = max(d for d in dists.values() if d is not None)
        rho2 = pair_contraction_spectral_radius(trans)
        rho_mix = mixing_spectral_radius(trans)
        e_merge = expected_pair_merge_times(trans)
        e_merge_max = max(e_merge) if e_merge else None

        rad = augmentation_radical_profile(trans) if n <= 9 else None
        s2_iso = s2_isotypic_decomposition(trans, exact_poly=(n <= 5)) if n <= 7 else None

        tau_q = None
        sigma_q = None
        min_denom_list = None
        betti_before_rt = None
        if n <= 6:
            spec = tau_spectrum(trans, max_r=n, primes=(2, 3), include_Z=(n <= 5))
            tau_q = spec["tau_Q"]
            sigma_q = spec["sigma_Q"]
            # Find target state with rt_q == rt for homology just before rt
            q_min = next(q_res["q"] for q_res in spec["per_state"] if q_res["rt_q"] == rt)
            b_filt = backward_preimage_complex_filtration(trans, q_min)
            if len(b_filt) >= 2:
                penult = b_filt[-2]
                betti_before_rt = {
                    "q": q_min,
                    "L": penult["L"],
                    "reduced_betti_Q": penult["reduced_betti_Q"],
                    "reduced_betti_F2": penult["reduced_betti_F2"],
                }
            # Compute minimal denominator D at tau_r^Q for r = 1, 2
            if n <= 5:
                _, levels = backward_preimage_levels(trans, q_min)
                min_denom_list = {}
                for r in (1, 2):
                    t_r = spec["per_state"][q_min]["Q"][r]
                    if t_r is not None:
                        accum = [phi_upto_r(s, r) for lv in levels[: t_r + 1] for s in lv]
                        ones = [1] * truncated_incidence_dim(n, r)
                        info = snf_torsion_analysis(accum, ones)
                        min_denom_list[r] = info["min_denominator"]

        records.append(
            {
                "name": name,
                "family": entry["family"],
                "n": n,
                "k": k,
                "sc": sc,
                "rt": rt,
                "pair_diam": pair_diam,
                "rho_2": round(rho2, 8),
                "rho_mix": round(rho_mix, 8),
                "E_merge_max": round(e_merge_max, 4) if e_merge_max is not None else None,
                "radical_profile": rad,
                "wielandt_gap": round(s2_iso["wielandt_gap"], 8) if s2_iso else None,
                "tau_Q": tau_q,
                "sigma_Q": sigma_q,
                "min_denom_r12": min_denom_list,
                "betti_before_rt": betti_before_rt,
            }
        )
    return {"records": records}


def run_cerny_topology_and_secular() -> Dict[str, Any]:
    print("[Exp 2/4] Running Cerny Topology & Secular Asymptotics...")
    # 1. Exact secular equation comparison & large-n asymptotics
    secular_checks: List[Dict[str, Any]] = []
    for n in [3, 4, 5, 6, 8, 10, 12, 16, 20, 24]:
        r_mat = pair_contraction_spectral_radius(cerny(n))
        r_sec = cerny_secular_rho2(n)
        secular_checks.append(
            {
                "n": n,
                "rho2_matrix": r_mat,
                "rho2_secular": r_sec,
                "abs_diff": abs(r_mat - r_sec),
            }
        )

    asymptotics: List[Dict[str, Any]] = []
    c1_exact = (math.pi ** 2) / 8.0
    c2_exact = (math.pi ** 4) / 192.0
    for n in [10, 20, 30, 50, 75, 100, 150, 200]:
        r_sec = cerny_secular_rho2(n)
        gap = 1.0 - r_sec
        u = n - 0.5
        lead = (u ** 3) * gap
        second = (u ** 5) * (gap - c1_exact / (u ** 3))
        asymptotics.append(
            {
                "n": n,
                "gap": gap,
                "u3_gap": round(lead, 10),
                "c1_pi2_over_8": round(c1_exact, 10),
                "u5_residual": round(second, 8),
                "c2_pi4_over_192": round(c2_exact, 8),
            }
        )

    # 2. Backward preimage complex homology across B_L(C_n, 0) for n = 3, 4, 5, 6
    cerny_b_homology: Dict[str, Any] = {}
    for n in [3, 4, 5, 6]:
        filt = backward_preimage_complex_filtration(cerny(n), 0)
        cerny_b_homology[f"C_{n}"] = [
            {
                "L": row["L"],
                "f_vector": row["f_vector"],
                "chi": row["chi"],
                "reduced_betti_Q": row["reduced_betti_Q"],
                "reduced_betti_F2": row["reduced_betti_F2"],
            }
            for row in filt
        ]

    # 3. Merge independence complex filtration Delta_h(A) and Alexander dual on C_4, C_5, CPR4, Kari6
    merge_filtrations: Dict[str, Any] = {}
    from automata import cpr4, kari6

    for name, trans in [("Cerny_4", cerny(4)), ("CPR4", cpr4()), ("Cerny_5", cerny(5)), ("Kari6", kari6())]:
        mf = merge_independence_filtration(trans)
        rows_out = []
        for row in mf:
            sc: SimplicialComplex = row["complex"]
            dual = sc.alexander_dual()
            rows_out.append(
                {
                    "h": row["h"],
                    "num_edges": row["num_edges"],
                    "f_vector": row["f_vector"],
                    "reduced_betti_Q": row["reduced_betti_Q"],
                    "dual_reduced_betti_Q": dual.betti_Q(reduced=True),
                }
            )
        merge_filtrations[name] = rows_out

    return {
        "secular_checks": secular_checks,
        "secular_asymptotics": asymptotics,
        "cerny_backward_homology": cerny_b_homology,
        "merge_independence_filtrations": merge_filtrations,
    }


def run_torsion_and_padic_atlas() -> Dict[str, Any]:
    print("[Exp 3/4] Running Arithmetic Torsion & Prime-Power Atlas...")
    deg1_family = []
    for p in [2, 3, 5, 7]:
        tr = torsion_deg1_prime(p)
        spec = tau_spectrum(tr, max_r=1, primes=(p,), include_Z=(p <= 5))
        q0 = spec["per_state"][0]
        deg1_family.append(
            {
                "p": p,
                "n": p + 2,
                "rt": spec["rt"],
                "q0_tau1_Q": q0["Q"][1],
                "q0_tau1_Fp": q0["Fp"][p][1],
                "q0_tau1_Z": q0["Z"][1] if "Z" in q0 else None,
            }
        )

    # Search for pure prime-power Z_p vs F_p torsion gaps
    pp_search = search_pure_prime_power_torsion(n_values=(4, 5), trials_per_n=400, seed=20261217)

    # Verify prime-power Theorem 3.5(1) at e=2 on Cerny(6) and Kari6 for |S|=4 (p=2, e=2, nu_2(6)=1)
    # and record the non-SC counterexample
    e2_examples = []
    for name, trans in [("Cerny_6", cerny(6)), ("Kari6", __import__("automata").kari6())]:
        mask = 0b001111  # |S| = 4 = 2^2
        wit = modular_extension_witness(trans, mask, p=2, e=2)
        e2_examples.append(
            {
                "name": name,
                "S_size": 4,
                "p": 2,
                "e": 2,
                "bound": 2 * (6 - 2) + 1,
                "witness_word": wit[0] if wit else None,
                "witness_len": wit[1] if wit else None,
                "witness_preimage_size": wit[2] if wit else None,
            }
        )

    non_sc_counter = [[0, 0, 0], [0, 2, 1]]
    wit_non_sc = modular_extension_witness(non_sc_counter, 0b110, p=2, e=1)

    return {
        "degree1_prime_torsion_family": deg1_family,
        "pure_prime_power_search": pp_search,
        "theorem35_e2_examples": e2_examples,
        "theorem35_non_sc_counterexample": {
            "trans": non_sc_counter,
            "rt": exact_rt(non_sc_counter),
            "S_mask": 6,
            "witness": wit_non_sc,
        },
    }


def run_conic_margin_and_entropy() -> Dict[str, Any]:
    print("[Exp 4/4] Running Conic Margins, S_2 Isotypics & Renyi-2 Entropy...")
    from automata import cpr4, kari6

    margins: Dict[str, Any] = {}
    for name, trans in [("Cerny_4", cerny(4)), ("CPR4", cpr4()), ("Cerny_5", cerny(5)), ("Kari6", kari6())]:
        _, levels = backward_preimage_levels(trans, 0)
        m_rows = preimage_polytope_l2_margin(levels, len(trans[0]))
        margins[name] = m_rows

    entropies: Dict[str, Any] = {}
    for name, trans, max_L in [("Cerny_3", cerny(3), 5), ("Cerny_4", cerny(4), 6), ("CPR4", cpr4(), 6)]:
        entropies[name] = renyi2_fiber_entropy_stats(trans, max_L)

    s2_table = []
    for name, trans in [
        ("Cerny_3", cerny(3)),
        ("Cerny_4", cerny(4)),
        ("CPR4", cpr4()),
        ("AGV_W4", __import__("extremal_database").agv_wielandt(4)),
        ("Cerny_5", cerny(5)),
        ("AGV_W5", __import__("extremal_database").agv_wielandt(5)),
    ]:
        iso = s2_isotypic_decomposition(trans, exact_poly=True)
        iso["name"] = name
        s2_table.append(iso)

    return {
        "polytope_l2_margins": margins,
        "renyi2_fiber_entropies": entropies,
        "s2_isotypic_table": s2_table,
    }


def write_summary_round2(
    atlas: Dict[str, Any],
    topo: Dict[str, Any],
    torsion: Dict[str, Any],
    conic: Dict[str, Any],
) -> None:
    lines: List[str] = []
    lines.append("# Round 2 Experimental Results Summary\n")
    lines.append("Reproduced via `py experiments/run_round2_experiments.py`.\n")

    lines.append("## 1. Cross-Theory Extremal Atlas (`extremal_cross_theory_atlas.json`)\n")
    lines.append("| Automaton | Family | $n$ | $k$ | $\\operatorname{rt}$ | $\\sigma_{\\mathbb Q}$ | $\\rho_2$ | $\\rho_{\\text{mix}}$ | $h_{\\text{rad}}$ | $\\operatorname{diam}_{\\text{pair}}$ | $\\tilde\\beta(\\mathcal B_{\\operatorname{rt}-1})$ |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for r in atlas["records"]:
        h_rad = r["radical_profile"]["radical_h"] if r["radical_profile"] else "—"
        sig = r["sigma_Q"] if r["sigma_Q"] is not None else "—"
        bet = r["betti_before_rt"]["reduced_betti_Q"] if r["betti_before_rt"] else "—"
        lines.append(
            f"| `{r['name']}` | {r['family']} | {r['n']} | {r['k']} | {r['rt']} | {sig} | "
            f"{r['rho_2']:.5f} | {r['rho_mix']:.5f} | {h_rad} | {r['pair_diam']} | `{bet}` |"
        )

    lines.append("\n## 2. Černý Secular Equation & Asymptotics (`cerny_topology_and_secular.json`)\n")
    lines.append("| $n$ | $1 - \\rho_2(\\mathcal C_n)$ | $(n - 1/2)^3 (1 - \\rho_2)$ | $(n - 1/2)^5 \\bigl((1-\\rho_2) - \\frac{\\pi^2}{8(n-1/2)^3}\\bigr)$ |")
    lines.append("| --- | --- | --- | --- |")
    for row in topo["secular_asymptotics"]:
        lines.append(
            f"| {row['n']} | {row['gap']:.10f} | {row['u3_gap']:.8f} | {row['u5_residual']:.6f} |"
        )
    lines.append(
        f"\nExact theoretical limits: $\\pi^2/8 = {math.pi**2/8:.8f}$, $\\pi^4/192 = {math.pi**4/192:.8f}$.\n"
    )

    lines.append("## 3. Arithmetic Torsion & Prime-Power Atlas (`torsion_and_padic_atlas.json`)\n")
    lines.append("### Degree-1 Prime Torsion Family (`torsion_deg1_prime(p)`)\n")
    lines.append("| $p$ | $n=p+2$ | $\\operatorname{rt}$ | $\\tau_1^{\\mathbb Q}(0)$ | $\\tau_1^{\\mathbb F_p}(0)$ | $\\tau_1^{\\mathbb Z}(0)$ |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for row in torsion["degree1_prime_torsion_family"]:
        tz = row["q0_tau1_Z"] if row["q0_tau1_Z"] is not None else "—"
        lines.append(f"| {row['p']} | {row['n']} | {row['rt']} | {row['q0_tau1_Q']} | {row['q0_tau1_Fp']} | {tz} |")

    pp = torsion["pure_prime_power_search"]
    lines.append(
        f"\n- Pure prime-power ($\\mathbb Z_p$ vs $\\mathbb F_p$) search ({pp['total_sync_checked']} synchronizing samples at $n=4,5$): "
        f"witnesses found = `{len(pp['pure_prime_power_witnesses'])}`, max minimal denominator = `{pp['max_min_denominator']}`, "
        f"denominator histogram = `{pp['denominator_histogram']}`.\n"
    )

    lines.append("## 4. Conic $\\ell_2$ Margin & Rényi-2 Fiber Entropy (`conic_margin_and_entropy.json`)\n")
    for name in ("Cerny_4", "CPR4"):
        rows = conic["polytope_l2_margins"][name]
        sample = [(r["L"], round(r["l2_margin"], 4)) for r in rows]
        lines.append(f"- `{name}` $\\ell_2$-margin $\\operatorname{{dist}}_2(\\mathbf 1, \\Pi_L)$ by $L$: `{sample}`")

    with open(os.path.join(RESULTS_DIR, "SUMMARY_ROUND2.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    t0 = time.time()
    os.makedirs(RESULTS_DIR, exist_ok=True)
    atlas = run_extremal_cross_theory_atlas()
    with open(os.path.join(RESULTS_DIR, "extremal_cross_theory_atlas.json"), "w", encoding="utf-8") as f:
        json.dump(atlas, f, indent=2)

    topo = run_cerny_topology_and_secular()
    with open(os.path.join(RESULTS_DIR, "cerny_topology_and_secular.json"), "w", encoding="utf-8") as f:
        json.dump(topo, f, indent=2)

    torsion = run_torsion_and_padic_atlas()
    with open(os.path.join(RESULTS_DIR, "torsion_and_padic_atlas.json"), "w", encoding="utf-8") as f:
        json.dump(torsion, f, indent=2)

    conic = run_conic_margin_and_entropy()
    with open(os.path.join(RESULTS_DIR, "conic_margin_and_entropy.json"), "w", encoding="utf-8") as f:
        json.dump(conic, f, indent=2)

    write_summary_round2(atlas, topo, torsion, conic)
    print(f"All Round 2 experiments completed in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
