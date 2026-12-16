"""Unified Filtered Incidence-Transfer System, S_r-isotypic decompositions,
Pontryagin torsion witnesses, t-adic resolvent invariants, and safe-set Krylov modules.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import combinations, permutations
from math import comb
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from sympy import Matrix, Poly, Symbol, kronecker_product
from sympy.matrices.normalforms import smith_normal_decomp

from arithmetic_invariants import transfer_operator_A1, unsigned_pair_transfer
from automata import (
    backward_preimage_levels,
    exact_rt,
    pair_distances,
    quotient_automaton,
    short_pair_graph,
    transition_matrices,
    validate_automaton,
)
from conic_and_torsion import snf_torsion_analysis
from tensor_krylov import (
    descended_backward_operator,
    phi_upto_r,
    subset_indices_upto_r,
    truncated_incidence_dim,
)


def forward_subset_operator(
    trans: Sequence[Sequence[int]], max_r: int
) -> Tuple[List[np.ndarray], np.ndarray]:
    """Build exact D_r(n) x D_r(n) forward incidence-transfer operators F_{a,<=r} and F_{Sigma,<=r}.

    On the canonical subset basis {e_T : 1 <= |T| <= r} of V_{<=r}(Q), F_{a,<=r} maps e_T |-> e_{Ta}.
    """
    n = validate_automaton(trans)
    r = min(max_r, n)
    basis = subset_indices_upto_r(n, r)
    pos = {t: idx for idx, t in enumerate(basis)}
    dim = len(basis)
    per_letter: List[np.ndarray] = []
    total = np.zeros((dim, dim), dtype=int)
    for row in trans:
        op = np.zeros((dim, dim), dtype=int)
        for col_idx, t_set in enumerate(basis):
            img = tuple(sorted({row[i] for i in t_set}))
            op[pos[img], col_idx] = 1
        per_letter.append(op)
        total += op
    return per_letter, total


def verify_incidence_adjunction(trans: Sequence[Sequence[int]], max_r: int) -> Dict[str, object]:
    """Verify F_{a,<=r}^T == M_{a,<=r}^* and augmentation conservation 1^T F_{a,<=r} == 1^T."""
    n = validate_automaton(trans)
    r = min(max_r, n)
    fwd_ops, fwd_sum = forward_subset_operator(trans, r)
    dim = truncated_incidence_dim(n, r)
    ones = np.ones(dim, dtype=int)
    adjunction_ok = True
    conservation_ok = True
    for row, F_a in zip(trans, fwd_ops):
        M_star = descended_backward_operator(row, r)
        if not np.array_equal(F_a.T, M_star):
            adjunction_ok = False
        if not np.array_equal(ones @ F_a, ones):
            conservation_ok = False
    return {
        "n": n,
        "r": r,
        "dim": dim,
        "adjunction_exact": adjunction_ok,
        "augmentation_conserved": conservation_ok,
        "F_sigma_shape": list(fwd_sum.shape),
    }


def graded_transfer_matrix(trans: Sequence[Sequence[int]], r: int) -> np.ndarray:
    """Build the C(n, r) x C(n, r) associated-graded matrix B_r = gr_r(F_Sigma).

    Entry (T, S) counts letters mapping r-subset S injectively onto r-subset T.
    """
    n = validate_automaton(trans)
    if r < 1 or r > n:
        raise ValueError("Require 1 <= r <= n.")
    r_sets = list(combinations(range(n), r))
    pos = {s: idx for idx, s in enumerate(r_sets)}
    m = len(r_sets)
    B_r = np.zeros((m, m), dtype=int)
    for row in trans:
        for col_idx, s_set in enumerate(r_sets):
            img = tuple(sorted({row[i] for i in s_set}))
            if len(img) == r:
                B_r[pos[img], col_idx] += 1
    return B_r


def spectral_tower(trans: Sequence[Sequence[int]], max_r: Optional[int] = None) -> Dict[str, object]:
    """Compute (rho_mix, rho_2, rho_3, ..., rho_{max_r}) and check tower monotonicity."""
    n = validate_automaton(trans)
    k = len(trans)
    rmax = n if max_r is None else min(max_r, n)
    A1 = transfer_operator_A1(trans).astype(float) / k
    eigs_A1 = sorted((abs(z) for z in np.linalg.eigvals(A1)), reverse=True)
    rho_mix = float(eigs_A1[1]) if len(eigs_A1) > 1 else 0.0

    rhos: Dict[int, float] = {}
    for r in range(1, rmax + 1):
        B_r = graded_transfer_matrix(trans, r).astype(float) / k
        rhos[r] = float(max(abs(np.linalg.eigvals(B_r)))) if B_r.size else 0.0

    perm_count = sum(1 for row in trans if len(set(row)) == n)
    monotone = all(rhos[r] >= rhos[r + 1] - 1e-11 for r in range(2, rmax))
    return {
        "n": n,
        "k": k,
        "rho_mix": rho_mix,
        "rho_by_r": rhos,
        "perm_fraction": perm_count / k,
        "rho_mix_le_rho_2": (rho_mix <= rhos[2] + 1e-11) if 2 in rhos else True,
        "tower_monotone_from_2": monotone,
        "rho_n_equals_perm_fraction": abs(rhos[n] - perm_count / k) < 1e-11 if n in rhos else None,
    }


def s3_isotypic_decomposition(trans: Sequence[Sequence[int]], exact_poly: bool = True) -> Dict[str, object]:
    """Compute the exact S_3-isotypic decomposition of A_3 = sum_a M_a^{otimes 3}."""
    n = validate_automaton(trans)
    k = len(trans)
    mats = [Matrix(M.tolist()) for M in transition_matrices(trans)]
    A1 = sum(mats, Matrix.zeros(n, n))

    def kron3(M: Matrix) -> Matrix:
        return kronecker_product(kronecker_product(M, M), M)

    A3 = sum((kron3(M) for M in mats), Matrix.zeros(n ** 3, n ** 3))

    pairs = list(combinations(range(n), 2))
    p2i = {p: idx for idx, p in enumerate(pairs)}
    B2 = Matrix.zeros(len(pairs), len(pairs))
    E2_sgn = Matrix.zeros(len(pairs), len(pairs))
    for row in trans:
        for i, (u, v) in enumerate(pairs):
            nu, nv = row[u], row[v]
            if nu != nv:
                if nu < nv:
                    B2[p2i[(nu, nv)], i] += 1
                    E2_sgn[p2i[(nu, nv)], i] += 1
                else:
                    B2[p2i[(nv, nu)], i] += 1
                    E2_sgn[p2i[(nv, nu)], i] -= 1

    triples = list(combinations(range(n), 3))
    t2i = {t: idx for idx, t in enumerate(triples)}
    B3 = Matrix.zeros(len(triples), len(triples))
    E3_sgn = Matrix.zeros(len(triples), len(triples))
    E3_std = Matrix.zeros(2 * len(triples), 2 * len(triples))

    def std_rep_2d(perm: Sequence[int]) -> Matrix:
        coords = {0: (1, 0), 1: (0, 1), 2: (0, 0)}
        c0 = (coords[perm[0]][0] - coords[perm[2]][0], coords[perm[0]][1] - coords[perm[2]][1])
        c1 = (coords[perm[1]][0] - coords[perm[2]][0], coords[perm[1]][1] - coords[perm[2]][1])
        return Matrix([[c0[0], c1[0]], [c0[1], c1[1]]])

    def sgn(perm: Sequence[int]) -> int:
        inv = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
        return -1 if (inv % 2) else 1

    for row in trans:
        for i, t in enumerate(triples):
            imgs = [row[x] for x in t]
            if len(set(imgs)) == 3:
                s_imgs = tuple(sorted(imgs))
                j = t2i[s_imgs]
                perm = [s_imgs.index(imgs[m]) for m in range(3)]
                B3[j, i] += 1
                E3_sgn[j, i] += sgn(perm)
                R = std_rep_2d(perm)
                for r0 in range(2):
                    for c0 in range(2):
                        E3_std[2 * j + r0, 2 * i + c0] += R[r0, c0]

    def spec_rad(M: Matrix) -> float:
        if M.rows == 0:
            return 0.0
        arr = np.array(M.tolist(), dtype=float)
        return float(max(abs(np.linalg.eigvals(arr))) / k)

    rho_B3 = spec_rad(B3)
    rho_E3_sgn = spec_rad(E3_sgn)
    rho_E3_std = spec_rad(E3_std)

    poly_match: Optional[bool] = None
    if exact_poly:
        lam = Symbol("lam")
        def cp(M: Matrix) -> Poly:
            return Poly(M.charpoly(lam).as_expr(), lam) if M.rows > 0 else Poly(1, lam)

        lhs = cp(A3)
        rhs = (
            cp(A1)
            * (cp(B2) ** 3)
            * (cp(E2_sgn) ** 3)
            * cp(B3)
            * cp(E3_sgn)
            * (cp(E3_std) ** 2)
        )
        poly_match = lhs == rhs

    return {
        "n": n,
        "k": k,
        "charpoly_factorization_exact": poly_match,
        "rho_B3": rho_B3,
        "rho_E3_signed": rho_E3_sgn,
        "rho_E3_std": rho_E3_std,
        "wielandt_sgn_ok": rho_E3_sgn <= rho_B3 + 1e-11,
        "wielandt_std_ok": rho_E3_std <= rho_B3 + 1e-11,
    }


def pontryagin_torsion_witness(
    trans: Sequence[Sequence[int]], q: int, r: int, L: int
) -> Dict[str, object]:
    """Construct an explicit forward Q/Z-chain witness omega whenever 1_{<=r} in K_L(Q) \\ K_L(Z).

    Using the Smith Normal Form U A V = S of the depth-<=L incidence matrix A, any coordinate i
    where s_i does not divide (U 1)_i yields the rational forward vector omega = ((U[i, :]/s_i)^T)
    such that <omega, phi_{<=r}(chi_{w^{-1}(q)})> in Z for all |w| <= L while eps(omega) = (U 1)_i / s_i not in Z.
    """
    n = validate_automaton(trans)
    _, levels = backward_preimage_levels(trans, q)
    vecs: List[List[int]] = []
    for depth in range(min(L + 1, len(levels))):
        for bits in levels[depth]:
            vecs.append(phi_upto_r(bits, r))
    dim = truncated_incidence_dim(n, r)
    ones = [1] * dim
    snf = snf_torsion_analysis(vecs, ones)
    if not snf["in_Q"] or snf["in_Z"]:
        return {"has_witness": False, "snf": snf}

    A = Matrix([[int(x) for x in row] for row in vecs]).T
    S, U, _ = smith_normal_decomp(A)
    y = U * Matrix(ones)
    k = min(S.rows, S.cols)
    best_order = 1
    best_vec: Optional[List[Fraction]] = None
    best_eps = Fraction(0)
    for i in range(k):
        s_ii = int(S[i, i])
        if s_ii > 1 and int(y[i, 0]) % s_ii != 0:
            order = s_ii // int(np.gcd(s_ii, abs(int(y[i, 0]))))
            if order > best_order:
                best_order = order
                best_vec = [Fraction(int(U[i, j]), s_ii) for j in range(dim)]
                best_eps = Fraction(int(y[i, 0]), s_ii)
    assert best_vec is not None

    # Verify (F_w omega)_{{q}} in Z for all |w| <= L via dual pairing <omega, phi(w^{-1}(q))> in Z
    all_integral_on_preimages = all(
        sum(best_vec[j] * col[j] for j in range(dim)).denominator == 1 for col in vecs
    )
    return {
        "has_witness": True,
        "D_min": snf["min_denominator"],
        "witness_order": best_order,
        "epsilon_mod_Z": str(best_eps - int(best_eps // 1)),
        "all_depth_le_L_integral": all_integral_on_preimages,
        "witness_vector_str": [str(x) for x in best_vec],
    }


def t_adic_resolvent_invariants(
    trans: Sequence[Sequence[int]], compute_expected_rt: bool = True
) -> Dict[str, object]:
    """Compute t-adic valuations (d_pair, rt) and Archimedean resolvent bounds (E[T_reset], 1^T N_2 1)."""
    n = validate_automaton(trans)
    k = len(trans)
    pd = pair_distances(trans)
    is_sync = all(v is not None for v in pd.values())
    pair_diam = max(pd.values()) if is_sync and pd else 0
    rt = exact_rt(trans) if (is_sync and n <= 9) else None

    _, B2 = unsigned_pair_transfer(trans)
    m = B2.shape[0]
    rho_2 = float(max(abs(np.linalg.eigvals(B2.astype(float)))) / k) if m > 0 else 0.0
    max_pair_exp = None
    sum_pair_exp = None
    if is_sync and m > 0:
        P2 = B2.astype(float).T / k
        N2_1 = np.linalg.solve(np.eye(m) - P2, np.ones(m))
        max_pair_exp = float(np.max(N2_1))
        sum_pair_exp = float(np.sum(N2_1))

    exp_reset: Optional[float] = None
    if compute_expected_rt and is_sync and n <= 8:
        full_mask = (1 << n) - 1
        seen = {full_mask: 0}
        queue = deque([full_mask])
        non_singleton_masks: List[int] = []
        transitions: Dict[int, List[int]] = {}
        while queue:
            mask = queue.popleft()
            if mask.bit_count() > 1:
                non_singleton_masks.append(mask)
                imgs = []
                for row in trans:
                    nm = 0
                    tmp = mask
                    while tmp:
                        lsb = tmp & -tmp
                        st = lsb.bit_length() - 1
                        nm |= 1 << row[st]
                        tmp ^= lsb
                    imgs.append(nm)
                    if nm not in seen:
                        seen[nm] = len(seen)
                        queue.append(nm)
                transitions[mask] = imgs
        idx_map = {mask: idx for idx, mask in enumerate(non_singleton_masks)}
        num_ns = len(non_singleton_masks)
        if num_ns > 0:
            Q_mat = np.zeros((num_ns, num_ns), dtype=float)
            for r_idx, mask in enumerate(non_singleton_masks):
                for nxt in transitions[mask]:
                    if nxt in idx_map:
                        Q_mat[r_idx, idx_map[nxt]] += 1.0 / k
            sol = np.linalg.solve(np.eye(num_ns) - Q_mat, np.ones(num_ns))
            exp_reset = float(sol[idx_map[full_mask]])
        else:
            exp_reset = 0.0

    sandwich_ok = None
    if exp_reset is not None and max_pair_exp is not None and sum_pair_exp is not None and rt is not None:
        lower = 1.0 / (1.0 - rho_2) if rho_2 < 1.0 else 0.0
        sandwich_ok = (
            rt <= exp_reset + 1e-9
            and lower <= max_pair_exp + 1e-9
            and max_pair_exp <= exp_reset + 1e-9
            and exp_reset <= sum_pair_exp + 1e-9
        )

    return {
        "n": n,
        "k": k,
        "is_synchronizing": is_sync,
        "pair_diam": pair_diam,
        "rt": rt,
        "rho_2": rho_2,
        "inv_gap_rho2": (1.0 / (1.0 - rho_2)) if (is_sync and rho_2 < 1.0) else None,
        "max_expected_pair_merge": max_pair_exp,
        "expected_reset_time": exp_reset,
        "sum_expected_pair_merge": sum_pair_exp,
        "sandwich_ok": sandwich_ok,
    }


def safe_set_forward_krylov(
    trans: Sequence[Sequence[int]], S_mask: int, h: int, max_r: int = 2
) -> Dict[str, object]:
    """Verify forward linearity M_w^{otimes r} chi_S^{otimes r} = chi_{Sw}^{otimes r} on an h-safe set S,
    and compute forward trajectory ranks in degree 1 (Aug) and degree 2 (Stanley-Reisner L_t).
    """
    n = validate_automaton(trans)
    s_size = S_mask.bit_count()
    # Collect actual images R_t = {Sw : |w| <= t} for t = 0..h
    levels: List[List[int]] = [[S_mask]]
    seen = {S_mask}
    intertwining_ok = True
    fwd_ops, _ = forward_subset_operator(trans, max_r)
    for t in range(h):
        nxt: List[int] = []
        for mask in levels[-1]:
            chi_m = [(mask >> i) & 1 for i in range(n)]
            phi_m = np.array(phi_upto_r(chi_m, max_r), dtype=int)
            for a, row in enumerate(trans):
                nm = 0
                tmp = mask
                while tmp:
                    lsb = tmp & -tmp
                    st = lsb.bit_length() - 1
                    nm |= 1 << row[st]
                    tmp ^= lsb
                if nm.bit_count() != s_size:
                    raise ValueError(f"Set S is not {h}-safe: compressed at depth {t + 1}.")
                chi_nm = [(nm >> i) & 1 for i in range(n)]
                phi_nm = np.array(phi_upto_r(chi_nm, max_r), dtype=int)
                if not np.array_equal(fwd_ops[a] @ phi_m, phi_nm):
                    intertwining_ok = False
                if nm not in seen:
                    seen.add(nm)
                    nxt.append(nm)
        levels.append(nxt)

    # Compare degree-1 vs degree-2 forward trajectory ranks at each prefix depth t <= h
    deg1_vecs: List[List[int]] = []
    deg2_vecs: List[List[int]] = []
    ranks_by_depth: List[Dict[str, int]] = []
    for t in range(h + 1):
        for mask in levels[t]:
            chi = [(mask >> i) & 1 for i in range(n)]
            deg1_vecs.append(chi)
            deg2_vecs.append(phi_upto_r(chi, 2))
        rk1 = int(Matrix(deg1_vecs).rank())
        rk2 = int(Matrix(deg2_vecs).rank())
        # Ambient dimension of Stanley-Reisner subspace L_{h-t} = {v in I_{<=2} : v_e = 0 on E(P_{h-t})}
        edges_rem = short_pair_graph(trans, h - t)
        sr_dim = n + comb(n, 2) - len(edges_rem)
        ranks_by_depth.append({
            "t": t,
            "num_images": sum(len(levels[j]) for j in range(t + 1)),
            "rank_deg1": rk1,
            "rank_deg2": rk2,
            "stanley_reisner_dim": sr_dim,
        })

    return {
        "n": n,
        "s": s_size,
        "h": h,
        "forward_intertwining_exact": intertwining_ok,
        "ranks_by_depth": ranks_by_depth,
    }
