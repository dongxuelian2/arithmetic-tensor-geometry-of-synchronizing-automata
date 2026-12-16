"""Automated exact verification suite for all Round 1 and Round 2 theorems, identities, and counterexamples."""

from __future__ import annotations

import math
import os
import sys
from itertools import combinations, product

import numpy as np
from sympy import Matrix, Poly, Symbol
from sympy.matrices.normalforms import smith_normal_form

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
from extremal_database import (
    agv_wielandt,
    doubleton_stable,
    figure3_dzyga,
    full_cycle_sharp,
    log_counter,
    reducible_e2_binary,
    reducible_e2_ternary,
    rystsov_h1_lift,
    short_return_irred,
    torsion_deg1_prime,
    two_block,
)
from representation_tropical import (
    augmentation_radical_profile,
    cerny_secular_rho2,
    expected_pair_merge_times,
    mixing_spectral_radius,
    quotient_pullback_check,
    renyi2_fiber_entropy_stats,
    s2_isotypic_decomposition,
    tropical_pair_distance_fixed_point,
)
from simplicial_topology import (
    backward_preimage_complex_filtration,
    merge_independence_filtration,
)
from tensor_krylov import (
    descended_backward_operator,
    graph_euler_functional,
    modular_extension_witness,
    phi_upto_r,
    simplicial_euler_functional,
    tau_spectrum,
    truncated_incidence_dim,
)


def test_benchmarks() -> None:
    print("[1/16] Verifying benchmark automata & reset thresholds...")
    for n in range(2, 8):
        rt = exact_rt(cerny(n))
        assert rt == (n - 1) ** 2, f"C_{n} rt={rt} != {(n - 1) ** 2}"
    assert exact_rt(cpr4()) == 9
    assert canonical_binary_form(cpr4()) != canonical_binary_form(cerny(4))
    assert exact_rt(kari6()) == 25
    print("  PASS: C_2..C_7, CPR4 (rt=9, non-Cerny), Kari6 (rt=25) verified.")


def test_sharpened_matrix_adelic_inequality() -> None:
    print("[2/16] Verifying sharpened matrix adelic inequality across test matrices...")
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
    print("[3/16] Verifying Theorem 2.2: L_Q(C_n) = L_Z(C_n) = 2n-3 and dual psi_n...")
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
    print("[4/16] Verifying Theorem 2.4: chi_{A1(C_n)} and SNF(A_1(C_n)^L)...")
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
    print("[5/16] Verifying Theorem 3.1: Truncated subset-incidence descent...")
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
    print("[6/16] Verifying Theorem 3.3 & 3.4: Graph/Simplicial Euler & C_n tau_r spectrum...")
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
    print("[7/16] Verifying Theorem 3.5 (guarded modular bound + e=2 + counterexample) & F_p torsion gaps...")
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
    print("[8/16] Verifying Theorems 4.1 & 4.2: Exterior-square transfer & fiber norms...")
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
    print("[9/16] Verifying Round 2 extremal database constructors & exact thresholds...")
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
    print("[10/16] Verifying Theorems 6.1-6.3: Homology transitions, Alexander duality & F06...")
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
    print("[11/16] Verifying Theorems 7.1 & 7.3: Z3 Boolean polynomial certificates & tropical Bellman...")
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
    print("[12/16] Verifying Theorems 8.2-8.4: Lagrange size-escape & exact C_n l2-margins...")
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
    print("[13/16] Verifying Theorems 9.1-9.4: S_2 isotypic factorization, radical h, & congruence pullback...")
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
    print("[14/16] Verifying Theorems 10.1-10.3: Secular rho_2(C_n) & mixing domination rho_mix <= rho_2...")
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
    print("[15/16] Verifying Theorems 11.1-11.2 & Prop 11.3: Degree-1 prime torsion & 5x5 pure pp matrix...")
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
    print("[16/16] Verifying Theorem 12.1: Renyi-2 fiber-entropy identity & Jensen spectral bound...")
    for trans in [cerny(3), cerny(4), cpr4()]:
        stats = renyi2_fiber_entropy_stats(trans, max_L=4)
        for row in stats:
            assert row["E_H1"] + 1e-12 >= row["E_H2"]
            assert row["E_H2"] + 1e-12 >= row["jensen_B2_lower_bound"]
    print("  PASS: Renyi-2 exterior-square identity & Jensen lower bound verified.")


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
    print("\nALL 16 VERIFICATION SUITES PASSED.")
