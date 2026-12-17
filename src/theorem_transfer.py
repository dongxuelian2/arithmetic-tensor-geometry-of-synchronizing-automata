"""Round 4 Unified Theorem-Transfer computations: cyclic-gap reset, Schoenberg CND,
secular systems, Hochster Betti transfer, augmented torsion checks, Ingleton/Renyi-2
entropic witnesses, and Problem 4 degree-2 safe-set decompositions.
"""

from __future__ import annotations

import math
from collections import Counter
from fractions import Fraction
from itertools import combinations
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
from sympy import Matrix, Poly, Rational, Symbol, factorial
from sympy.matrices.normalforms import smith_normal_decomp

from arithmetic_invariants import unsigned_pair_transfer
from automata import cerny, short_pair_graph, validate_automaton
from simplicial_topology import SimplicialComplex, _exact_rank_Fp, _exact_rank_Q
from tensor_krylov import phi_upto_r, subset_indices_upto_r


def _E_cerny(n: int) -> int:
    """Exact expected reset time formula E(n) = (2/3)(n-1)(n+1)(2n-3) for n >= 1."""
    if n < 1:
        raise ValueError("n >= 1 required.")
    return (2 * (n - 1) * (n + 1) * (2 * n - 3)) // 3


def cerny_gap_deficit_expected_reset(n: int, mask: int) -> int:
    """Exact expected reset time on Cerny_n from any nonempty subset bitmask (Theorem 20.1)."""
    if n < 2:
        raise ValueError("n >= 2 required.")
    sz = mask.bit_count()
    if sz <= 1:
        return 0
    if sz == n:
        return _E_cerny(n)

    # Identify maximal cyclic zero-runs (gaps) in Z/nZ
    gaps: List[List[int]] = []
    visited = 0
    for start in range(n):
        if ((mask >> start) & 1) == 0 and ((visited >> start) & 1) == 0:
            # Move backwards to the start of the cyclic zero-run
            cur = start
            while ((mask >> ((cur - 1) % n)) & 1) == 0:
                cur = (cur - 1) % n
            run: List[int] = []
            while ((mask >> cur) & 1) == 0:
                run.append(cur)
                visited |= 1 << cur
                cur = (cur + 1) % n
            gaps.append(run)

    total = _E_cerny(n)
    for run in gaps:
        L = len(run)
        run_set = set(run)
        if 0 not in run_set and (n - 1) not in run_set:
            deficit = (4 * L * (L + 1) * (L + 2)) // 3
        else:
            # B_{L, r} = {(n - L + r + j) mod n : 0 <= j < L}; r = (run[0] - (n - L)) mod n
            # Wait: find offset where 0 wraps into prefix of length r and suffix at n-1 has length L-r
            r = 0
            while r < L and run[L - 1 - r] != n - 1:
                r += 1
            if r == L:
                # run contains 0 but not n - 1? Impossible for boundary gap unless n-1 in S!
                # Wait: if n-1 in S and 0 not in S, run starts at 0 and has r = L!
                r = L
            else:
                # run contains n - 1; elements after n - 1 in cyclic order are 0..r-1
                # Since `cur` stopped when (cur - 1) % n was in S, run[0] == n - L + r
                r = (run[0] - (n - L)) % n
            deficit = _E_cerny(L + 1) + 2 * r
        total -= deficit
    return total


def agv_wielandt_expected_reset_from_cerny(n: int, mask: int) -> int:
    """Exact expected reset time on AGV_W_n via duality E_AGV(S) = E_Cerny(S)/2 + 1 (Theorem 20.2)."""
    if n < 3:
        raise ValueError("AGV_W_n requires n >= 3.")
    if mask.bit_count() <= 1:
        return 0
    return cerny_gap_deficit_expected_reset(n, mask) // 2 + 1


