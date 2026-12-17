"""Reproducible Round 4 experimental runner generating datasets and SUMMARY_ROUND4.md."""

from __future__ import annotations

import json
import math
import os
import sys
from typing import Any, Dict, List

import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_decomp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from arithmetic_invariants import pair_contraction_spectral_radius
from automata import backward_preimage_levels, cerny, cpr4, exact_rt, is_strongly_connected, kari6
from automaton_atg import (
    bipartite_fiber_intersection_analysis,
    diagonal_adelic_fiber_chain,
    multi_word_orbit_tensor,
)
from conic_and_torsion import snf_torsion_analysis
from extremal_database import (
    agv_wielandt,
    binary_3way_rankdrop_n6,
    binary_pure_pp_n7,
    binary_pure_pp_n8,
    deg2_pure_pp_n5,
    exp_spectral_gap_binary,
    fano_deletion_minor_n7,
    full_cycle_sharp,
    get_round4_extended_atlas,
    global_f7_torsion_n7,
    global_fp_torsion_Gp,
    ingleton_violator_n4,
    instant_mix_binary_Mn,
    pure_3way_rankdrop_n4,
    roman5,
    two_block,
)
from representation_tropical import check_nilpotent_mixing
from tensor_krylov import phi_upto_r, tau_spectrum, truncated_incidence_dim
from theorem_transfer import (
    agv_pair_sum_exact,
    agv_wielandt_expected_reset_from_cerny,
    cerny_delta_star_min_eig_V,
    cerny_exact_variance_poly,
    cerny_gap_deficit_expected_reset,
    cerny_pair_sum_exact,
    exact_subset_reset_moments,
    multi_word_ingleton_check,
    renyi2_shearer_slack,
    safe_set_deg2_decomposition,
)
from unified_incidence import pontryagin_torsion_witness, spectral_tower, t_adic_resolvent_invariants


RESULTS_DIR = os.path.join(ROOT, "experiments", "results")
os.makedirs(RESULTS_DIR, exist_ok=True)


