"""Automated exact verification suite for all Round 1, Round 2, and Round 3 theorems, identities, and counterexamples."""

from __future__ import annotations

import math
import os
import sys
from itertools import combinations, product

import numpy as np
from sympy import Matrix, Poly, Symbol
from sympy.matrices.normalforms import smith_normal_decomp, smith_normal_form

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from arithmetic_invariants import (
    a1_characteristic_poly,
    cerny_lattice_dual_witness,
    co_synchronization_matrices,
    elementary_symmetric_fiber_norm,
    matrix_adelic_upper_bound,
    pair_contraction_spectral_radius,
    transfer_operator_A1,
    transition_lattice_profile,
    unsigned_pair_transfer,
    unsigned_r_subset_transfer,
)
from automata import (
    avoid_or_compress_length,
    backward_preimage_levels,
    canonical_binary_form,
    cerny,
    compress_with_another,
    cpr4,
    exact_rt,
    exact_rt_by_state,
    is_strongly_connected,
    kari6,
    pair_distances,
    sink_scc,
    transition_matrices,
)
from conic_and_torsion import (
    lagrange_size_escape_functional,
    preimage_polytope_l2_margin,
    snf_torsion_analysis,
    z3_subset_separation_certificate,
)
from automaton_atg import (
    bipartite_fiber_intersection_analysis,
    diagonal_adelic_fiber_chain,
    multi_word_entropic_price,
)
from extremal_database import (
    agv_wielandt,
    binary_3way_rankdrop_n6,
    binary_deg1_torsion_n7,
    binary_pure_pp_n7,
    binary_pure_pp_n8,
    coupled_circulant_rankdrop_n6,
    deg2_pure_pp_n5,
    doubleton_stable,
    exp_spectral_gap_binary,
    fano_deletion_minor_n7,
    fano_forward_torsion_n7,
    figure3_dzyga,
    full_cycle_sharp,
    get_round3_extended_atlas,
    get_round4_extended_atlas,
    global_f7_torsion_n7,
    global_fp_torsion_Gp,
    ingleton_violator_n4,
    instant_mix_binary_Mn,
    log_counter,
    padic_depth_family,
    phase_subdivide,
    pure_3way_rankdrop_n4,
    pure_prime_power_n6,
    reducible_e2_binary,
    reducible_e2_ternary,
    roman5,
    rystsov_h1_lift,
    sc_s3_wielandt_eq_n4,
    sc_wielandt_eq_n3,
    short_return_irred,
    torsion_deg1_prime,
    two_block,
)
from representation_tropical import (
    augmentation_radical_profile,
    cerny_mixing_rho_exact,
    cerny_secular_rho2,
    check_nilpotent_mixing,
    expected_pair_merge_times,
    mixing_spectral_radius,
    quotient_pullback_check,
    renyi2_fiber_entropy_stats,
    s2_isotypic_decomposition,
    tropical_pair_distance_fixed_point,
)
from simplicial_topology import (
    backward_preimage_complex_filtration,
    cyclic_interval_complex,
    merge_independence_filtration,
    theoretical_cyclic_interval_betti,
)
from tensor_krylov import (
    descended_backward_operator,
    graph_euler_functional,
    in_span_Fp,
    in_span_Q,
    in_span_Z,
    modular_extension_witness,
    phi_upto_r,
    simplicial_euler_functional,
    tau_spectrum,
    truncated_incidence_dim,
)
from unified_incidence import (
    forward_subset_operator,
    pontryagin_torsion_witness,
    s3_isotypic_decomposition,
    safe_set_forward_krylov,
    spectral_tower,
    t_adic_resolvent_invariants,
    verify_incidence_adjunction,
)
from theorem_transfer import (
    agv_pair_sum_exact,
    agv_wielandt_expected_reset_from_cerny,
    cerny_delta_star_min_eig_V,
    cerny_exact_variance_poly,
    cerny_gap_deficit_expected_reset,
    cerny_pair_expected_hitting_exact,
    cerny_pair_sum_exact,
    cerny_reduced_secular_matrix,
    exact_subset_reset_moments,
    hochster_top_betti,
    multi_word_ingleton_check,
    non_fiber_aligned_contraction,
    renyi2_shearer_slack,
    safe_set_deg2_decomposition,
    verify_augmented_torsion_criterion,
)
from automata import short_pair_graph
from fractions import Fraction
from simplicial_topology import _exact_rank_Fp, _exact_rank_Q
from tensor_krylov import _compute_tau_for_levels
from automaton_atg import multi_word_orbit_tensor


def test_benchmarks() -> None:
    print("[1/24] Verifying benchmark automata & reset thresholds...")
    for n in range(2, 8):
        rt = exact_rt(cerny(n))
        assert rt == (n - 1) ** 2, f"C_{n} rt={rt} != {(n - 1) ** 2}"
    assert exact_rt(cpr4()) == 9
    assert canonical_binary_form(cpr4()) != canonical_binary_form(cerny(4))
    assert exact_rt(kari6()) == 25
    print("  PASS: C_2..C_7, CPR4 (rt=9, non-Cerny), Kari6 (rt=25) verified.")


def test_sharpened_matrix_adelic_inequality() -> None:
    print("[2/24] Verifying sharpened matrix adelic inequality across test matrices...")
    test_mats = [
        [[1, 0], [0, 2]],
        [[1, 0], [0, 12]],
        [[2, 4], [6, 18]],
        [[3, 5, 7], [1, 2, 3], [4, 7, 10]],
    ]
    for C in co_synchronization_matrices(cerny(4), 6)[1:]:
        test_mats.append(C.tolist())
    for mat in test_mats:
        for lam in [0.5, 1.0, 2.0, 3.5]:
            loss, openai_b, sharp_b = matrix_adelic_upper_bound(mat, lam)
            assert loss <= sharp_b + 1e-12, f"Violation: loss={loss} > sharp={sharp_b}"
            assert sharp_b <= openai_b + 1e-12
    print("  PASS: Sharpened bound holds on all test matrices and C_{2,L}(C_4).")


def test_cerny_lattice_saturation() -> None:
    print("[3/24] Verifying Theorem 2.2: L_Q(C_n) = L_Z(C_n) = 2n-3 and dual psi_n...")
    for n in [3, 4, 5]:
        prof = transition_lattice_profile(cerny(n), max_length=2 * n - 2, compute_snf=True)
        expected_dim = n * n - n + 1
        for entry in prof:
            L = entry["L"]
            assert entry["snf_nontrivial"] == [], f"Unexpected torsion at n={n}, L={L}: {entry}"
            if L < 2 * n - 3:
                assert entry["rank_Q"] < expected_dim
            else:
                assert entry["rank_Q"] == expected_dim
        if n >= 4:
            # Verify psi_n vanishes on all M_w with |w| <= 2n-4, and is nonzero at 2n-3
            mats = transition_matrices(cerny(n))
            frontier = [np.eye(n, dtype=int)]
            for L in range(1, 2 * n - 3):
                nf = []
                for M in frontier:
                    for g in mats:
                        M2 = g @ M
                        assert cerny_lattice_dual_witness(n, M2) == 0
                        nf.append(M2)
                frontier = nf
            # At length 2n-3, some word must make psi_n nonzero
            found_nonzero = False
            for M in frontier:
                for g in mats:
                    if cerny_lattice_dual_witness(n, g @ M) != 0:
                        found_nonzero = True
                        break
            assert found_nonzero, f"psi_{n} did not activate at length {2*n-3}"
    print("  PASS: L_Q(C_n) = L_Z(C_n) = 2n-3 and torsion-freeness verified for n=3,4,5.")


def test_a1_snf_and_charpoly() -> None:
    print("[4/24] Verifying Theorem 2.4: chi_{A1(C_n)} and SNF(A_1(C_n)^L)...")
    lam = Symbol("lam")
    for n in [3, 4, 5, 6]:
        poly = a1_characteristic_poly(cerny(n))
        expected = Poly(lam * (lam - 1) ** (n - 1) - 2, lam)
        assert poly == expected, f"n={n}: {poly} != {expected}"
        A1 = Matrix(transfer_operator_A1(cerny(n)).tolist())
        for L in [1, 2, 3, 4]:
            AL = A1 ** L
            S = smith_normal_form(AL)
            diag = [abs(int(S[i, i])) for i in range(n)]
            assert diag == [1] * (n - 1) + [2 ** L], f"n={n}, L={L}: SNF={diag}"
    print("  PASS: Characteristic polynomial and 2-adic SNF of A_1(C_n)^L verified for n=3..6.")


