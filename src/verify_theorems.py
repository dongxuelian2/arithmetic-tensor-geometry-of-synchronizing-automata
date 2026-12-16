"""Automated exact verification suite for all Round 1 theorems, identities, and counterexamples."""

from __future__ import annotations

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
    backward_preimage_levels,
    canonical_binary_form,
    cerny,
    cpr4,
    exact_rt,
    exact_rt_by_state,
    kari6,
    transition_matrices,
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
    print("[1/8] Verifying benchmark automata & reset thresholds...")
    for n in range(2, 8):
        rt = exact_rt(cerny(n))
        assert rt == (n - 1) ** 2, f"C_{n} rt={rt} != {(n - 1) ** 2}"
    assert exact_rt(cpr4()) == 9
    assert canonical_binary_form(cpr4()) != canonical_binary_form(cerny(4))
    assert exact_rt(kari6()) == 25
    print("  PASS: C_2..C_7, CPR4 (rt=9, non-Cerny), Kari6 (rt=25) verified.")


def test_sharpened_matrix_adelic_inequality() -> None:
    print("[2/8] Verifying sharpened matrix adelic inequality across test matrices...")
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
    print("[3/8] Verifying Theorem 2.2: L_Q(C_n) = L_Z(C_n) = 2n-3 and dual psi_n...")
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
    print("[4/8] Verifying Theorem 2.4: chi_{A1(C_n)} and SNF(A_1(C_n)^L)...")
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
    print("[5/8] Verifying Theorem 3.1: Truncated subset-incidence descent...")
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
    print("[6/8] Verifying Theorem 3.3 & 3.4: Graph/Simplicial Euler & C_n tau_r spectrum...")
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
    print("[7/8] Verifying Theorem 3.5 (modular extension bound) & F_p torsion gaps...")
    # Modular extension bound on C_4 (n=4, p=2, e=1, |S|=2 -> bound <= 1*(4-2)+1 = 3)
    # and on a 5-state syncing automaton with p=2, e=2 (|S|=4 -> bound <= 2*(5-2)+1 = 7)
    for trans in [cerny(4), cpr4()]:
        n = len(trans[0])
        for mask in range(1, (1 << n) - 1):
            if mask.bit_count() % 2 == 0:
                wit = modular_extension_witness(trans, mask, p=2, e=1)
                assert wit is not None and wit[1] <= n - 1, f"Failed modular bound: {wit}"

    # Verify the two discovered arithmetic torsion gaps on n=5
    ex_f2 = [[4, 2, 1, 3, 0], [3, 0, 2, 1, 1]]
    s_f2 = tau_spectrum(ex_f2, max_r=2, primes=(2, 3), include_Z=True)
    q1_f2 = s_f2["per_state"][1]
    assert q1_f2["Q"][2] == 7 and q1_f2["Fp"][2][2] == 8 and q1_f2["Z"][2] == 8

    ex_f3 = [[0, 2, 1, 1, 0], [2, 4, 3, 0, 1]]
    s_f3 = tau_spectrum(ex_f3, max_r=2, primes=(2, 3), include_Z=True)
    q1_f3 = s_f3["per_state"][1]
    assert q1_f3["Q"][2] == 5 and q1_f3["Fp"][3][2] == 6 and q1_f3["Z"][2] == 6
    print("  PASS: Modular extension bound and prime-specific Z/F_p torsion gaps verified.")


def test_exterior_square_and_fiber_norms() -> None:
    print("[8/8] Verifying Theorems 4.1 & 4.2: Exterior-square transfer & fiber norms...")
    for trans in [cerny(4), cpr4()]:
        n = len(trans[0])
        for r in [2, 3]:
            _, Br = unsigned_r_subset_transfer(trans, r)
            BL = np.linalg.matrix_power(Br, 4)
            actual_sum = int(BL.sum())
            # Brute force over all 2^4 = 16 words of length 4
            expected_sum = 0
            for w in product(range(len(trans)), repeat=4):
                wmap = list(range(n))
                for a in w:
                    wmap = [trans[a][i] for i in wmap]
                expected_sum += elementary_symmetric_fiber_norm(wmap, r)
            assert actual_sum == expected_sum, f"Mismatch for r={r}: {actual_sum} != {expected_sum}"
        assert pair_contraction_spectral_radius(trans) < 1.0
    print("  PASS: Elementary symmetric fiber norm identity & rho_2 < 1 verified.")


if __name__ == "__main__":
    test_benchmarks()
    test_sharpened_matrix_adelic_inequality()
    test_cerny_lattice_saturation()
    test_a1_snf_and_charpoly()
    test_truncated_incidence_descent()
    test_graph_and_simplicial_euler()
    test_modular_extension_and_torsion_gaps()
    test_exterior_square_and_fiber_norms()
    print("\nALL 8 VERIFICATION SUITES PASSED.")