def save_json(name: str, payload: Any) -> str:
    path = os.path.join(RESULTS_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    return path


def run_reset_spectral_and_control() -> Dict[str, Any]:
    cerny_rows: List[Dict[str, Any]] = []
    for n in range(2, 7):
        mom = exact_subset_reset_moments(cerny(n))
        pred = cerny_gap_deficit_expected_reset(n, (1 << n) - 1)
        var_poly = cerny_exact_variance_poly(n)
        cerny_rows.append({
            "n": n,
            "E_T_reset": float(mom["E_T"]),
            "E_T_formula": pred,
            "E_T2": float(mom["E_T2"]),
            "Var_T": float(mom["Var_T"]),
            "Var_formula": str(var_poly),
            "sum_N2_exact": cerny_pair_sum_exact(n),
        })

    agv_rows: List[Dict[str, Any]] = []
    for n in range(3, 7):
        mom = exact_subset_reset_moments(agv_wielandt(n))
        pred = agv_wielandt_expected_reset_from_cerny(n, (1 << n) - 1)
        agv_rows.append({
            "n": n,
            "E_T_reset": int(mom["E_T"]),
            "E_T_formula": pred,
            "sum_N2_exact": agv_pair_sum_exact(n),
        })

    schoenberg_rows = [cerny_delta_star_min_eig_V(n) for n in range(3, 13)]
    w11_rows = []
    for n in range(5, 11):
        tr = exp_spectral_gap_binary(n)
        rho2 = pair_contraction_spectral_radius(tr)
        w11_rows.append({
            "n": n,
            "rt": exact_rt(tr),
            "rho2": rho2,
            "inv_gap": 1.0 / (1.0 - rho2),
            "lower_bound": 1 << ((n - 1) // 2),
        })
    mn_rows = []
    for n in range(4, 9):
        tr = instant_mix_binary_Mn(n)
        nm = check_nilpotent_mixing(tr)
        mn_rows.append({
            "n": n,
            "rt": exact_rt(tr),
            "rho2": pair_contraction_spectral_radius(tr),
            "rho_mix": nm["rho_mix"],
            "instantaneous_mixing": nm["is_instantaneous_mixing"],
        })

    payload = {
        "cerny_reset_and_variance": cerny_rows,
        "agv_duality": agv_rows,
        "schoenberg_delta_star": schoenberg_rows,
        "w11_exp_gap": w11_rows,
        "instant_mix_Mn": mn_rows,
    }
    save_json("round4_reset_spectral_control.json", payload)
    return payload


def run_torsion_2_0() -> Dict[str, Any]:
    gp_rows = []
    for p in (2, 3, 5):
        tr = global_fp_torsion_Gp(p)
        ts = tau_spectrum(tr, max_r=1, primes=(p, 3 if p == 2 else 2), include_Z=True)
        gp_rows.append({
            "p": p,
            "n": len(tr[0]),
            "rt": exact_rt(tr),
            "tau_Q": ts["tau_Q"][1],
            "tau_Fp": ts["tau_Fp"][p][1],
            "tau_Z": ts["tau_Z"][1],
        })

    a7 = global_f7_torsion_n7()
    ts7 = tau_spectrum(a7, max_r=1, primes=(7,), include_Z=True)
    f7m = fano_deletion_minor_n7()
    tsf = tau_spectrum(f7m, max_r=1, primes=(2, 3), include_Z=True)
    t5 = deg2_pure_pp_n5()
    ts5 = tau_spectrum(t5, max_r=2, primes=(2, 3, 5, 7), include_Z=True)
    pw5 = pontryagin_torsion_witness(t5, q=0, r=2, L=1)
    _, lv5 = backward_preimage_levels(t5, 0)
    snf5 = snf_torsion_analysis([phi_upto_r(b, 2) for d in range(2) for b in lv5[d]], [1] * truncated_incidence_dim(5, 2))

    b8 = binary_pure_pp_n8()
    ts8 = tau_spectrum(b8, max_r=1, primes=(2, 3, 5), include_Z=True)
    b7 = binary_pure_pp_n7()
    ts7_bin = tau_spectrum(b7, max_r=1, primes=(2, 3, 5), include_Z=True)

    payload = {
        "global_Gp": gp_rows,
        "global_A7": {"n": 7, "rt": exact_rt(a7), "tau_Q": ts7["tau_Q"][1], "tau_F7": ts7["tau_Fp"][7][1]},
        "fano_minor_n7": {
            "n": 7,
            "rt": exact_rt(f7m),
            "q0_Q": tsf["per_state"][0]["Q"][1],
            "q0_F2": tsf["per_state"][0]["Fp"][2][1],
            "q0_F3": tsf["per_state"][0]["Fp"][3][1],
        },
        "deg2_pure_pp_n5": {
            "n": 5,
            "k": len(t5),
            "rt": exact_rt(t5),
            "tau_Q": ts5["tau_Q"][2],
            "tau_Z": ts5["tau_Z"][2],
            "SNF": snf5["smith_factors"],
            "D_min": pw5["D_min"],
        },
        "binary_pure_pp_n8": {"n": 8, "rt": exact_rt(b8), "sc": is_strongly_connected(b8), "q2": ts8["per_state"][2]},
        "binary_pure_pp_n7": {"n": 7, "rt": exact_rt(b7), "sc": is_strongly_connected(b7), "q0": ts7_bin["per_state"][0]},
    }
    save_json("round4_torsion_2_0.json", payload)
    return payload


def run_atg_2_0() -> Dict[str, Any]:
    tr_b = binary_3way_rankdrop_n6()
    Tb = multi_word_orbit_tensor(tr_b, [[0], [0, 1], [0, 0, 0, 1]])["tensor"]
    S1, _, _ = smith_normal_decomp(Matrix(Tb.reshape(6, 36).tolist()))
    snf1 = sorted(abs(int(S1[i, i])) for i in range(6) if int(S1[i, i]) != 0)
    pair_b = bipartite_fiber_intersection_analysis(tr_b, [0], [0, 1], primes=(2,))

    tr_q = pure_3way_rankdrop_n4()
    Tq = multi_word_orbit_tensor(tr_q, [[0], [1], [2]])["tensor"]
    Sq, _, _ = smith_normal_decomp(Matrix(Tq.reshape(4, 16).tolist()))
    snfq = sorted(abs(int(Sq[i, i])) for i in range(4) if int(Sq[i, i]) != 0)

    tr_ing = ingleton_violator_n4()
    ing = multi_word_ingleton_check(tr_ing[1:5])
    slack = renyi2_shearer_slack(
        [8] + [1] * 8,
        [[0, 1, 2, 3, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 2, 3, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 2]],
    )
    a16 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 9, 9, 9, 9]
    b16 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10, 11, 12, 13, 14]
    d1_a = diagonal_adelic_fiber_chain([a16, b16], [0])["D_arith"]
    d1_ab = diagonal_adelic_fiber_chain([a16, b16], [0, 1])["D_arith"]

    payload = {
        "binary_3way_drop_n6": {"rt": exact_rt(tr_b), "SNF_F1": snf1, "pair_0_01_SNF": pair_b["smith_factors"]},
        "quaternary_3way_drop_n4": {"rt": exact_rt(tr_q), "SNF_F1": snfq},
        "ingleton_violator_n4": ing,
        "renyi2_shearer_slack_n9": slack,
        "D_arith_16state": {"D1_a": d1_a, "D1_ab": d1_ab},
    }
    save_json("round4_atg_2_0.json", payload)
    return payload


