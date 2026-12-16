"""Reproducible Round 3 experimental runner generating datasets and SUMMARY_ROUND3.md."""

from __future__ import annotations

import json
import math
import os
import sys
from typing import Any, Dict, List

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from arithmetic_invariants import unsigned_pair_transfer
from automata import backward_preimage_levels, cerny, cpr4, exact_rt, is_strongly_connected, kari6
from automaton_atg import (
    bipartite_fiber_intersection_analysis,
    diagonal_adelic_fiber_chain,
    multi_word_entropic_price,
)
from conic_and_torsion import snf_torsion_analysis
from extremal_database import (
    agv_wielandt,
    binary_deg1_torsion_n7,
    cerny_partner_n3,
    coupled_circulant_rankdrop_n6,
    full_cycle_sharp,
    get_round3_extended_atlas,
    padic_depth_family,
    phase_subdivide,
    pure_prime_power_n6,
    torsion_deg1_prime,
    two_block,
)
from representation_tropical import cerny_mixing_rho_exact, check_nilpotent_mixing
from simplicial_topology import cyclic_interval_complex, theoretical_cyclic_interval_betti
from tensor_krylov import in_span_Fp, in_span_Q, tau_spectrum
from unified_incidence import (
    pontryagin_torsion_witness,
    s3_isotypic_decomposition,
    safe_set_forward_krylov,
    spectral_tower,
    t_adic_resolvent_invariants,
)


RESULTS_DIR = os.path.join(ROOT, "experiments", "results")
os.makedirs(RESULTS_DIR, exist_ok=True)