def cerny_pair_expected_hitting_exact(n: int, i: int, j: int) -> int:
    """Exact expected pair-merging time on Cerny_n for pair {i, j} (0 <= i < j < n, W10)."""
    d = (j - i) % n
    A_d = 4 * n * (n - 1) * d - (4 * n - 2) * d * d
    G_d = (4 * n - 2) * d - 2 * n * (n - 1)
    return A_d - 2 * i + (G_d if i >= n - d else 0)


def cerny_pair_sum_exact(n: int) -> int:
    """Exact fundamental pair-hitting sum 1^T N_2(C_n) 1 (W10, Theorem 20.1)."""
    return (n * ((n - 1) ** 2) * (2 * n * n + n - 4)) // 6


def agv_pair_sum_exact(n: int) -> int:
    """Exact fundamental pair-hitting sum 1^T N_2(AGV_W_n) 1 (Theorem 20.2)."""
    return (n * (n - 1) * (n + 2) * (2 * n * n - 5 * n + 5)) // 12


def cerny_exact_variance_poly(n: int) -> Fraction:
    """Degree-6 polynomial matching exact Var(T_reset(C_n)) for n = 2..9 (Theorem 20.1)."""
    num = 2 * (n - 1) * (n + 1) * (16 * (n ** 4) - 48 * (n ** 3) + 56 * (n ** 2) - 18 * n - 45)
    return Fraction(num, 45)


def exact_subset_reset_moments(trans: Sequence[Sequence[int]]) -> Dict[str, Any]:
    """Solve (I - P_subset) T_1 = 1 and (I - P_subset) T_2 = 2 T_1 - 1 exactly over Q."""
    n = validate_automaton(trans)
    k = len(trans)
    masks = [m for m in range(1, 1 << n) if m.bit_count() >= 2]
    idx = {m: i for i, m in enumerate(masks)}
    N = len(masks)
    A = Matrix.zeros(N, N)
    for row_i, m in enumerate(masks):
        A[row_i, row_i] = k
        for tr_row in trans:
            img = 0
            for q in range(n):
                if (m >> q) & 1:
                    img |= 1 << tr_row[q]
            if img.bit_count() >= 2:
                A[row_i, idx[img]] -= 1
    rhs1 = Matrix([k] * N)
    T1 = A.LUsolve(rhs1)
    rhs2 = Matrix([2 * k * T1[i, 0] - k for i in range(N)])
    T2 = A.LUsolve(rhs2)
    q_idx = idx[(1 << n) - 1]
    e_t = Fraction(int(T1[q_idx, 0].p), int(T1[q_idx, 0].q))
    e_t2 = Fraction(int(T2[q_idx, 0].p), int(T2[q_idx, 0].q))
    var_t = e_t2 - e_t * e_t
    by_mask = {m: Fraction(int(T1[i, 0].p), int(T1[i, 0].q)) for i, m in enumerate(masks)}
    return {
        "E_T": e_t,
        "E_T2": e_t2,
        "Var_T": var_t,
        "by_mask": by_mask,
    }