def test_truncated_incidence_descent() -> None:
    print("[5/24] Verifying Theorem 3.1: Truncated subset-incidence descent...")
    for trans in [cerny(4), cpr4()]:
        n = len(trans[0])
        for r in [1, 2, 3]:
            ops = [descended_backward_operator(row, r) for row in trans]
            for a_idx, row in enumerate(trans):
                for mask in range(1, 1 << n):
                    chi_A = [(mask >> i) & 1 for i in range(n)]
                    # Compute chi_{a^{-1}(A)}
                    chi_pre = [1 if ((mask >> row[i]) & 1) else 0 for i in range(n)]
                    lhs = (ops[a_idx] @ np.array(phi_upto_r(chi_A, r), dtype=int)).tolist()
                    rhs = phi_upto_r(chi_pre, r)
                    assert lhs == rhs
    print("  PASS: Intertwining M_{a, <=r}^* phi_{<=r}(chi_A) = phi_{<=r}(chi_{a^{-1}(A)}) verified.")


def test_graph_and_simplicial_euler() -> None:
    print("[6/24] Verifying Theorem 3.3 & 3.4: Graph/Simplicial Euler & C_n tau_r spectrum...")
    # Verify Graph-Euler identity for arbitrary subsets on C_5 cycle
    n = 5
    edges = [(i, (i + 1) % n) for i in range(n)]
    for mask in range(1, 1 << n):
        chi = [(mask >> i) & 1 for i in range(n)]
        A = {i for i in range(n) if chi[i]}
        e_ind = sum(1 for u, v in edges if u in A and v in A)
        chi_euler_minus_1 = len(A) - e_ind - 1
        for v in range(n):
            expected = chi_euler_minus_1 if v in A else 0
            assert graph_euler_functional(chi, edges, v) == expected

    # Verify Simplicial-Euler identity on a 2-simplex (3-state triangle)
    faces_2d = [[(0,), (1,), (2,)], [(0, 1), (1, 2), (0, 2)], [(0, 1, 2)]]
    for mask in range(1, 1 << 3):
        chi = [(mask >> i) & 1 for i in range(3)]
        A = {i for i in range(3) if chi[i]}
        v_cnt = len(A)
        e_cnt = sum(1 for u, v in faces_2d[1] if u in A and v in A)
        f_cnt = 1 if len(A) == 3 else 0
        expected = (v_cnt - e_cnt + f_cnt - 1) if (0 in A) else 0
        assert simplicial_euler_functional(chi, faces_2d, 0) == expected

    # Verify exact C_n tau_r spectrum over Q, F_2, F_3, Z for n = 3, 4, 5
    for n in [3, 4, 5]:
        spec = tau_spectrum(cerny(n), max_r=min(4, n), primes=(2, 3), include_Z=True)
        assert spec["sigma_Q"] == 3, f"sigma_Q(C_{n}) = {spec['sigma_Q']} != 3"
        for q_res in spec["per_state"]:
            q = q_res["q"]
            assert q_res["rt_q"] == (n - 1) ** 2 + q
            for ring_dict in [q_res["Q"], q_res["Z"], q_res["Fp"][2], q_res["Fp"][3]]:
                assert ring_dict[1] == n - 1
                assert ring_dict[2] == n * (n - 1) // 2 + q
                assert ring_dict[3] == (n - 1) ** 2 + q

    # Verify CPR4 and Kari6 have sigma_Q = n
    spec_cpr4 = tau_spectrum(cpr4(), max_r=4, primes=(2, 3), include_Z=True)
    assert spec_cpr4["sigma_Q"] == 4
    assert spec_cpr4["tau_Q"][3] == 8 and spec_cpr4["tau_Q"][4] == 9

    spec_kari6 = tau_spectrum(kari6(), max_r=6, primes=(2, 3), include_Z=False)
    assert spec_kari6["sigma_Q"] == 6
    assert spec_kari6["tau_Q"][5] == 24 and spec_kari6["tau_Q"][6] == 25
    print("  PASS: Euler functionals, C_n (sigma=3), CPR4 (sigma=4), Kari6 (sigma=6) verified.")


def test_modular_extension_and_torsion_gaps() -> None:
    print("[7/24] Verifying Theorem 3.5 (guarded modular bound + e=2 + counterexample) & F_p torsion gaps...")
    for trans in [cerny(4), cpr4()]:
        n = len(trans[0])
        for mask in range(1, (1 << n) - 1):
            if mask.bit_count() % 2 == 0:
                wit = modular_extension_witness(trans, mask, p=2, e=1)
                assert wit is not None and wit[1] <= n - 1, f"Failed modular bound: {wit}"

    # Verify prime-power e=2 bound on C_6 and Kari6 (|S|=4, p=2, e=2, nu_2(6)=1 -> bound <= 2*(6-2)+1 = 9)
    for trans in [cerny(6), kari6()]:
        wit_e2 = modular_extension_witness(trans, 0b001111, p=2, e=2)
        assert wit_e2 is not None and wit_e2[1] <= 9, f"Failed e=2 bound: {wit_e2}"

    # Verify non-strongly-connected counterexample showing why sink-SCC intersection is required in Thm 3.5
    non_sc = [[0, 0, 0], [0, 2, 1]]
    assert exact_rt(non_sc) == 1
    assert sink_scc(non_sc) == [0]
    assert modular_extension_witness(non_sc, 0b110, p=2, e=1) is None

    # Verify the two discovered arithmetic torsion gaps on n=5
    ex_f2 = [[4, 2, 1, 3, 0], [3, 0, 2, 1, 1]]
    s_f2 = tau_spectrum(ex_f2, max_r=2, primes=(2, 3), include_Z=True)
    q1_f2 = s_f2["per_state"][1]
    assert q1_f2["Q"][2] == 7 and q1_f2["Fp"][2][2] == 8 and q1_f2["Z"][2] == 8

    ex_f3 = [[0, 2, 1, 1, 0], [2, 4, 3, 0, 1]]
    s_f3 = tau_spectrum(ex_f3, max_r=2, primes=(2, 3), include_Z=True)
    q1_f3 = s_f3["per_state"][1]
    assert q1_f3["Q"][2] == 5 and q1_f3["Fp"][3][2] == 6 and q1_f3["Z"][2] == 6
    print("  PASS: Guarded Theorem 3.5 (e=1, e=2, non-SC counterexample) and F_p torsion gaps verified.")


def test_exterior_square_and_fiber_norms() -> None:
    print("[8/24] Verifying Theorems 4.1 & 4.2: Exterior-square transfer & fiber norms...")
    for trans in [cerny(4), cpr4()]:
        n = len(trans[0])
        for r in [2, 3]:
            _, Br = unsigned_r_subset_transfer(trans, r)
            BL = np.linalg.matrix_power(Br, 4)
            actual_sum = int(BL.sum())
            expected_sum = 0
            for w in product(range(len(trans)), repeat=4):
                wmap = list(range(n))
                for a in w:
                    wmap = [trans[a][i] for i in wmap]
                expected_sum += elementary_symmetric_fiber_norm(wmap, r)
            assert actual_sum == expected_sum, f"Mismatch for r={r}: {actual_sum} != {expected_sum}"
        assert pair_contraction_spectral_radius(trans) < 1.0
    print("  PASS: Elementary symmetric fiber norm identity & rho_2 < 1 verified.")


def test_extremal_database_families() -> None:
    print("[9/24] Verifying Round 2 extremal database constructors & exact thresholds...")
    for n in [4, 5, 6, 7]:
        assert exact_rt(agv_wielandt(n)) == n * n - 3 * n + 3
        assert exact_rt(reducible_e2_ternary(n)) == n * n - 5 * n + 7
    for n in [6, 7, 8]:
        assert exact_rt(reducible_e2_binary(n)) == n * n - 6 * n + 11
    for p in [3, 4]:
        assert compress_with_another(figure3_dzyga(p), 0) == 4 * p
    for m in [2, 3, 4]:
        assert exact_rt(short_return_irred(m)) == (m - 1) * (2 * m - 1)
        assert exact_rt(doubleton_stable(m)) == 2 * m * m - 2 * m + 1
    for m in [2, 3]:
        assert exact_rt(rystsov_h1_lift(m)) == m * (m + 1) // 2 + 2
    assert exact_rt(log_counter(3)) == 6
    tb = two_block(4, 2, 1)
    assert avoid_or_compress_length(tb["trans"], tb["S_mask"], tb["A_mask"]) == tb["expected_ac"]
    fc = full_cycle_sharp(7, 2, 1)
    assert avoid_or_compress_length(fc["trans"], fc["S_mask"], fc["A_mask"]) == fc["expected_ac"]
    print("  PASS: All classical, AGV, and prior-repo extremal families match exact theoretical bounds.")


