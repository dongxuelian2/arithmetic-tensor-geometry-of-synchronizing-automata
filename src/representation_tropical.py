"""Representation theory, S_2-isotypic spectral analysis, tropical Bellman fixed points, and Rényi-2 entropy."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction
from itertools import combinations
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from scipy.optimize import brentq
from sympy import Matrix, Poly, Symbol

from arithmetic_invariants import (
    elementary_symmetric_fiber_norm,
    transfer_operator_A1,
    unsigned_pair_transfer,
)
from automata import (
    pair_distances,
    quotient_automaton,
    transition_matrices,
    validate_automaton,
)
from tensor_krylov import _compute_tau_for_levels
from automata import backward_preimage_levels


def signed_exterior_square_transfer(trans: Sequence[Sequence[int]]) -> np.ndarray:
    """Construct E_2^{signed} = sum_{a in Sigma} (Lambda^2 M_a) on pairs {u < v}."""
    n = validate_automaton(trans)
    pairs = list(combinations(range(n), 2))
    p2i = {p: idx for idx, p in enumerate(pairs)}
    m = len(pairs)
    E2 = np.zeros((m, m), dtype=int)
    for idx, (u, v) in enumerate(pairs):
        for row in trans:
            nu, nv = row[u], row[v]
            if nu != nv:
                if nu < nv:
                    E2[p2i[(nu, nv)], idx] += 1
                else:
                    E2[p2i[(nv, nu)], idx] -= 1
    return E2


def tensor_square_transfer(trans: Sequence[Sequence[int]]) -> np.ndarray:
    """Construct A_2 = sum_{a in Sigma} M_a^{otimes 2} of size n^2 x n^2."""
    n = validate_automaton(trans)
    mats = transition_matrices(trans)
    A2 = np.zeros((n * n, n * n), dtype=int)
    for M in mats:
        A2 += np.kron(M, M)
    return A2


def s2_isotypic_decomposition(trans: Sequence[Sequence[int]], exact_poly: bool = True) -> Dict[str, object]:
    """Verify A_2 = A_1 (+) B_2 (+) E_2^{signed} under the S_2-isotypic decomposition.

    Sym^2(C^n) splits into the diagonal (isomorphic to C^n with operator A_1) and
    the symmetric off-diagonal subspace (with operator B_2), while Lambda^2(C^n)
    carries E_2^{signed} = sum_a Lambda^2 M_a.
    """
    n = validate_automaton(trans)
    k = len(trans)
    A1 = transfer_operator_A1(trans)
    _, B2 = unsigned_pair_transfer(trans)
    E2 = signed_exterior_square_transfer(trans)
    A2 = tensor_square_transfer(trans)

    rho_B2 = float(max(abs(np.linalg.eigvals(B2.astype(float)))) / k) if B2.size else 0.0
    rho_E2 = float(max(abs(np.linalg.eigvals(E2.astype(float)))) / k) if E2.size else 0.0

    poly_match: Optional[bool] = None
    if exact_poly:
        lam = Symbol("lam")
        pA2 = Poly(Matrix(A2.tolist()).charpoly(lam).as_expr(), lam)
        pA1 = Poly(Matrix(A1.tolist()).charpoly(lam).as_expr(), lam)
        pB2 = Poly(Matrix(B2.tolist()).charpoly(lam).as_expr(), lam) if B2.size else Poly(1, lam)
        pE2 = Poly(Matrix(E2.tolist()).charpoly(lam).as_expr(), lam) if E2.size else Poly(1, lam)
        poly_match = pA2 == pA1 * pB2 * pE2

    return {
        "n": n,
        "k": k,
        "charpoly_factorization_exact": poly_match,
        "rho_B2": rho_B2,
        "rho_E2_signed": rho_E2,
        "wielandt_gap": rho_B2 - rho_E2,
    }


def cerny_secular_rho2(n: int) -> float:
    """Solve the exact Chebyshev/trigonometric secular equation for rho_2(C_n) (n >= 3)."""
    if n < 3:
        raise ValueError("Secular equation applies for n >= 3.")

    def residual(lam: float) -> float:
        alpha = 1.0 / (2.0 * lam - 1.0)
        sa = math.sqrt(alpha)
        val = (4.0 * lam * lam) * (alpha ** (-(n - 1.5))) - (sa + 1.0 / sa)
        c = val / 2.0
        if c >= 1.0:
            return 1.0
        if c <= -1.0:
            return -1.0
        theta = math.acos(c)
        return math.sin(n * theta) + sa * math.sin((n - 1) * theta)

    lo = max(0.5001, 1.0 - 4.0 / ((n - 0.5) ** 3))
    hi = 1.0 - 0.25 / ((n - 0.5) ** 3)
    return float(brentq(residual, lo, hi, xtol=1e-15, maxiter=200))


def mixing_spectral_radius(trans: Sequence[Sequence[int]]) -> float:
    """Return the subdominant spectral radius rho_mix(k^{-1} A_1) (max |lam| < 1 if unique Perron 1)."""
    A1 = transfer_operator_A1(trans).astype(float) / len(trans)
    eigs = np.linalg.eigvals(A1)
    # Sort moduli descending and drop one eigenvalue equal to 1 (stationary Perron root)
    mods = sorted((abs(z) for z in eigs), reverse=True)
    if len(mods) <= 1:
        return 0.0
    # Guard against O(eps^{1/m}) numerical noise from Jordan nilpotent blocks at 0
    val = float(mods[1])
    if check_nilpotent_mixing_fast(A1):
        return 0.0
    return val


def check_nilpotent_mixing_fast(P1: np.ndarray) -> bool:
    n = P1.shape[0]
    if n <= 1:
        return True
    basis = []
    for i in range(n - 1):
        v = np.zeros(n, dtype=float)
        v[i] = 1.0
        v[i + 1] = -1.0
        basis.append(v)
    Q_aug, _ = np.linalg.qr(np.column_stack(basis))
    P_V = Q_aug.T @ P1 @ Q_aug
    return float(np.linalg.norm(np.linalg.matrix_power(P_V, n - 1), "fro")) < 1e-10


def expected_pair_merge_times(trans: Sequence[Sequence[int]]) -> Optional[List[float]]:
    """Compute E[T_merge({u, v})] under uniform i.i.d. random letters by solving (I - k^{-1} B_2^T) t = 1."""
    _, B2 = unsigned_pair_transfer(trans)
    m = B2.shape[0]
    if m == 0:
        return []
    P = B2.astype(float).T / len(trans)
    mat = np.eye(m) - P
    try:
        sol = np.linalg.solve(mat, np.ones(m))
    except np.linalg.LinAlgError:
        return None
    return [float(x) for x in sol]


def tropical_pair_distance_fixed_point(
    trans: Sequence[Sequence[int]],
) -> Tuple[int, Dict[Tuple[int, int], Optional[int]]]:
    """Compute pair distances by iterating the tropical Bellman operator T^{trop} to fixed point."""
    n = validate_automaton(trans)
    pairs = list(combinations(range(n), 2))
    INF = 10 ** 9
    dist: Dict[Tuple[int, int], int] = {p: INF for p in pairs}
    steps = 0
    while True:
        changed = False
        nxt: Dict[Tuple[int, int], int] = {}
        for u, v in pairs:
            best = INF
            for row in trans:
                nu, nv = row[u], row[v]
                if nu == nv:
                    cand = 1
                else:
                    npair = (nu, nv) if nu < nv else (nv, nu)
                    cand = 1 + dist[npair] if dist[npair] < INF else INF
                if cand < best:
                    best = cand
            nxt[(u, v)] = best
            if best != dist[(u, v)]:
                changed = True
        dist = nxt
        steps += 1
        if not changed:
            break
    out = {p: (d if d < INF else None) for p, d in dist.items()}
    return steps, out


def augmentation_radical_profile(trans: Sequence[Sequence[int]]) -> Dict[str, int]:
    """Compute exact dimensions of transition algebra R(A) and augmentation radical T = V*Jac(R(A)) over Q.

    Uses Dickson's theorem over Q: Jac(R) = ker(trace bilinear form (x, y) |-> tr_V(xy))
    for R acting on the (n-1)-dimensional augmentation module V = Aug_Q(Q).
    """
    n = validate_automaton(trans)
    d = n - 1
    if d == 0:
        return {"n": n, "dim_R": 0, "radical_h": 0, "head_d": 0}

    def compose(x: Tuple[int, ...], y: Tuple[int, ...]) -> Tuple[int, ...]:
        return tuple(y[q] for q in x)

    def aug_vec(row: Tuple[int, ...]) -> List[Fraction]:
        return [
            Fraction(int(row[p] == j) - int(row[-1] == j))
            for p in range(d)
            for j in range(d)
        ]

    # Maintain Q-echelon basis of End(V) elements generated by transition words
    basis: Dict[int, List[Fraction]] = {}

    def add_basis(vec: Sequence[Fraction]) -> bool:
        v = list(vec)
        m = len(v)
        for col, b in basis.items():
            if v[col] != 0:
                fac = v[col]
                v = [v[j] - fac * b[j] for j in range(m)]
        piv = next((j for j in range(m) if v[j] != 0), None)
        if piv is None:
            return False
        inv = Fraction(1, 1) / v[piv]
        basis[piv] = [x * inv for x in v]
        return True

    ident = tuple(range(n))
    rows_t = [tuple(r) for r in trans]
    words: List[Tuple[int, ...]] = [ident]
    add_basis(aug_vec(ident))
    for w in words:
        for a in rows_t:
            y = compose(w, a)
            if add_basis(aug_vec(y)):
                words.append(y)
        if len(basis) == d * d:
            break

    dim_R = len(basis)
    if dim_R == d * d:
        return {"n": n, "dim_R": dim_R, "radical_h": 0, "head_d": d}

    # Trace on V of product y * x equals fixed points of (x followed by y) minus 1
    # Note: in right action, M_x M_y corresponds to compose(x, y); trace(M_x M_y) = #{i : y[x[i]] == i} - 1
    k = len(words)
    gram = [
        [Fraction(sum(1 for i in range(n) if words[b][words[a][i]] == i) - 1) for b in range(k)]
        for a in range(k)
    ]

    # RREF of Gram to extract nullspace (radical coefficients)
    pivots: List[int] = []
    mat = [row[:] for row in gram]
    for col in range(k):
        rk = len(pivots)
        piv_row = next((r for r in range(rk, k) if mat[r][col] != 0), None)
        if piv_row is None:
            continue
        mat[rk], mat[piv_row] = mat[piv_row], mat[rk]
        div = mat[rk][col]
        mat[rk] = [x / div for x in mat[rk]]
        for r in range(k):
            if r != rk and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [mat[r][c] - fac * mat[rk][c] for c in range(k)]
        pivots.append(col)

    free_cols = [c for c in range(k) if c not in pivots]
    aug_mats = [aug_vec(w) for w in words]

    # Compute row space of T = V * Jac(R(A)) inside V (dimension d)
    t_basis: Dict[int, List[Fraction]] = {}
    for fc in free_cols:
        coeffs = [Fraction(0)] * k
        coeffs[fc] = Fraction(1)
        for i, pcol in enumerate(pivots):
            coeffs[pcol] = -mat[i][fc]
        flat = [sum(coeffs[idx] * aug_mats[idx][j] for idx in range(k) if coeffs[idx] != 0) for j in range(d * d)]
        for row_idx in range(d):
            v = flat[row_idx * d : (row_idx + 1) * d]
            for col, b in t_basis.items():
                if v[col] != 0:
                    fac = v[col]
                    v = [v[j] - fac * b[j] for j in range(d)]
            piv = next((j for j in range(d) if v[j] != 0), None)
            if piv is not None:
                inv = Fraction(1, 1) / v[piv]
                t_basis[piv] = [x * inv for x in v]

    h = len(t_basis)
    return {"n": n, "dim_R": dim_R, "radical_h": h, "head_d": d - h}


def quotient_pullback_check(
    trans: Sequence[Sequence[int]],
    classes: Sequence[Sequence[int]],
    r: int,
    ring: str = "Q",
    prime: Optional[int] = None,
) -> Tuple[bool, List[Tuple[Optional[int], Optional[int]]]]:
    """Verify split-injection functoriality tau_r^R(A/sigma, C) == tau_r^R(A, C) for every class C."""
    quot = quotient_automaton(trans, classes)
    n_quot = len(classes)
    pairs_out: List[Tuple[Optional[int], Optional[int]]] = []
    all_ok = True
    for cid, cls in enumerate(classes):
        _, lv_q = backward_preimage_levels(quot, cid)
        t_quot = _compute_tau_for_levels(lv_q, n_quot, r, ring=ring, prime=prime)

        # In A, collect backward preimage levels starting from subset C = cls
        # Here we verify using singletons only when |cls|==1, or subset levels of C in A
        n = validate_automaton(trans)
        preimages: List[List[int]] = []
        for row in trans:
            masks = [0] * n
            for i, j in enumerate(row):
                masks[j] |= 1 << i
            preimages.append(masks)
        init_mask = sum(1 << q for q in cls)
        full_mask = (1 << n) - 1
        seen = {init_mask}
        frontier = [init_mask]
        levels_a: List[List[Tuple[int, ...]]] = [
            [tuple((init_mask >> i) & 1 for i in range(n))]
        ]
        found_full = init_mask == full_mask
        while frontier and not found_full:
            nf: List[int] = []
            for m in frontier:
                for pm in preimages:
                    nm = 0
                    x = m
                    while x:
                        lsb = x & -x
                        q = lsb.bit_length() - 1
                        nm |= pm[q]
                        x ^= lsb
                    if nm not in seen:
                        seen.add(nm)
                        nf.append(nm)
                        if nm == full_mask:
                            found_full = True
            if nf:
                levels_a.append([tuple((m >> i) & 1 for i in range(n)) for m in nf])
            frontier = nf
        t_orig = _compute_tau_for_levels(levels_a, n, r, ring=ring, prime=prime)
        pairs_out.append((t_quot, t_orig))
        if t_quot != t_orig:
            all_ok = False
    return all_ok, pairs_out


def renyi2_fiber_entropy_stats(trans: Sequence[Sequence[int]], max_L: int) -> List[Dict[str, float]]:
    """Compute exact E[H_1(w)], E[H_2(w)], and the Jensen lower bound from B_2^L for L = 1..max_L."""
    n = validate_automaton(trans)
    k = len(trans)
    _, B2 = unsigned_pair_transfer(trans)
    results: List[Dict[str, float]] = []
    # Exact enumeration of word maps by tracking frequencies of distinct mappings Q -> Q
    maps: Dict[Tuple[int, ...], int] = {tuple(range(n)): 1}
    B2_pow = np.eye(B2.shape[0], dtype=object) if B2.size else np.zeros((0, 0), dtype=object)
    B2_obj = B2.astype(object)
    for L in range(1, max_L + 1):
        next_maps: Dict[Tuple[int, ...], int] = {}
        for wmap, cnt in maps.items():
            for row in trans:
                nw = tuple(row[x] for x in wmap)
                next_maps[nw] = next_maps.get(nw, 0) + cnt
        maps = next_maps
        if B2.size:
            B2_pow = B2_pow @ B2_obj

        tot_words = float(k ** L)
        sum_h1 = 0.0
        sum_h2 = 0.0
        sum_e2 = 0
        for wmap, cnt in maps.items():
            counts = [0] * n
            for q in wmap:
                counts[q] += 1
            h1 = -sum((c / n) * math.log(c / n) for c in counts if c > 0)
            p2_sum = sum((c / n) ** 2 for c in counts)
            h2 = -math.log(p2_sum)
            sum_h1 += cnt * h1
            sum_h2 += cnt * h2
            sum_e2 += cnt * elementary_symmetric_fiber_norm(wmap, 2)

        b2_sum = int(B2_pow.sum()) if B2.size else 0
        assert sum_e2 == b2_sum, f"Fiber norm mismatch at L={L}: {sum_e2} != {b2_sum}"
        jensen_lb = -math.log(max(1e-15, 1.0 - 2.0 * b2_sum / (n * n * tot_words)))
        results.append(
            {
                "L": L,
                "E_H1": sum_h1 / tot_words,
                "E_H2": sum_h2 / tot_words,
                "jensen_B2_lower_bound": jensen_lb,
            }
        )
    return results


def cerny_mixing_rho_exact(n: int) -> float:
    """High-precision solver for the subdominant mixing spectral radius rho_mix(C_n).

    Solves mu * (2*mu - 1)^{n - 1} = 1 near theta = 2*pi / (n - 1/2) via complex Newton iteration.
    """
    if n < 2:
        raise ValueError("Require n >= 2.")
    if n == 2:
        return 0.5
    u = n - 0.5
    th = 2.0 * math.pi / u
    mu = 0.5 * (1.0 + cmath.exp(1j * th))
    for _ in range(35):
        f = cmath.log(mu) + (n - 1) * cmath.log(2.0 * mu - 1.0) - 2j * math.pi
        df = 1.0 / mu + 2.0 * (n - 1) / (2.0 * mu - 1.0)
        mu -= f / df
    return float(abs(mu))


def check_nilpotent_mixing(trans: Sequence[Sequence[int]]) -> Dict[str, object]:
    """Verify rho_mix(A) == 0 iff (P_1|_V)^{n-1} == 0 on the augmentation subspace V."""
    n = validate_automaton(trans)
    k = len(trans)
    P1 = transfer_operator_A1(trans).astype(float) / k
    rho_mix = mixing_spectral_radius(trans)
    # Build orthonormal basis of augmentation subspace V = {v : 1^T v = 0}
    basis = []
    for i in range(n - 1):
        v = np.zeros(n, dtype=float)
        v[i] = 1.0
        v[i + 1] = -1.0
        basis.append(v)
    Q_aug, _ = np.linalg.qr(np.column_stack(basis)) if basis else (np.zeros((n, 0)), np.zeros((0, 0)))
    P_V = Q_aug.T @ P1 @ Q_aug
    P_V_pow = np.linalg.matrix_power(P_V, max(1, n - 1)) if n >= 2 else P_V
    nilpotent_norm = float(np.linalg.norm(P_V_pow, "fro"))
    return {
        "n": n,
        "rho_mix": rho_mix,
        "aug_power_frob_norm": nilpotent_norm,
        "is_instantaneous_mixing": nilpotent_norm < 1e-10,
    }