def cerny_delta_star_min_eig_V(n: int) -> Dict[str, Any]:
    """Compute exact (-S)^{-1}, w^T(-S)^{-1}w, and min_eig(-Delta_*|_V) on C_n (Theorem 20.3)."""
    if n < 3:
        raise ValueError("n >= 3 required.")
    tr = cerny(n)
    pairs, B2 = unsigned_pair_transfer(tr)
    vals, vecs = np.linalg.eig(B2.astype(float).T / 2.0)
    idx = int(np.argmax(np.real(vals)))
    rho2 = float(np.real(vals[idx]))
    v = np.abs(np.real(vecs[:, idx]))
    v /= np.max(v)
    delta_star = np.zeros((n, n), dtype=float)
    for p_idx, (i, j) in enumerate(pairs):
        delta_star[i, j] = v[p_idx]
        delta_star[j, i] = v[p_idx]

    # Basis for V = 1^perp
    basis = []
    for i in range(n - 1):
        u = np.zeros(n)
        u[i] = 1.0
        u[i + 1] = -1.0
        basis.append(u)
    Q_aug, _ = np.linalg.qr(np.column_stack(basis))
    eigs_V = np.linalg.eigvalsh(Q_aug.T @ (-delta_star) @ Q_aug)

    # Analytic S, (-S)^{-1}, w^T(-S)^{-1}w
    r = 2.0 * rho2 - 1.0
    s = r ** (-0.5)
    # Solve sin(n*theta) + s*sin((n-1)*theta) = 0 on (pi/(n-0.5), pi/(n-1))
    lo = math.pi / (n - 0.5) + 1e-13
    hi = math.pi / (n - 1.0) - 1e-13
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if math.sin(n * mid) + s * math.sin((n - 1) * mid) > 0:
            lo = mid
        else:
            hi = mid
    theta = 0.5 * (lo + hi)
    S_mat = np.array([[math.sin(abs(i - j) * theta) for j in range(n)] for i in range(n)], dtype=float)
    B_inv = np.zeros((n, n), dtype=float)
    for i in range(1, n - 1):
        B_inv[i, i] = math.cos(theta) / math.sin(theta)
    for i in range(n - 1):
        B_inv[i, i + 1] = -0.5 / math.sin(theta)
        B_inv[i + 1, i] = -0.5 / math.sin(theta)
    corner = math.sin((n - 2) * theta) / (2.0 * math.sin(theta) * math.sin((n - 1) * theta))
    B_inv[0, 0] = corner
    B_inv[n - 1, n - 1] = corner
    off = -0.5 / math.sin((n - 1) * theta)
    B_inv[0, n - 1] = off
    B_inv[n - 1, 0] = off
    inv_err = float(np.max(np.abs((-S_mat) @ B_inv - np.eye(n))))
    w = np.array([s ** i for i in range(n)], dtype=float)
    quad_val = float(w @ B_inv @ w)

    return {
        "n": n,
        "rho2": rho2,
        "min_eig_V": float(np.min(eigs_V)),
        "max_eig_V": float(np.max(eigs_V)),
        "inv_err": inv_err,
        "w_Sinv_w": quad_val,
    }


def cerny_reduced_secular_matrix(n: int, r: int, lam: float) -> np.ndarray:
    """Construct V32's exact m_{n,r} x m_{n,r} reduced secular matrix M_{n,r}(lam)."""
    if r < 2 or r > n:
        raise ValueError("Require 2 <= r <= n.")
    comps: List[Tuple[int, ...]] = []

    def gen(rem: int, k: int, prefix: Tuple[int, ...]) -> None:
        if k == 1:
            comps.append(prefix + (rem,))
            return
        for a in range(1, rem - k + 2):
            gen(rem - a, k - 1, prefix + (a,))

    gen(n, r, ())
    idx = {g: i for i, g in enumerate(comps)}
    m = len(comps)
    M = np.zeros((m, m), dtype=float)
    alpha = 1.0 / (2.0 * lam - 1.0)
    # Use k = 0 equation for each composition g
    for i, g in enumerate(comps):
        rot1 = g[1:] + g[:1]
        M[i, idx[rot1]] += 2.0 * lam * (alpha ** (-(g[0] - 1)))
        M[i, i] -= 1.0
        if g[0] > 1:
            tg = (g[0] - 1,) + g[1:-1] + (g[-1] + 1,)
            M[i, idx[tg]] -= 1.0
    return M