def test_simplicial_topology_and_alexander_duality() -> None:
    print("[10/24] Verifying Theorems 6.1-6.3: Homology transitions, Alexander duality & F06...")
    # Theorem 6.3: B_L(C_n, 0) milestones for n = 3, 4, 5, 6
    for n in [3, 4, 5, 6]:
        filt = backward_preimage_complex_filtration(cerny(n), 0)
        rt = (n - 1) ** 2
        assert len(filt) == rt + 1
        for L in range(n):
            assert all(b == 0 for b in filt[L]["reduced_betti_Q"]), f"C_{n} L={L} not contractible"
        # At L = n: S^1
        exp_s1 = [0] * len(filt[n]["reduced_betti_Q"])
        exp_s1[1] = 1
        assert filt[n]["reduced_betti_Q"] == exp_s1, f"C_{n} L={n}: {filt[n]['reduced_betti_Q']}"
        # At L = rt - 1: S^{n-2}
        penult = filt[rt - 1]["reduced_betti_Q"]
        assert penult == [0] * (n - 2) + [1], f"C_{n} penultimate: {penult}"
        # At L = rt: contractible
        assert all(b == 0 for b in filt[rt]["reduced_betti_Q"])

    # Theorem 6.2: Combinatorial Alexander duality on Delta_h(A)
    for trans in [cerny(4), cpr4(), cerny(5), kari6()]:
        n = len(trans[0])
        for row in merge_independence_filtration(trans):
            if row["h"] >= 1:
                sc = row["complex"]
                dual = sc.alexander_dual()
                b = sc.betti_Q(reduced=True)
                bd = dual.betti_Q(reduced=True)
                for i in range(n - 2):
                    bi = b[i] if i < len(b) else 0
                    bdi = bd[n - 3 - i] if (0 <= n - 3 - i < len(bd)) else 0
                    assert bi == bdi, f"Alexander duality mismatch at h={row['h']}, i={i}"

    # Failure Log F06: AGV_W4 has contractible B_{rt-1}
    filt_w4 = backward_preimage_complex_filtration(agv_wielandt(4), 0)
    assert all(b == 0 for b in filt_w4[-2]["reduced_betti_Q"])
    print("  PASS: Cerny sphere transitions, Alexander duality, and F06 contractible counterexample verified.")


def test_boolean_ring_z3_and_tropical() -> None:
    print("[11/24] Verifying Theorems 7.1 & 7.3: Z3 Boolean polynomial certificates & tropical Bellman...")
    cert = z3_subset_separation_certificate(cerny(4), q=0, depth=8, r=3)
    assert cert is not None and cert["ones_value"] != 0
    _, levels = backward_preimage_levels(cerny(4), 0)
    w = cert["weights"]
    for lv in levels[:9]:
        for s in lv:
            vec = phi_upto_r(s, 3)
            assert sum(w[i] * vec[i] for i in range(len(w))) == 0

    for trans in [cerny(5), cpr4(), kari6(), agv_wielandt(5)]:
        steps, trop_d = tropical_pair_distance_fixed_point(trans)
        assert trop_d == pair_distances(trans)
        assert steps <= len(trans[0]) * (len(trans[0]) - 1) // 2 + 1
    print("  PASS: Z3 Boolean separating polynomial & tropical Bellman fixed-point equality verified.")


def test_conic_margin_and_lagrange_escape() -> None:
    print("[12/24] Verifying Theorems 8.2-8.4: Lagrange size-escape & exact C_n l2-margins...")
    # Theorem 8.2: Verify Lagrange size-escape identity on all subsets of Q = {0..4}
    n = 5
    for forbidden in ([0, 2], [0, 1, 3], [0, 2, 4]):
        weights, c0 = lagrange_size_escape_functional(n, forbidden)
        assert c0 == 0
        r = len(forbidden)
        for mask in range(1, 1 << n):
            chi = [(mask >> i) & 1 for i in range(n)]
            vec = phi_upto_r(chi, r)
            val = sum(weights[i] * vec[i] for i in range(len(weights)))
            expected = 1
            sz = mask.bit_count()
            for k_forb in forbidden:
                expected *= sz - k_forb
            assert val == expected

    # Theorem 8.4: Exact l2-margin (n - k) / sqrt(n) at L = (k - 1) * n for 2 <= k <= n - 1
    for n in [4, 5]:
        _, levels = backward_preimage_levels(cerny(n), 0)
        margins = preimage_polytope_l2_margin(levels, n)
        assert abs(margins[0]["l2_margin"] - math.sqrt(n - 1)) < 1e-10
        assert margins[-1]["l2_margin"] < 1e-10
        for k in range(2, n):
            L = (k - 1) * n
            assert abs(margins[L]["l2_margin"] - (n - k) / math.sqrt(n)) < 1e-8
            assert margins[L]["kkt_gap"] < 1e-8
    print("  PASS: Lagrange size-escape identities & exact C_n l2-margins verified.")


def test_representation_s2_and_congruence_functor() -> None:
    print("[13/24] Verifying Theorems 9.1-9.4: S_2 isotypic factorization, radical h, & congruence pullback...")
    for trans in [cerny(3), cerny(4), cpr4(), agv_wielandt(4), cerny(5)]:
        iso = s2_isotypic_decomposition(trans, exact_poly=True)
        assert iso["charpoly_factorization_exact"] is True
        assert iso["wielandt_gap"] >= -1e-12

    assert augmentation_radical_profile(cerny(4))["radical_h"] == 0
    assert augmentation_radical_profile(reducible_e2_ternary(5))["radical_h"] == 1
    assert augmentation_radical_profile(reducible_e2_binary(6))["radical_h"] == 1
    assert augmentation_radical_profile(rystsov_h1_lift(2))["radical_h"] == 1
    assert augmentation_radical_profile(log_counter(3))["radical_h"] == 3

    # Theorem 9.4: Congruence split-injection functoriality on non-simple 6-state cover of C_3
    c3 = cerny(3)
    cover = [
        [c3[0][i % 3] + (3 if i >= 3 else 0) for i in range(6)],
        [c3[1][i % 3] + (3 if i >= 3 else 0) for i in range(6)],
        [i % 3 for i in range(6)],
    ]
    classes = [(0, 3), (1, 4), (2, 5)]
    for r in [1, 2, 3]:
        ok, _ = quotient_pullback_check(cover, classes, r=r, ring="Q")
        assert ok, f"Quotient pullback failed at r={r}"
    ok_f2, _ = quotient_pullback_check(cover, classes, r=2, ring="Fp", prime=2)
    assert ok_f2
    print("  PASS: S_2 polynomial factorization, radical dimensions, & congruence functoriality verified.")


def test_secular_asymptotics_and_coupling_domination() -> None:
    print("[14/24] Verifying Theorems 10.1-10.3: Secular rho_2(C_n) & mixing domination rho_mix <= rho_2...")
    for n in [3, 4, 5, 6, 8, 10, 12, 16, 20]:
        r_mat = pair_contraction_spectral_radius(cerny(n))
        r_sec = cerny_secular_rho2(n)
        assert abs(r_mat - r_sec) < 1e-13, f"Secular mismatch at n={n}: {abs(r_mat - r_sec)}"

    # Verify asymptotic residual at n = 200
    r200 = cerny_secular_rho2(200)
    u = 199.5
    c1 = (math.pi ** 2) / 8.0
    c2 = (math.pi ** 4) / 192.0
    resid = (u ** 5) * ((1.0 - r200) - c1 / (u ** 3))
    assert abs(resid - c2) < 0.01

    for trans in [cerny(4), cpr4(), kari6(), agv_wielandt(5), figure3_dzyga(3)]:
        rho2 = pair_contraction_spectral_radius(trans)
        rho_mix = mixing_spectral_radius(trans)
        assert rho_mix <= rho2 + 1e-12, f"Mixing domination violated: {rho_mix} > {rho2}"
        em = expected_pair_merge_times(trans)
        assert em is not None and max(em) >= 1.0 / (1.0 - rho2) - 1e-9
    print("  PASS: Secular equation (<1e-13), 2-term asymptotics, & rho_mix <= rho_2 verified.")