def save_json(name: str, payload: Any) -> str:
    path = os.path.join(RESULTS_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    return path


def run_unified_spectral_and_resolvent() -> Dict[str, Any]:
    entries = [
        ("Cerny_3", cerny(3)),
        ("CernyPartner_3", cerny_partner_n3()),
        ("Cerny_4", cerny(4)),
        ("CPR4", cpr4()),
        ("AGV_W4", agv_wielandt(4)),
        ("Cerny_5", cerny(5)),
        ("AGV_W5", agv_wielandt(5)),
        ("Cerny_6", cerny(6)),
        ("Kari6", kari6()),
        ("PurePP_n6", pure_prime_power_n6()),
        ("CoupledRankDrop_n6", coupled_circulant_rankdrop_n6()),
        ("BinaryTorsion_n7", binary_deg1_torsion_n7()),
    ]
    rows: List[Dict[str, Any]] = []
    for name, tr in entries:
        n = len(tr[0])
        tw = spectral_tower(tr, max_r=min(4, n))
        inv = t_adic_resolvent_invariants(tr, compute_expected_rt=(n <= 7))
        nm = check_nilpotent_mixing(tr)
        rows.append({
            "name": name,
            "n": n,
            "k": len(tr),
            "rt": inv["rt"],
            "pair_diam": inv["pair_diam"],
            "rho_mix": tw["rho_mix"],
            "instantaneous_mixing": nm["is_instantaneous_mixing"],
            "rho_by_r": {str(k): v for k, v in tw["rho_by_r"].items()},
            "inv_gap_rho2": inv["inv_gap_rho2"],
            "max_expected_pair_merge": inv["max_expected_pair_merge"],
            "expected_reset_time": inv["expected_reset_time"],
            "sum_expected_pair_merge": inv["sum_expected_pair_merge"],
            "sandwich_ok": inv["sandwich_ok"],
        })
    s3_cerny3 = s3_isotypic_decomposition(cerny(3), exact_poly=True)
    s3_partner3 = s3_isotypic_decomposition(cerny_partner_n3(), exact_poly=True)
    data = {
        "spectral_and_resolvent_table": rows,
        "s3_isotypic": {"Cerny_3": s3_cerny3, "CernyPartner_3": s3_partner3},
    }
    save_json("unified_spectral_and_resolvent.json", data)
    return data


def run_automaton_atg_orbit_tensors() -> Dict[str, Any]:
    # Diagonal adelic-Renyi-2 fiber chain across word types on Cerny_4 and Cerny_6
    chains = {
        "Cerny_4_perm_b": diagonal_adelic_fiber_chain(cerny(4), [1]),
        "Cerny_4_letter_a": diagonal_adelic_fiber_chain(cerny(4), [0]),
        "Cerny_4_abba": diagonal_adelic_fiber_chain(cerny(4), [0, 1, 1, 0]),
        "Cerny_4_reset": diagonal_adelic_fiber_chain(cerny(4), [0, 1, 1, 1, 0, 1, 1, 1, 0]),
        "Cerny_6_a": diagonal_adelic_fiber_chain(cerny(6), [0]),
        "Cerny_6_ab": diagonal_adelic_fiber_chain(cerny(6), [0, 1]),
    }
    cr = coupled_circulant_rankdrop_n6()
    bip_cr = bipartite_fiber_intersection_analysis(cr, [0], [1], primes=(2, 3, 5))
    bip_c4 = bipartite_fiber_intersection_analysis(cerny(4), [0, 1, 0], [0, 1, 0, 1], primes=(2, 3, 5))
    sh_c5 = multi_word_entropic_price(cerny(5), [[0], [1], [0, 1]])
    sh_cpr4 = multi_word_entropic_price(cpr4(), [[0], [1], [0, 1]])
    data = {
        "diagonal_adelic_chains": chains,
        "bipartite_coupled_rankdrop_n6": bip_cr,
        "bipartite_cerny4": bip_c4,
        "shearer_3site": {"Cerny_5": sh_c5, "CPR4": sh_cpr4},
    }
    save_json("automaton_atg_orbit_tensors.json", data)
    return data


def _fast_tau1_QF(trans: List[List[int]], q0: int, p: int, max_L: int) -> Dict[str, int]:
    n = len(trans[0])
    inv = [[0] * n for _ in range(len(trans))]
    for a, row in enumerate(trans):
        for i, j in enumerate(row):
            inv[a][j] |= 1 << i
    seen = {1 << q0}
    frontier = [1 << q0]
    cols = [[1 if i == q0 else 0 for i in range(n)]]
    target = [1] * n
    tQ = 0 if in_span_Q(cols, target) else None
    tFp = 0 if in_span_Fp(cols, target, p) else None
    for L in range(1, max_L + 1):
        nf = []
        for mask in frontier:
            for a in range(len(trans)):
                nm = 0
                m = mask
                while m:
                    lsb = m & -m
                    nm |= inv[a][lsb.bit_length() - 1]
                    m ^= lsb
                if nm and nm not in seen:
                    seen.add(nm)
                    nf.append(nm)
                    cols.append([(nm >> i) & 1 for i in range(n)])
        frontier = nf
        if tQ is None and in_span_Q(cols, target):
            tQ = L
        if tFp is None and in_span_Fp(cols, target, p):
            tFp = L
        if tQ is not None and tFp is not None:
            break
    return {"tau_Q": tQ, "tau_Fp": tFp}


def run_padic_depth_and_torsion_gaps() -> Dict[str, Any]:
    p6 = pure_prime_power_n6()
    sp6 = tau_spectrum(p6, max_r=1, primes=(2, 3, 5), include_Z=True)
    w6 = pontryagin_torsion_witness(p6, q=0, r=1, L=1)

    depth_rows = []
    for p, k in [(2, 1), (2, 2), (3, 1)]:
        tr = padic_depth_family(p, k)
        n = len(tr[0])
        sp = tau_spectrum(tr, max_r=1, primes=(2, 3, 5), include_Z=True)
        _, lv0 = backward_preimage_levels(tr, 0)
        snf0 = snf_torsion_analysis([list(b) for b in lv0[0] + lv0[1]], [1] * n)
        depth_rows.append({
            "p": p,
            "k": k,
            "n": n,
            "strongly_connected": is_strongly_connected(tr),
            "global_tau_Q": sp["tau_Q"][1],
            "global_tau_Fp": {str(pr): sp["tau_Fp"][pr][1] for pr in (2, 3, 5)},
            "global_tau_Z": sp["tau_Z"][1],
            "q0_D_min_at_L1": snf0["min_denominator"],
            "q0_smith_at_L1": snf0["smith_factors"],
        })

    subdiv_rows = []
    for p in (2, 3):
        base = torsion_deg1_prime(p)
        for d in (1, 2, 3, 4):
            tr = phase_subdivide(base, d)
            res = _fast_tau1_QF(tr, 0, p, max_L=3 * d + 1)
            subdiv_rows.append({
                "p": p,
                "d": d,
                "n": len(tr[0]),
                "tau_Q_q0": res["tau_Q"],
                "tau_Fp_q0": res["tau_Fp"],
                "gap": res["tau_Fp"] - res["tau_Q"],
            })

    b7 = binary_deg1_torsion_n7()
    sp_b7 = tau_spectrum(b7, max_r=1, primes=(2, 3), include_Z=True)

    data = {
        "pure_pp_n6": {"rt": exact_rt(p6), "spectrum": sp6, "pontryagin_witness_q0": w6},
        "padic_depth_family": depth_rows,
        "phase_subdivision_gaps": subdiv_rows,
        "binary_deg1_torsion_n7": {"rt": exact_rt(b7), "spectrum": sp_b7},
    }
    save_json("padic_depth_and_torsion_gaps.json", data)
    return data


def run_cerny_homotopy_and_mixing() -> Dict[str, Any]:
    homotopy_rows = []
    for n in range(3, 10):
        for k in range(2, n):
            sc = cyclic_interval_complex(n, k)
            betti = sc.betti_Q(reduced=True)
            nz = [(d, b) for d, b in enumerate(betti) if b != 0]
            exp_d, exp_rk = theoretical_cyclic_interval_betti(n, k)
            homotopy_rows.append({
                "n": n,
                "k": k,
                "m": n - k,
                "nonzero_reduced_betti": nz,
                "theoretical": [exp_d, exp_rk],
                "exact_match": nz == [(exp_d, exp_rk)],
            })

    mixing_rows = []
    for n in [6, 10, 20, 50, 100, 200, 500, 1000]:
        rm = cerny_mixing_rho_exact(n)
        u = n - 0.5
        gap = 1.0 - rm
        c1 = (u ** 2) * gap
        c2 = (u ** 3) * (gap - (math.pi ** 2) / (2.0 * u * u))
        mixing_rows.append({
            "n": n,
            "rho_mix": rm,
            "one_minus_rho_mix": gap,
            "u2_gap": c1,
            "u3_residual": c2,
        })

    gamma2_rows = []
    for n in [3, 4, 5, 6]:
        pairs, B2 = unsigned_pair_transfer(cerny(n))
        rho2 = float(max(abs(np.linalg.eigvals(B2.astype(float)))) / 2.0)
        lb = ((n - 1) / n) * math.log(1.0 / rho2)
        P2 = B2.astype(float) / 2.0
        for L in [50, 200, 500]:
            PL = np.linalg.matrix_power(P2, L)
            col_sums = PL.sum(axis=0)
            C_norm = np.ones((n, n), dtype=float)
            for idx, (i, j) in enumerate(pairs):
                val = 1.0 - col_sums[idx]
                C_norm[i, j] = val
                C_norm[j, i] = val
            eigs = np.linalg.eigvalsh(C_norm)
            frob = float(np.linalg.norm(C_norm, "fro"))
            gap_L = (math.log(frob) - sum(math.log(max(abs(float(e)), 1e-300)) for e in eigs) / n) / L
            gamma2_rows.append({
                "n": n,
                "L": L,
                "theoretical_gamma2": lb,
                "finite_L_slope": gap_L,
                "ratio": gap_L / lb,
            })

    data = {
        "cyclic_interval_homotopy": homotopy_rows,
        "cerny_rho_mix_asymptotics": mixing_rows,
        "cerny_gamma2_convergence": gamma2_rows,
    }
    save_json("cerny_homotopy_and_mixing.json", data)
    return data


def run_extremal_round3_atlas() -> Dict[str, Any]:
    atlas = get_round3_extended_atlas()
    tb = two_block(4, 2, 1)
    fc = full_cycle_sharp(9, 2, 1)
    fk_tb = safe_set_forward_krylov(tb["trans"], tb["S_mask"], h=7, max_r=2)
    fk_fc = safe_set_forward_krylov(fc["trans"], fc["S_mask"], h=4, max_r=2)
    data = {
        "atlas_summary": [
            {"name": e["name"], "family": e["family"], "n": e["n"], "k": e["k"]}
            for e in atlas
        ],
        "safe_set_forward_krylov": {
            "TwoBlock_4_2_1": fk_tb,
            "FullCycleSharp_9_2_1": fk_fc,
        },
    }
    save_json("extremal_round3_atlas.json", data)
    return data


def write_summary_md(
    spec_data: Dict[str, Any],
    atg_data: Dict[str, Any],
    padic_data: Dict[str, Any],
    hom_data: Dict[str, Any],
    ext_data: Dict[str, Any],
) -> None:
    lines: List[str] = [
        "# Round 3 Experimental Results Summary",
        "",
        "Reproduced via `py experiments/run_round3_experiments.py`.",
        "",
        "## 1. Unified Spectral Tower & Expected Reset Sandwich (`unified_spectral_and_resolvent.json`)",
        "",
        "| Automaton | $n$ | $k$ | $\\operatorname{rt}$ | $\\mathbb E[T_{\\text{reset}}]$ | $\\mathbf 1^T N_2 \\mathbf 1$ | $\\rho_{\\text{mix}}$ | $\\rho_2$ | $\\rho_3$ | $\\rho_4$ |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in spec_data["spectral_and_resolvent_table"]:
        rh = r["rho_by_r"]
        exp_rt = f"{r['expected_reset_time']:.2f}" if r["expected_reset_time"] is not None else "—"
        sum_n2 = f"{r['sum_expected_pair_merge']:.2f}" if r["sum_expected_pair_merge"] is not None else "—"
        r3 = f"{rh['3']:.5f}" if "3" in rh else "—"
        r4 = f"{rh['4']:.5f}" if "4" in rh else "—"
        lines.append(
            f"| `{r['name']}` | {r['n']} | {r['k']} | {r['rt']} | {exp_rt} | {sum_n2} | {r['rho_mix']:.5f} | {rh['2']:.5f} | {r3} | {r4} |"
        )

    lines.extend([
        "",
        "## 2. $p$-Adic Depth Hierarchy & Unbounded Torsion Gaps (`padic_depth_and_torsion_gaps.json`)",
        "",
        "| Family | $n$ | $\\tau_1^{\\mathbb Q}$ | $\\tau_1^{\\mathbb F_p}$ | $\\tau_1^{\\mathbb Z}$ | $D_{\\min}$ ($L=1$) | Smith Factors |",
        "| --- | --- | --- | --- | --- | --- | --- |",
        f"| `PurePP_n6` | 6 | 1 | 1 (all $p$) | 2 | {padic_data['pure_pp_n6']['pontryagin_witness_q0']['D_min']} | `[1, 1, 1, 1, 4]` |",
    ])
    for row in padic_data["padic_depth_family"]:
        lines.append(
            f"| `PadicDepth(p={row['p']}, k={row['k']})` | {row['n']} | {row['global_tau_Q']} | 1 | {row['global_tau_Z']} | {row['q0_D_min_at_L1']} | `{row['q0_smith_at_L1']}` |"
        )
    lines.extend([
        "",
        "### Phase-Subdivision Unbounded Gap Family $\\mathcal T_p^{[d]}$ ($q_0 = (0, 0)$)",
        "",
        "| $(p, d)$ | $N = (p+2)d$ | $\\tau_1^{\\mathbb Q}$ | $\\tau_1^{\\mathbb F_p}$ | Gap |",
        "| --- | --- | --- | --- | --- |",
    ])
    for row in padic_data["phase_subdivision_gaps"]:
        lines.append(f"| $({row['p']}, {row['d']})$ | {row['n']} | {row['tau_Q_q0']} | {row['tau_Fp_q0']} | {row['gap']} |")

    lines.extend([
        "",
        "## 3. Černý $\\rho_{\\text{mix}}(\\mathcal C_n)$ Two-Term Asymptotics (`cerny_homotopy_and_mixing.json`)",
        "",
        "| $n$ | $1 - \\rho_{\\text{mix}}(\\mathcal C_n)$ | $(n - 1/2)^2(1 - \\rho_{\\text{mix}})$ | $(n - 1/2)^3\\bigl((1-\\rho_{\\text{mix}}) - \\frac{\\pi^2}{2(n-1/2)^2}\\bigr)$ |",
        "| --- | --- | --- | --- |",
    ])
    for row in hom_data["cerny_rho_mix_asymptotics"]:
        lines.append(
            f"| {row['n']} | {row['one_minus_rho_mix']:.10f} | {row['u2_gap']:.8f} | {row['u3_residual']:.8f} |"
        )
    lines.append(f"\nTheoretical limits: $\\pi^2/2 = {(math.pi**2)/2:.8f}$, $-\\pi^2/4 = {-(math.pi**2)/4:.8f}$.")

    lines.extend([
        "",
        "## 4. Degree-1 vs. Degree-2 Safe-Set Forward Krylov Ranks (`extremal_round3_atlas.json`)",
        "",
        "| Benchmark | $t$ | $|R_t|$ | $\\operatorname{rank}_{\\deg 1}$ | $\\operatorname{rank}_{\\deg 2}$ | $\\dim \\mathcal L_{h-t}$ |",
        "| --- | --- | --- | --- | --- | --- |",
    ])
    for row in ext_data["safe_set_forward_krylov"]["TwoBlock_4_2_1"]["ranks_by_depth"]:
        lines.append(
            f"| `TwoBlock(4,2,1)` ($h=7$) | {row['t']} | {row['num_images']} | {row['rank_deg1']} | {row['rank_deg2']} | {row['stanley_reisner_dim']} |"
        )

    with open(os.path.join(RESULTS_DIR, "SUMMARY_ROUND3.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    print("Running Round 3 experiments...")
    s_data = run_unified_spectral_and_resolvent()
    a_data = run_automaton_atg_orbit_tensors()
    p_data = run_padic_depth_and_torsion_gaps()
    h_data = run_cerny_homotopy_and_mixing()
    e_data = run_extremal_round3_atlas()
    write_summary_md(s_data, a_data, p_data, h_data, e_data)
    print("Round 3 datasets and SUMMARY_ROUND3.md written to experiments/results/.")