def verify_augmented_torsion_criterion(
    cols: Sequence[Sequence[int]],
    target: Sequence[int],
    p: int,
) -> Dict[str, Any]:
    """Exact augmented-matrix criterion (Theorem 19.2) for tau_r^Q <= L < tau_r^{F_p}."""
    rows_cols = [list(c) for c in cols]
    # Note _exact_rank_* expects list of column-vectors transposed or row space: rank(A) == rank(A^T)
    rk_Q = _exact_rank_Q(rows_cols)
    rk_Q_aug = _exact_rank_Q(rows_cols + [list(target)])
    rk_Fp = _exact_rank_Fp(rows_cols, p)
    rk_Fp_aug = _exact_rank_Fp(rows_cols + [list(target)], p)
    return {
        "rk_Q": rk_Q,
        "rk_Q_aug": rk_Q_aug,
        "rk_Fp": rk_Fp,
        "rk_Fp_aug": rk_Fp_aug,
        "in_Q": rk_Q == rk_Q_aug,
        "in_Fp": rk_Fp == rk_Fp_aug,
        "strict_torsion_gap": (rk_Q == rk_Q_aug) and (rk_Fp_aug == rk_Fp + 1),
    }


def hochster_top_betti(P_edges: Sequence[Tuple[int, int]], n: int) -> List[int]:
    """Compute top Hochster Betti numbers beta_{i, Q}(S / I_Delta) = tilde_beta_{n - i - 1}(Delta) (Theorem 19.3)."""
    edges = {tuple(sorted((int(u), int(v)))) for u, v in P_edges}
    faces = [
        tuple(S)
        for r in range(1, n + 1)
        for S in combinations(range(n), r)
        if all(tuple(sorted(e)) not in edges for e in combinations(S, 2))
    ]
    sc = SimplicialComplex(n, faces)
    betti = sc.betti_Q(reduced=True)
    # Return [beta_{i, Q} for i = 0..n] using padded betti
    padded = betti + [0] * max(0, n - len(betti) + 1)
    return [padded[n - i - 1] if 0 <= n - i - 1 < len(padded) else 0 for i in range(n + 1)]


def non_fiber_aligned_contraction(
    orbit_tensor: np.ndarray,
    f1: np.ndarray,
    f2: np.ndarray,
    f3: np.ndarray,
) -> np.ndarray:
    """Apply (f1 x f2 x f3) linear mode contraction to a 3-tensor (Theorem 22.2)."""
    return np.einsum("ai,bj,ck,ijk->abc", f1, f2, f3, orbit_tensor)


def multi_word_ingleton_check(words_maps: Sequence[Sequence[int]]) -> Dict[str, Any]:
    """Evaluate Ingleton functional I(0;1|2) + I(0;1|3) + I(2;3) - I(0;1) on 4 word maps (Theorem 22.4)."""
    if len(words_maps) != 4:
        raise ValueError("Require 4 word transition maps.")
    n = len(words_maps[0])

    def H(idxs: Tuple[int, ...]) -> float:
        cnt = Counter(tuple(words_maps[j][q] for j in idxs) for q in range(n))
        return -sum((c / n) * math.log2(c / n) for c in cnt.values())

    def MI(a: int, b: int, cond: Tuple[int, ...] = ()) -> float:
        h_cond = H(cond) if cond else 0.0
        return H((a,) + cond) + H((b,) + cond) - H((a, b) + cond) - h_cond

    ing = MI(0, 1, (2,)) + MI(0, 1, (3,)) + MI(2, 3) - MI(0, 1)
    return {
        "Ing": ing,
        "violated": ing < -1e-12,
        "H_all": H((0, 1, 2, 3)),
    }


def renyi2_shearer_slack(weights: Sequence[int], words_maps: Sequence[Sequence[int]]) -> float:
    """Compute weighted Renyi-2 Shearer slack sum_{|S|=2} H_2(X_S) - 2 H_2(X_0, X_1, X_2) (Theorem 22.4)."""
    if len(words_maps) != 3:
        raise ValueError("Require 3 word maps.")
    n = len(weights)
    M = sum(weights)

    def h2(idxs: Tuple[int, ...]) -> float:
        cnt: Dict[Tuple[int, ...], int] = {}
        for x in range(n):
            key = tuple(words_maps[j][x] for j in idxs)
            cnt[key] = cnt.get(key, 0) + weights[x]
        col = sum((v / M) ** 2 for v in cnt.values())
        return -math.log2(col)

    return h2((0, 1)) + h2((0, 2)) + h2((1, 2)) - 2.0 * h2((0, 1, 2))