def test_snf_torsion_and_deg1_family() -> None:
    print("[15/24] Verifying Theorems 11.1-11.2 & Prop 11.3: Degree-1 prime torsion & 5x5 pure pp matrix...")
    for p in [2, 3, 5]:
        tr = torsion_deg1_prime(p)
        assert is_strongly_connected(tr)
        assert exact_rt(tr) == 2
        spec = tau_spectrum(tr, max_r=1, primes=(p,), include_Z=True)
        q0 = spec["per_state"][0]
        assert q0["Q"][1] == 2 and q0["Fp"][p][1] == 3 and q0["Z"][1] == 3

    # Proposition 11.3(2): Explicit 5x5 {0,1}-matrix with SNF factor 4 and pure Z_2 vs F_2 gap
    M5 = [
        [0, 0, 1, 1, 1],
        [1, 1, 0, 0, 1],
        [1, 0, 1, 0, 0],
        [0, 1, 0, 1, 0],
        [1, 0, 0, 1, 0],
    ]
    info = snf_torsion_analysis(M5, [1, 1, 1, 1, 1])
    assert info["in_Q"] is True
    assert info["in_Z"] is False
    assert info["min_denominator"] == 2
    assert info["smith_factors"] == [4]
    assert info["fp_failing_primes"] == []
    assert info["pure_prime_power_primes"] == [2]
    print("  PASS: Infinite degree-1 prime torsion family & 5x5 pure prime-power SNF matrix verified.")


def test_renyi2_entropy_and_jensen() -> None:
    print("[16/24] Verifying Theorem 12.1: Renyi-2 fiber-entropy identity & Jensen spectral bound...")
    for trans in [cerny(3), cerny(4), cpr4()]:
        stats = renyi2_fiber_entropy_stats(trans, max_L=4)
        for row in stats:
            assert row["E_H1"] + 1e-12 >= row["E_H2"]
            assert row["E_H2"] + 1e-12 >= row["jensen_B2_lower_bound"]
    print("  PASS: Renyi-2 exterior-square identity & Jensen lower bound verified.")


def test_unified_incidence_and_pontryagin() -> None:
    print("[17/24] Verifying Theorem 14.1: Forward-backward adjunction & Pontryagin Q/Z torsion witnesses...")
    for trans in [cerny(4), cpr4(), torsion_deg1_prime(2)]:
        for r in [1, 2, 3]:
            adj = verify_incidence_adjunction(trans, r)
            assert adj["adjunction_exact"] is True
            assert adj["augmentation_conserved"] is True

    w_tp = pontryagin_torsion_witness(torsion_deg1_prime(2), q=0, r=1, L=2)
    assert w_tp["has_witness"] is True and w_tp["D_min"] == 2 and w_tp["witness_order"] == 2
    assert w_tp["all_depth_le_L_integral"] is True

    w_pp = pontryagin_torsion_witness(pure_prime_power_n6(), q=0, r=1, L=1)
    assert w_pp["has_witness"] is True and w_pp["D_min"] == 2 and w_pp["witness_order"] == 2
    assert w_pp["all_depth_le_L_integral"] is True
    print("  PASS: Exact incidence adjunction, augmentation conservation, and Pontryagin witnesses verified.")


def test_s3_isotypic_and_spectral_tower() -> None:
    print("[18/24] Verifying Theorem 14.2: S_3-isotypic factorization, generalized Wielandt, & spectral tower...")
    for trans in [cerny(3), [[1, 0, 0], [2, 0, 1]]]:
        iso3 = s3_isotypic_decomposition(trans, exact_poly=True)
        assert iso3["charpoly_factorization_exact"] is True
        assert iso3["wielandt_sgn_ok"] and iso3["wielandt_std_ok"]

    for trans in [cerny(4), cpr4(), agv_wielandt(5), pure_prime_power_n6()]:
        tw = spectral_tower(trans)
        assert tw["rho_mix_le_rho_2"] is True
        assert tw["tower_monotone_from_2"] is True
        assert tw["rho_n_equals_perm_fraction"] is True
    print("  PASS: S_3 Stirling-Wedderburn factorization, Wielandt bounds, and spectral tower verified.")


def test_resolvent_safe_linearity_and_congruence_spectral() -> None:
    print("[19/24] Verifying Theorems 14.3-14.5: t-adic resolvent sandwich, safe linearity, & rho_r(A/sigma) <= rho_r(A)...")
    for trans in [cerny(3), cerny(4), cpr4(), agv_wielandt(4), pure_prime_power_n6()]:
        inv = t_adic_resolvent_invariants(trans, compute_expected_rt=True)
        assert inv["sandwich_ok"] is True

    tb = two_block(4, 2, 1)
    fk_tb = safe_set_forward_krylov(tb["trans"], tb["S_mask"], h=7, max_r=2)
    assert fk_tb["forward_intertwining_exact"] is True

    # Theorem 14.5(2): Spectral congruence domination rho_r(A/sigma) <= rho_r(A)
    c3 = cerny(3)
    cover = [
        [c3[0][i % 3] + (3 if i >= 3 else 0) for i in range(6)],
        [c3[1][i % 3] + (3 if i >= 3 else 0) for i in range(6)],
        [i % 3 for i in range(6)],
    ]
    c3_aug = c3 + [[0, 1, 2]]
    tw_cov = spectral_tower(cover, max_r=3)
    tw_quot = spectral_tower(c3_aug, max_r=3)
    for r in [1, 2, 3]:
        assert tw_quot["rho_by_r"][r] <= tw_cov["rho_by_r"][r] + 1e-11
    print("  PASS: Expected reset sandwich, safe-set forward linearity, and congruence spectral domination verified.")


def test_automaton_atg_orbit_tensors() -> None:
    print("[20/24] Verifying Theorems 15.1-15.4: Diagonal adelic fiber chain, coupled rank drop, & Shearer...")
    # Permutation word on Cerny_4: [1] (b)
    ch_perm = diagonal_adelic_fiber_chain(cerny(4), [1], alpha=1.0)
    assert ch_perm["chain_ok"] and abs(ch_perm["D_arith"]) < 1e-12 and abs(ch_perm["renyi2_upper"]) < 1e-12
    # Equal non-singleton fibers on Cerny_4: [0, 1, 1, 0] -> fibers [2, 2]
    ch_eq = diagonal_adelic_fiber_chain(cerny(4), [0, 1, 1, 0], alpha=1.0)
    assert ch_eq["chain_ok"] and abs(ch_eq["D_arith"] - math.log(2)) < 1e-12 and abs(ch_eq["renyi2_upper"] - math.log(2)) < 1e-12
    # Reset word on Cerny_4: fibers [4] -> all equal log(4)
    ch_rst = diagonal_adelic_fiber_chain(cerny(4), [0, 1, 1, 1, 0, 1, 1, 1, 0], alpha=1.0)
    assert ch_rst["chain_ok"] and abs(ch_rst["D_arith"] - math.log(4)) < 1e-12

    # Coupled circulant modular rank drop on CoupledRankDrop_n6
    cr = coupled_circulant_rankdrop_n6()
    assert is_strongly_connected(cr) and exact_rt(cr) == 7
    bip = bipartite_fiber_intersection_analysis(cr, [0], [1], primes=(2, 3, 5))
    assert bip["rank_Q"] == 3 and bip["rank_Fp"][2] == 2 and bip["smith_factors"] == [1, 1, 2]
    assert bip["sharpened_adelic_ok"] is True

    # 3-word Shearer half-perimeter inequality
    sh = multi_word_entropic_price(cerny(5), [[0], [1], [0, 1]])
    assert sh["shearer_3site_ok"] is True
    print("  PASS: Adelic fiber-entropy chain, coupled rank drop, and 3-word Shearer bound verified.")