def run_cerny_fusion_and_atlas() -> Dict[str, Any]:
    tb4 = two_block(4, 2, 1)
    dec4 = safe_set_deg2_decomposition(tb4["trans"], tb4["S_mask"], h=7)
    fc9 = full_cycle_sharp(9, 2, 1)
    dec_fc9 = safe_set_deg2_decomposition(fc9["trans"], fc9["S_mask"], h=4)

    atlas_rows: List[Dict[str, Any]] = []
    for entry in get_round4_extended_atlas():
        tr = entry["trans"]
        n = entry["n"]
        inv = t_adic_resolvent_invariants(tr, compute_expected_rt=(n <= 6))
        tw = spectral_tower(tr, max_r=min(3, n))
        atlas_rows.append({
            "name": entry["name"],
            "family": entry["family"],
            "n": n,
            "k": entry["k"],
            "sc": is_strongly_connected(tr),
            "rt": inv["rt"],
            "rho_mix": tw["rho_mix"],
            "rho2": tw["rho_by_r"].get(2),
            "sum_N2": inv["sum_expected_pair_merge"],
            "E_T_reset": inv["expected_reset_time"],
        })

    payload = {
        "twoblock_421": dec4,
        "fullcycle_921": dec_fc9,
        "atlas_45": atlas_rows,
    }
    save_json("round4_cerny_fusion.json", payload)
    return payload


def write_summary(reset_data: Dict[str, Any], torsion_data: Dict[str, Any], atg_data: Dict[str, Any], fusion_data: Dict[str, Any]) -> None:
    lines = [
        "# Round 4 Experimental Summary",
        "",
        "Generated reproducibly by `experiments/run_round4_experiments.py`.",
        "",
        "## 1. Exact Cerny & AGV Reset Moments + Schoenberg -Delta_*|_V > 0",
        "",
        "| n | E[T_reset(C_n)] | Var(T_reset(C_n)) | E[T_reset(AGV_W_n)] | 1^T N_2(C_n) 1 |",
        "|---:|---:|---:|---:|---:|",
    ]
    agv_by_n = {r["n"]: r for r in reset_data["agv_duality"]}
    for r in reset_data["cerny_reset_and_variance"]:
        n = r["n"]
        agv_e = agv_by_n[n]["E_T_reset"] if n in agv_by_n else "—"
        lines.append(f"| {n} | {int(r['E_T_reset'])} | {r['Var_T']:.2f} | {agv_e} | {r['sum_N2_exact']} |")

    lines.extend([
        "",
        "## 2. Arithmetic Torsion 2.0 Highlights",
        f"- Global F_7 vs Q at n=7 (< 9 = |G_7|): `A_7` rt={torsion_data['global_A7']['rt']}, tau_Q={torsion_data['global_A7']['tau_Q']}, tau_F7={torsion_data['global_A7']['tau_F7']}.",
        f"- Minimal n=5, r=2 Global Pure 2-Power: `deg2_pure_pp_n5` SNF={torsion_data['deg2_pure_pp_n5']['SNF']}, D_min={torsion_data['deg2_pure_pp_n5']['D_min']}, tau_Q={torsion_data['deg2_pure_pp_n5']['tau_Q']} < tau_Z={torsion_data['deg2_pure_pp_n5']['tau_Z']}.",
        f"- First Binary (k=2) SC Pure 2-Power (`n=8`, q=2): tau_Q=tau_F2=tau_F3={torsion_data['binary_pure_pp_n8']['q2']['Q'][1]} < {torsion_data['binary_pure_pp_n8']['q2']['Z'][1]}=tau_Z.",
        "",
        "## 3. Multi-Site ATG 2.0 & Problem 4 Degree-2 Decomposition",
        f"- Binary SC 3-way mod-2 rank drop (`n=6`): SNF(F_1)={atg_data['binary_3way_drop_n6']['SNF_F1']}, pairwise={atg_data['binary_3way_drop_n6']['pair_0_01_SNF']}.",
        f"- 4-word Ingleton violation (`n=4` SC): Ing = {atg_data['ingleton_violator_n4']['Ing']:.6f} < 0.",
        f"- Weighted n=9 Renyi-2 Shearer slack = {atg_data['renyi2_shearer_slack_n9']:.6f} < 0.",
        f"- TwoBlock(4,2,1) size_rank={fusion_data['twoblock_421']['size_rank']}, resid={[x['resid'] for x in fusion_data['twoblock_421']['trajectory']]}.",
        f"- Round 4 Extended Atlas size: {len(fusion_data['atlas_45'])} DFAs.",
    ])
    path = os.path.join(RESULTS_DIR, "SUMMARY_ROUND4.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    reset_data = run_reset_spectral_and_control()
    torsion_data = run_torsion_2_0()
    atg_data = run_atg_2_0()
    fusion_data = run_cerny_fusion_and_atlas()
    write_summary(reset_data, torsion_data, atg_data, fusion_data)
    print("Round 4 experiments completed successfully.")


if __name__ == "__main__":
    main()