def safe_set_deg2_decomposition(
    trans: Sequence[Sequence[int]],
    S_mask: int,
    h: int,
) -> Dict[str, Any]:
    """Compute exact SR + Size + Deg1Lifts + residual quadratic decomposition along R_t (Theorem 23.1)."""
    n = validate_automaton(trans)
    s = S_mask.bit_count()
    frontier = [S_mask]
    seen = {S_mask}
    layers: List[List[int]] = [[S_mask]]
    for _ in range(h):
        nxt_list: List[int] = []
        for m in frontier:
            for row in trans:
                img = 0
                for q in range(n):
                    if (m >> q) & 1:
                        img |= 1 << row[q]
                if img.bit_count() == s and img not in seen:
                    seen.add(img)
                    nxt_list.append(img)
        layers.append(sorted(nxt_list))
        frontier = layers[-1]

    pair_basis = list(combinations(range(n), 2))
    dim2 = n + len(pair_basis)
    pair_idx = {e: n + idx for idx, e in enumerate(pair_basis)}

    # Size equations l_i(v) = sum_{j != i} v_{i,j} - (s - 1) v_i = 0 (always rank n)
    size_rows: List[List[int]] = []
    for i in range(n):
        row = [0] * dim2
        row[i] = -(s - 1)
        for j in range(n):
            if j != i:
                e = (min(i, j), max(i, j))
                row[pair_idx[e]] = 1
        size_rows.append(row)

    cum_masks: List[int] = []
    trajectory: List[Dict[str, int]] = []
    for t in range(h + 1):
        cum_masks.extend(layers[t])
        vecs1 = [[(m >> i) & 1 for i in range(n)] for m in cum_masks]
        vecs2 = [phi_upto_r(v, 2) for v in vecs1]
        rk1 = _exact_rank_Q(vecs1)
        rk2 = _exact_rank_Q(vecs2)

        # SR equations from P_{h-t}
        edges_ht = short_pair_graph(trans, h - t)
        sr_rows: List[List[int]] = []
        for e in edges_ht:
            r_sr = [0] * dim2
            r_sr[pair_idx[tuple(sorted(e))]] = 1
            sr_rows.append(r_sr)

        # Deg-1 annihilators of vecs1 and their degree-1 lifts x_k * <c, x> = 0
        # Compute rational nullspace of vecs1 via sympy for exactness
        M1 = Matrix(vecs1)
        ns1 = M1.nullspace()
        deg1_lifts: List[List[int]] = []
        # Scale nullspace vectors to integers
        for nv in ns1:
            lcm_d = 1
            for entry in nv:
                r_ent = Rational(entry)
                lcm_d = math.lcm(lcm_d, int(r_ent.q))
            int_c = [int(Rational(entry) * lcm_d) for entry in nv]
            for k in range(n):
                lift = [0] * dim2
                for j in range(n):
                    if j == k:
                        lift[k] += int_c[j]
                    else:
                        e = (min(j, k), max(j, k))
                        lift[pair_idx[e]] += int_c[j]
                deg1_lifts.append(lift)

        rk_structural = _exact_rank_Q(sr_rows + size_rows + deg1_lifts)
        total_ann = dim2 - rk2
        resid = total_ann - rk_structural
        a_t = len(pair_basis) - len(edges_ht)
        k_t = rk2 - rk1
        trajectory.append({
            "t": t,
            "h_minus_t": h - t,
            "num_images": len(cum_masks),
            "rk1": rk1,
            "rk2": rk2,
            "num_edges_P_ht": len(edges_ht),
            "a_t": a_t,
            "k_t": k_t,
            "kappa_t": a_t - k_t,
            "rk_structural": rk_structural,
            "total_ann": total_ann,
            "resid": resid,
        })
    return {
        "n": n,
        "s": s,
        "h": h,
        "size_rank": _exact_rank_Q(size_rows),
        "trajectory": trajectory,
    }