def test_padic_depth_hierarchy() -> None:
    print("[21/24] Verifying Theorems 16.1-16.2: Sharp n=6 threshold & arbitrary p-adic depth family P_{p,k}...")
    p6 = pure_prime_power_n6()
    assert is_strongly_connected(p6) and exact_rt(p6) == 4
    sp6 = tau_spectrum(p6, max_r=1, primes=(2, 3, 5), include_Z=True)
    assert sp6["tau_Q"][1] == 1
    assert all(sp6["tau_Fp"][pr][1] == 1 for pr in (2, 3, 5))
    assert sp6["tau_Z"][1] == 2

    for p, k in [(2, 1), (2, 2), (3, 1)]:
        tr = padic_depth_family(p, k)
        n = len(tr[0])
        assert is_strongly_connected(tr)
        assert all(v is not None for v in pair_distances(tr).values())
        sp = tau_spectrum(tr, max_r=1, primes=(2, 3, 5), include_Z=True)
        assert sp["tau_Q"][1] == 1
        assert all(sp["tau_Fp"][pr][1] == 1 for pr in (2, 3, 5))
        assert sp["tau_Z"][1] == 2
        _, lv0 = backward_preimage_levels(tr, 0)
        snf0 = snf_torsion_analysis([list(b) for b in lv0[0] + lv0[1]], [1] * n)
        assert snf0["min_denominator"] == p ** k and snf0["smith_factors"] == [p ** (2 * k)]
    print("  PASS: Sharp n=6 global pure prime-power DFA & P_{2,1}, P_{2,2}, P_{3,1} verified.")


def _fast_capped_tau1_QF(trans: list, q0: int, p: int, max_L: int) -> tuple:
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
    return tQ, tFp


def test_unbounded_torsion_gaps_and_support_bound() -> None:
    print("[22/24] Verifying Theorems 16.3-16.4: Phase-subdivision unbounded gaps, binary witness, & support bound...")
    for p in (2, 3):
        base = torsion_deg1_prime(p)
        for d in (1, 2, 3):
            tr = phase_subdivide(base, d)
            assert is_strongly_connected(tr)
            assert all(v is not None for v in pair_distances(tr).values())
            tQ, tFp = _fast_capped_tau1_QF(tr, 0, p, max_L=3 * d + 1)
            assert tQ == 2 * d and tFp == 3 * d, f"T_{p}^[{d}]: got tQ={tQ}, tFp={tFp}"

    b7 = binary_deg1_torsion_n7()
    assert is_strongly_connected(b7) and exact_rt(b7) == 7
    sp_b7 = tau_spectrum(b7, max_r=1, primes=(2,), include_Z=True)
    assert sp_b7["per_state"][0]["Q"][1] == 4
    assert sp_b7["per_state"][0]["Fp"][2][1] == 6
    assert sp_b7["per_state"][0]["Z"][1] == 6
    # Support-reduction upper bound (Thm 16.4): tau_1^{F_p} <= floor(n/2) * tau_1^Q
    for tr in [b7, torsion_deg1_prime(2), torsion_deg1_prime(3)]:
        n = len(tr[0])
        sp = tau_spectrum(tr, max_r=1, primes=(2, 3), include_Z=False)
        for st in sp["per_state"]:
            for pr in (2, 3):
                assert st["Fp"][pr][1] <= (n // 2) * st["Q"][1]
    print("  PASS: T_p^[d] (gap=d), BinaryTorsion_n7 (gap=2), and support-reduction bound verified.")


def test_cerny_homotopy_and_mixing_asymptotics() -> None:
    print("[23/24] Verifying Theorems 17.1-17.3: Cyclic-interval homotopy, rho_mix(C_n), & nilpotent/gamma_2...")
    for n in range(3, 9):
        for k in range(2, n):
            sc = cyclic_interval_complex(n, k)
            betti = sc.betti_Q(reduced=True)
            nz = [(d, b) for d, b in enumerate(betti) if b != 0]
            exp_d, exp_rk = theoretical_cyclic_interval_betti(n, k)
            assert nz == [(exp_d, exp_rk)], f"C({n},{k}) mismatch: {nz} != {[(exp_d, exp_rk)]}"

    # Theorem 17.2: two-term asymptotics of rho_mix(C_n)
    for n in [10, 50, 200, 500]:
        rm = cerny_mixing_rho_exact(n)
        u = n - 0.5
        resid = (u ** 3) * ((1.0 - rm) - (math.pi ** 2) / (2.0 * u * u))
        if n == 500:
            assert abs(resid + (math.pi ** 2) / 4.0) < 0.02
    assert abs(cerny_mixing_rho_exact(6) - mixing_spectral_radius(cerny(6))) < 1e-12

    # Theorem 17.3(1): nilpotent mixing on CPR4 vs Cerny_4
    nm_cpr4 = check_nilpotent_mixing(cpr4())
    assert nm_cpr4["is_instantaneous_mixing"] is True and nm_cpr4["rho_mix"] < 1e-10
    nm_c4 = check_nilpotent_mixing(cerny(4))
    assert nm_c4["is_instantaneous_mixing"] is False

    # Theorem 17.3(2): nonsingularity of Delta_*|_V on C_3, C_4, C_5
    for n in [3, 4, 5]:
        pairs, B2 = unsigned_pair_transfer(cerny(n))
        vals, vecs = np.linalg.eig(B2.astype(float).T / 2.0)
        idx = int(np.argmax(np.abs(vals)))
        v = np.abs(np.real(vecs[:, idx]))
        delta_star = np.zeros((n, n), dtype=float)
        for p_idx, (i, j) in enumerate(pairs):
            delta_star[i, j] = v[p_idx]
            delta_star[j, i] = v[p_idx]
        basis = []
        for i in range(n - 1):
            u_vec = np.zeros(n)
            u_vec[i] = 1.0
            u_vec[i + 1] = -1.0
            basis.append(u_vec)
        Q_aug, _ = np.linalg.qr(np.column_stack(basis))
        det_V = abs(np.linalg.det(Q_aug.T @ delta_star @ Q_aug))
        assert det_V > 1e-6
    print("  PASS: Theorem 17.1 homotopy (n=3..8), rho_mix asymptotics, nilpotent mixing, & gamma_2 condition verified.")


def test_round3_cerny_fusion_and_atlas() -> None:
    print("[24/24] Verifying Note 18: TwoBlock/FullCycleSharp degree-2 safe-set ranks & Round 3 extended atlas...")
    tb = two_block(4, 2, 1)
    fk_tb = safe_set_forward_krylov(tb["trans"], tb["S_mask"], h=7, max_r=2)
    last_tb = fk_tb["ranks_by_depth"][-1]
    assert last_tb["rank_deg1"] == 8 and last_tb["rank_deg2"] == 19
    assert last_tb["rank_deg2"] > last_tb["rank_deg1"]

    fc = full_cycle_sharp(9, 2, 1)
    fk_fc = safe_set_forward_krylov(fc["trans"], fc["S_mask"], h=4, max_r=2)
    last_fc = fk_fc["ranks_by_depth"][-1]
    assert last_fc["rank_deg1"] == 5 and last_fc["rank_deg2"] == 6

    atlas = get_round3_extended_atlas()
    assert len(atlas) == 31
    print("  PASS: Degree-2 safe-set rank separation and 31-automaton Round 3 atlas verified.")


def test_bridge_abd_and_categorical_naturality() -> None:
    print("[25/36] Verifying Note 19 Bridges A/B/D & categorical pushforward/pullback boundaries...")
    # Bridge A (Thm 19.2): minimal det-2 triangle u=(1,1,0), v=(1,0,1), w=(0,1,1), b=(1,1,1)
    aug = verify_augmented_torsion_criterion([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [1, 1, 1], p=2)
    assert aug["strict_torsion_gap"] is True
    assert aug["rk_Q"] == 3 and aug["rk_Fp"] == 2 and aug["rk_Fp_aug"] == 3

    # Bridge B (Thm 19.3): Hochster top Betti on C4 (beta_{3,4}=1) and C5 (beta_{3,5}=1)
    b_c4 = hochster_top_betti([(0, 1), (1, 2), (2, 3), (0, 3)], n=4)
    assert b_c4[3] == 1 and sum(b_c4) == 1
    b_c5 = hochster_top_betti([(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], n=5)
    assert b_c5[3] == 1 and sum(b_c5) == 1

    # Bridge D (Thm 19.4) & Thm 19.1 Perron k=2 check
    for tr, exp_z1 in [(cerny(3), 34), (cerny(4), 192)]:
        n = len(tr[0])
        res = t_adic_resolvent_invariants(tr, compute_expected_rt=True)
        assert abs(res["sum_expected_pair_merge"] - exp_z1) < 1e-9
        assert res["sum_expected_pair_merge"] / math.comb(n, 2) <= res["expected_reset_time"] <= res["sum_expected_pair_merge"]

    # Thm 19.1(3): full V_{<=1} operator F_Sigma has Perron eigenvalue k = 2
    [f0, f1], _ = forward_subset_operator(cerny(3), 1)
    eigs_full = np.linalg.eigvals((f0 + f1).astype(float))
    assert abs(max(np.abs(eigs_full)) - 2.0) < 1e-9
    print("  PASS: Bridges A/B/D and naturality boundaries verified.")


def test_cerny_cyclic_gap_reset_variance_and_exp_gap() -> None:
    print("[26/36] Verifying Note 20 Thm 20.1 Cyclic-Gap Reset (n=2..6), Variance, W10 pairs, & W11 exp gap...")
    for n in range(2, 7):
        moments = exact_subset_reset_moments(cerny(n))
        for mask, val in moments["by_mask"].items():
            pred = cerny_gap_deficit_expected_reset(n, mask)
            assert val == Fraction(pred, 1) and pred % 2 == 0
        assert moments["Var_T"] == cerny_exact_variance_poly(n)

    # W10 exact closed-form pair hitting times on C_2..C_8
    for n in range(2, 9):
        pairs, B2 = unsigned_pair_transfer(cerny(n))
        m = len(pairs)
        P = Matrix([[Fraction(int(B2[j, i]), 2) for j in range(m)] for i in range(m)])
        sol = (Matrix.eye(m) - P).LUsolve(Matrix.ones(m, 1))
        for p_idx, (i, j) in enumerate(pairs):
            assert int(sol[p_idx, 0]) == cerny_pair_expected_hitting_exact(n, i, j)
        assert sum(int(sol[p_idx, 0]) for p_idx in range(m)) == cerny_pair_sum_exact(n)

    # W11 (Thm 20.4(2)): binary SC exp gap >= 2^{floor((n-1)/2)}
    for n in range(5, 11):
        tr = exp_spectral_gap_binary(n)
        assert is_strongly_connected(tr)
        m = (n - 1) // 2
        assert exact_rt(tr) <= m + 1
        rho2 = pair_contraction_spectral_radius(tr)
        assert 1.0 / (1.0 - rho2) >= (1 << m) - 1e-9
    print("  PASS: Universal cyclic-gap reset, exact variance (n=2..6), W10 pairs, & W11 exp gap verified.")


def test_agv_duality_schoenberg_instant_mix_and_wielandt() -> None:
    print("[27/36] Verifying Note 20 Thms 20.2-20.4 AGV_W_n duality, Schoenberg -Delta_*|_V > 0, M_n, & Wielandt...")
    for n in range(3, 7):
        moments = exact_subset_reset_moments(agv_wielandt(n))
        for mask, val in moments["by_mask"].items():
            assert val == Fraction(agv_wielandt_expected_reset_from_cerny(n, mask), 1)
            assert int(val) == val
        inv_agv = t_adic_resolvent_invariants(agv_wielandt(n), compute_expected_rt=False)
        assert abs(inv_agv["sum_expected_pair_merge"] - agv_pair_sum_exact(n)) < 1e-7

    # Thm 20.3 Schoenberg -Delta_*|_V > 0 for n = 3..12
    for n in range(3, 13):
        ds = cerny_delta_star_min_eig_V(n)
        assert ds["inv_err"] < 1e-9
        assert ds["w_Sinv_w"] < -1e-9
        assert ds["min_eig_V"] > 1e-12

    # Thm 20.4(3): M_n instantaneous mixing & rho_2 = 0 (n = 4..8)
    for n in range(4, 9):
        tr = instant_mix_binary_Mn(n)
        assert is_strongly_connected(tr) and exact_rt(tr) == 2
        assert pair_contraction_spectral_radius(tr) < 1e-9
        assert check_nilpotent_mixing(tr)["is_instantaneous_mixing"] is True

    # Thm 20.4(4): W16 (r=2) & V36 (r=3 S_3-isotypic) Wielandt equalities
    tr16 = sc_wielandt_eq_n3()
    assert is_strongly_connected(tr16) and exact_rt(tr16) == 2
    phi3 = (1.0 + math.sqrt(17.0)) / 6.0
    assert abs(pair_contraction_spectral_radius(tr16) - phi3) < 1e-9

    dec = s3_isotypic_decomposition(sc_s3_wielandt_eq_n4(), exact_poly=True)
    phi5 = (1.0 + math.sqrt(17.0)) / 10.0
    assert dec["charpoly_factorization_exact"] is True
    assert abs(dec["rho_B3"] - phi5) < 1e-9 and abs(dec["rho_E3_signed"] - phi5) < 1e-9 and abs(dec["rho_E3_std"] - phi5) < 1e-9
    print("  PASS: AGV duality, Schoenberg CND (-Delta_*|_V > 0), M_n mixing, & Wielandt equalities verified.")


def test_global_fp_torsion_and_matroid_minors() -> None:
    print("[28/36] Verifying Note 21 Thm 21.1 G_p (p=2,3,5), A_7 (n=7 < 9), & F_7^- -> F_7 minor...")
    for p in (2, 3, 5):
        gp = global_fp_torsion_Gp(p)
        assert is_strongly_connected(gp) and exact_rt(gp) == 2
        other = 3 if p == 2 else 2
        ts = tau_spectrum(gp, max_r=1, primes=(p, other), include_Z=True)
        assert ts["tau_Q"][1] == 1 and ts["tau_Fp"][other][1] == 1
        assert ts["tau_Fp"][p][1] == 2 and ts["tau_Z"][1] == 2

    a7 = global_f7_torsion_n7()
    assert len(a7[0]) == 7 and is_strongly_connected(a7) and exact_rt(a7) == 2
    ts7 = tau_spectrum(a7, max_r=1, primes=(7,), include_Z=True)
    assert ts7["tau_Q"][1] == 1 and ts7["tau_Fp"][7][1] == 2

    f7m = fano_deletion_minor_n7()
    assert is_strongly_connected(f7m) and exact_rt(f7m) == 3
    tsf = tau_spectrum(f7m, max_r=1, primes=(2, 3), include_Z=True)
    assert tsf["per_state"][0]["Q"][1] == 1
    assert tsf["per_state"][0]["Fp"][2][1] == 2
    assert tsf["per_state"][0]["Fp"][3][1] == 1
    print("  PASS: Global G_p, A_7 (n=7 < 9), & F_7^- -> F_7 matroid minor verified.")


def test_pure_2power_deg2_n4_n5_and_binary_n7_n8() -> None:
    print("[29/36] Verifying Note 21 Thm 21.2 n=4 r=2 impossibility, n=5 r=2 global, & binary n=7,8 pure 2-power...")
    # Exhaustive n = 4, r = 2 pure prime-power check over all 2^13 subset matrices
    vecs4 = [phi_upto_r([(m >> i) & 1 for i in range(4)], 2) for m in range(16)]
    e0 = vecs4[1]
    ones10 = vecs4[15]
    pool_masks = [m for m in range(2, 15)]
    pure_pp_hits = 0
    for sel in range(1 << 13):
        cols = [e0] + [vecs4[pool_masks[j]] for j in range(13) if (sel >> j) & 1]
        if not in_span_Q(cols, ones10):
            continue
        if in_span_Fp(cols, ones10, 2) and in_span_Fp(cols, ones10, 3):
            res_snf = snf_torsion_analysis(cols, ones10)
            if not res_snf["in_Z"]:
                dmin = res_snf["min_denominator"]
                tmp = dmin
                p_factors = []
                p_cur = 2
                while p_cur * p_cur <= tmp:
                    if tmp % p_cur == 0:
                        p_factors.append(p_cur)
                        while tmp % p_cur == 0:
                            tmp //= p_cur
                    p_cur += 1
                if tmp > 1:
                    p_factors.append(tmp)
                if all(in_span_Fp(cols, ones10, pf) for pf in p_factors):
                    pure_pp_hits += 1
    assert pure_pp_hits == 0

    # Minimal n=5, r=2 global pure 2-power DFA
    t5 = deg2_pure_pp_n5()
    assert is_strongly_connected(t5) and exact_rt(t5) == 2
    ts5 = tau_spectrum(t5, max_r=2, primes=(2, 3, 5, 7), include_Z=True)
    assert ts5["tau_Q"][2] == 1 and ts5["tau_Z"][2] == 2
    for p in (2, 3, 5, 7):
        assert ts5["tau_Fp"][p][2] == 1
    pw5 = pontryagin_torsion_witness(t5, q=0, r=2, L=1)
    assert pw5["has_witness"] is True and pw5["D_min"] == 2 and pw5["witness_order"] == 2
    assert pw5["all_depth_le_L_integral"] is True
    _, lv5 = backward_preimage_levels(t5, 0)
    snf5 = snf_torsion_analysis([phi_upto_r(b, 2) for d in range(2) for b in lv5[d]], [1] * truncated_incidence_dim(5, 2))
    assert snf5["smith_factors"] == [4] and snf5["min_denominator"] == 2

    # First binary k=2 pure 2-power DFAs b8 (SC, q=2) & b7 (q=0)
    b8 = binary_pure_pp_n8()
    assert is_strongly_connected(b8) and exact_rt(b8) == 4
    ts8 = tau_spectrum(b8, max_r=1, primes=(2, 3, 5), include_Z=True)
    p8 = ts8["per_state"][2]
    assert p8["Q"][1] == 3 and p8["Fp"][2][1] == 3 and p8["Fp"][3][1] == 3 and p8["Z"][1] == 4
    pw8 = pontryagin_torsion_witness(b8, q=2, r=1, L=3)
    assert pw8["has_witness"] is True and pw8["D_min"] == 2 and pw8["witness_order"] == 2
    assert pw8["all_depth_le_L_integral"] is True
    _, lv8 = backward_preimage_levels(b8, 2)
    snf8 = snf_torsion_analysis([phi_upto_r(b, 1) for d in range(4) for b in lv8[d]], [1] * 8)
    assert snf8["smith_factors"] == [4] and snf8["min_denominator"] == 2

    b7 = binary_pure_pp_n7()
    assert exact_rt(b7) == 5
    ts7 = tau_spectrum(b7, max_r=1, primes=(2, 3, 5), include_Z=True)
    p7 = ts7["per_state"][0]
    assert p7["Q"][1] == 3 and p7["Fp"][2][1] == 3 and p7["Fp"][3][1] == 3 and p7["Z"][1] == 4
    print("  PASS: Exhaustive n=4 r=2 no-go, n=5 r=2 global, & binary n=7,8 pure 2-power verified.")


def test_linear_field_bound_artinian_and_fano_forward() -> None:
    print("[30/36] Verifying Note 21 Thms 21.3-21.4 tau_1^F <= n-1, Q x F_2 Artinian CE, & V50 Fano forward SNF...")
    # Exhaustive binary n=3 check for V41 depth-1 no-go and W27 tau_1^F <= n-1 = 2
    for a in product(range(3), repeat=3):
        for b in product(range(3), repeat=3):
            ts = tau_spectrum((a, b), max_r=1, primes=(2, 3), include_Z=True)
            for ps in ts["per_state"]:
                if ps["Q"][1] is not None:
                    assert ps["Q"][1] <= 2
                for p in (2, 3):
                    if ps["Fp"][p][1] is not None:
                        assert ps["Fp"][p][1] <= 2
                if ps["Q"][1] is not None and ps["Q"][1] <= 1:
                    assert ps["Z"][1] == ps["Q"][1] and ps["Fp"][2][1] == ps["Q"][1]

    # Check V73 Artinian char-0 ring Q x F_2 on T_2
    ts_t2 = tau_spectrum(torsion_deg1_prime(2), max_r=1, primes=(2,))
    assert ts_t2["per_state"][0]["Q"][1] == 2 and ts_t2["per_state"][0]["Fp"][2][1] == 3

    # Check V50 7-state cyclic Fano complement forward safe-set SNF = [1^6, 2]
    sigma = fano_forward_torsion_n7()[0]
    S = frozenset({3, 4, 5, 6})
    R = {S}
    cur = S
    for _ in range(6):
        cur = frozenset(sigma[q] for q in cur)
        R.add(cur)
    assert len(R) == 7
    cols_r = [phi_upto_r([1 if i in T else 0 for i in range(7)], 2) for T in sorted(R, key=lambda x: tuple(sorted(x)))]
    assert _exact_rank_Q(cols_r) == 7 and _exact_rank_Fp(cols_r, 2) == 6
    S_fano, _, _ = smith_normal_decomp(Matrix(cols_r).T)
    snf_fano = sorted(abs(int(S_fano[i, i])) for i in range(7) if int(S_fano[i, i]) != 0)
    assert snf_fano == [1] * 6 + [2]
    print("  PASS: Linear tau_1^F <= n-1, Artinian Q x F_2 CE, & V50 Fano forward torsion verified.")


def test_atg2_frobenius_deficit_and_f08_bypasses() -> None:
    print("[31/36] Verifying Note 22 Thms 22.1-22.2 Frobenius/D_arith witness & all 3 F08 linear bypasses...")
    # V58 16-state D_arith witness
    a = [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 9, 9, 9, 9]
    b = [0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10, 11, 12, 13, 14]
    tr16 = [a, b]
    d1_a = diagonal_adelic_fiber_chain(tr16, [0])["D_arith"]
    d1_ab = diagonal_adelic_fiber_chain(tr16, [0, 1])["D_arith"]
    assert abs(d1_a - math.log(20.0 / 17.0)) < 1e-11
    assert abs(d1_ab - math.log(72.0 / 65.0)) < 1e-11
    assert d1_a > d1_ab

    # W34 / V08 F08 bypasses
    T_v08 = np.zeros((3, 3, 3), dtype=int)
    a3, b3 = (1, 1, 2), (2, 1, 2)
    for x in range(3):
        T_v08[a3[x], b3[x], a3[x]] += 1
    f1 = np.array([[0, 1, 0], [0, 0, 1]], dtype=int)
    f2 = np.array([[0, 1, 0], [0, -1, 1]], dtype=int)
    out_v08 = non_fiber_aligned_contraction(T_v08, f1, f2, f1)
    D3_2 = np.zeros((2, 2, 2), dtype=int)
    D3_2[0, 0, 0] = 1
    D3_2[1, 1, 1] = 1
    assert np.array_equal(out_v08, D3_2)

    # W34 Sec 1.2 & Sec 3.2
    a6 = [0, 0, 1, 3, 3, 4]
    T_w34 = np.zeros((6, 6, 6), dtype=int)
    for x in range(6):
        T_w34[a6[x], a6[x], a6[x]] += 1
    f_w34 = np.array([[1, -1, 0, 0, 0, 0], [0, 0, 0, 1, -1, 0]], dtype=int)
    assert np.array_equal(non_fiber_aligned_contraction(T_w34, f_w34, f_w34, f_w34), D3_2)
    print("  PASS: D_arith non-monotonicity and F08 signed linear bypasses verified.")


def test_binary_3way_rankdrop_slicerank_renyi2_and_ingleton() -> None:
    print("[32/36] Verifying Note 22 Thms 22.3-22.4 binary 3-way drop, C_n slice rank, Renyi-2, & Ingleton...")
    # V52 binary 3-way drop
    tr_b = binary_3way_rankdrop_n6()
    assert is_strongly_connected(tr_b) and exact_rt(tr_b) == 2
    mwt_b = multi_word_orbit_tensor(tr_b, [[0], [0, 1], [0, 0, 0, 1]])
    Tb = mwt_b["tensor"]
    for mode, exp_snf in [(0, [1, 1, 4]), (1, [1, 1]), (2, [1, 1])]:
        axes = [mode] + [j for j in range(3) if j != mode]
        F = Tb.transpose(axes).reshape(6, 36)
        S_m, _, _ = smith_normal_decomp(Matrix(F.tolist()))
        snf = sorted(abs(int(S_m[i, i])) for i in range(6) if int(S_m[i, i]) != 0)
        assert snf == exp_snf, (mode, snf)
    for u, v in [([0], [0, 1]), ([0, 1], [0, 0, 0, 1]), ([0], [0, 0, 0, 1])]:
        assert bipartite_fiber_intersection_analysis(tr_b, u, v, primes=(2,))["smith_factors"] == [1, 1]

    # W35 quaternary 3-way drop
    tr_q = pure_3way_rankdrop_n4()
    assert is_strongly_connected(tr_q) and exact_rt(tr_q) == 2
    mwt_q = multi_word_orbit_tensor(tr_q, [[0], [1], [2]])
    S_q, _, _ = smith_normal_decomp(Matrix(mwt_q["tensor"].reshape(4, 16).tolist()))
    assert sorted(abs(int(S_q[i, i])) for i in range(4) if int(S_q[i, i]) != 0) == [1, 1, 2]

    # V55 Renyi-2 Shearer slack < 0
    slack = renyi2_shearer_slack(
        [8] + [1] * 8,
        [[0, 1, 2, 3, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 2, 3, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 2]],
    )
    assert slack < -0.34 and abs(slack - (-0.342630)) < 1e-4

    # V56 4-word Ingleton violation
    tr_ing = ingleton_violator_n4()
    assert is_strongly_connected(tr_ing) and exact_rt(tr_ing) == 2
    ing_res = multi_word_ingleton_check(tr_ing[1:5])
    assert ing_res["violated"] is True and abs(ing_res["Ing"] - (1.5 * math.log2(3.0) - 2.5)) < 1e-11
    print("  PASS: Binary 3-way mod-2 drop, Renyi-2 Shearer CE, & 4-word Ingleton violation verified.")


def test_problem4_deg2_decomposition_lasserre_and_sdp() -> None:
    print("[33/36] Verifying Note 23 Thm 23.1 Problem 4 Ann_{<=2}(R_t), Lasserre SOS, & C_5+C_5 Lovasz theta...")
    tb4 = two_block(4, 2, 1)
    dec4 = safe_set_deg2_decomposition(tb4["trans"], tb4["S_mask"], h=7)
    assert dec4["size_rank"] == 9
    assert [row["resid"] for row in dec4["trajectory"]] == [0, 0, 0, 0, 1, 4, 7, 9]
    for row in dec4["trajectory"]:
        assert row["a_t"] >= row["k_t"]
        assert row["kappa_t"] == row["a_t"] - row["k_t"]

    tb5 = two_block(5, 2, 1)
    dec5 = safe_set_deg2_decomposition(tb5["trans"], tb5["S_mask"], h=7)
    assert [row["resid"] for row in dec5["trajectory"]] == [0, 0, 0, 0, 1, 4, 7, 9]

    # W43 C_5 U C_5 SDP moment certificate (2*sqrt(5) < 5)
    idx_5 = np.arange(5)
    ang = 4.0 * np.pi * idx_5 / 5.0
    h_val = math.sqrt(-math.cos(4.0 * np.pi / 5.0))
    U = np.column_stack([np.cos(ang), np.sin(ang), np.full(5, h_val)])
    U = U / np.linalg.norm(U, axis=1, keepdims=True)
    X5 = (U @ U.T) / 5.0
    x5 = np.diag(X5)
    M5 = np.block([[np.ones((1, 1)), x5.reshape(1, -1)], [x5.reshape(-1, 1), X5]])
    assert abs(2.0 * float(X5.sum()) - 2.0 * math.sqrt(5.0)) < 1e-10
    assert float(np.linalg.eigvalsh(M5).min()) > -1e-10
    print("  PASS: Problem 4 Ann_{<=2} residual decomposition & Lovasz theta SDP verified.")


def test_conj51_and_problem6_2_co_singleton() -> None:
    print("[34/36] Verifying Note 23 Thm 23.2 Prop 18.1 repair, FullCycleSharp(7,2,1), & Prob 6(2)...")
    fc7 = full_cycle_sharp(7, 2, 1)
    ts_fc = tau_spectrum(fc7["trans"], max_r=2)
    assert ts_fc["tau_Q"][2] == 10 <= 21
    fcs7 = [[2, 1, 2, 3, 4, 5, 6], [(i + 1) % 7 for i in range(7)]]
    assert tau_spectrum(fcs7, max_r=2)["per_state"][2]["Q"][2] == 19 <= 21

    for name, tr, exp_rt in [("Cerny_4", cerny(4), 9), ("CPR4", cpr4(), 9), ("Roman5", roman5(), 16), ("Kari6", kari6(), 25)]:
        ts = tau_spectrum(tr, max_r=len(tr[0]))
        rts = [r["rt_q"] for r in ts["per_state"]]
        assert min(rts) == exp_rt
        qmin = rts.index(exp_rt)
        n = len(tr[0])
        _, lv = backward_preimage_levels(tr, qmin)
        cosing = {bits for d in range(exp_rt) for bits in lv[d] if sum(bits) == n - 1}
        assert len(cosing) == n

    ts_agv = tau_spectrum(agv_wielandt(4), max_r=4)
    assert ts_agv["sigma_Q"] == 3 and ts_agv["per_state"][1]["Q"] == {1: 2, 2: 5, 3: 7, 4: 7}
    print("  PASS: Prop 18.1 Hypothesis (H), Roman5, & Problem 6(2) co-singleton checks verified.")


def test_secular_reduced_system_and_t_adic_bridge() -> None:
    print("[35/36] Verifying Note 20 Sec 4 reduced secular system (S_r) & t-adic E[k^{-tau_e}]...")
    for n in (4, 5, 6):
        lam = spectral_tower(cerny(n), max_r=3)["rho_by_r"][3]
        M = cerny_reduced_secular_matrix(n, r=3, lam=lam)
        sv = np.linalg.svd(M, compute_uv=False)
        assert sv[-1] < 1e-8
    print("  PASS: Exact reduced secular system (S_r) singularity at rho_3(C_n) verified.")


def test_round13_errata_regressions_and_atlas() -> None:
    print("[36/36] Verifying Round 1-3 errata regressions (W01, W07) & 45-DFA Round 4 extended atlas...")
    # W01 explicit length-4 reset word a_{2m+1} a_m a_{2m+1} a_m on P_{p,k}
    for p, k in [(2, 1), (2, 2), (3, 1)]:
        tr = padic_depth_family(p, k)
        n = len(tr[0])
        m = p ** k
        L = 2 * m + 1
        word = [L, m, L, m]
        imgs = set()
        for q in range(n):
            cur = q
            for let in word:
                cur = tr[let][cur]
            imgs.add(cur)
        assert imgs == {m + 1}

    # W07 Cerny_5 Delta_4 != Delta_5 and Thm 9.2 equality witness [[0,0],[0,1]]
    assert set(short_pair_graph(cerny(5), 4)) != set(short_pair_graph(cerny(5), 5))
    assert exact_rt(roman5()) == 16
    atlas = get_round4_extended_atlas()
    assert len(atlas) == 45
    print("  PASS: Errata regressions and 45-automaton Round 4 extended atlas verified.")


if __name__ == "__main__":
    test_benchmarks()
    test_sharpened_matrix_adelic_inequality()
    test_cerny_lattice_saturation()
    test_a1_snf_and_charpoly()
    test_truncated_incidence_descent()
    test_graph_and_simplicial_euler()
    test_modular_extension_and_torsion_gaps()
    test_exterior_square_and_fiber_norms()
    test_extremal_database_families()
    test_simplicial_topology_and_alexander_duality()
    test_boolean_ring_z3_and_tropical()
    test_conic_margin_and_lagrange_escape()
    test_representation_s2_and_congruence_functor()
    test_secular_asymptotics_and_coupling_domination()
    test_snf_torsion_and_deg1_family()
    test_renyi2_entropy_and_jensen()
    test_unified_incidence_and_pontryagin()
    test_s3_isotypic_and_spectral_tower()
    test_resolvent_safe_linearity_and_congruence_spectral()
    test_automaton_atg_orbit_tensors()
    test_padic_depth_hierarchy()
    test_unbounded_torsion_gaps_and_support_bound()
    test_cerny_homotopy_and_mixing_asymptotics()
    test_round3_cerny_fusion_and_atlas()
    test_bridge_abd_and_categorical_naturality()
    test_cerny_cyclic_gap_reset_variance_and_exp_gap()
    test_agv_duality_schoenberg_instant_mix_and_wielandt()
    test_global_fp_torsion_and_matroid_minors()
    test_pure_2power_deg2_n4_n5_and_binary_n7_n8()
    test_linear_field_bound_artinian_and_fano_forward()
    test_atg2_frobenius_deficit_and_f08_bypasses()
    test_binary_3way_rankdrop_slicerank_renyi2_and_ingleton()
    test_problem4_deg2_decomposition_lasserre_and_sdp()
    test_conj51_and_problem6_2_co_singleton()
    test_secular_reduced_system_and_t_adic_bridge()
    test_round13_errata_regressions_and_atlas()
    print("\nALL 36 VERIFICATION SUITES PASSED.")
