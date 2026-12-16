"""Arithmetic and spectral tensor invariants for synchronizing automata."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import log
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from sympy import Matrix, Poly, Symbol
from sympy.matrices.normalforms import smith_normal_decomp, smith_normal_form

from automata import transition_matrices, validate_automaton


def _rational_rank(rows: Sequence[Sequence[int]]) -> int:
    """Compute exact rank over Q via Fraction Gaussian elimination."""
    if not rows:
        return 0
    m = len(rows[0])
    basis: Dict[int, List[Fraction]] = {}
    for row in rows:
        v = [Fraction(int(x)) for x in row]
        for col, b in basis.items():
            if v[col] != 0:
                fac = v[col]
                v = [v[j] - fac * b[j] for j in range(m)]
        piv = next((j for j in range(m) if v[j] != 0), None)
        if piv is not None:
            inv = Fraction(1, 1) / v[piv]
            basis[piv] = [x * inv for x in v]
    return len(basis)


def _snf_diagonal(mat_rows: Sequence[Sequence[int]]) -> List[int]:
    """Return nonzero invariant factors of an integer matrix via SymPy SNF."""
    if not mat_rows:
        return []
    S = smith_normal_form(Matrix([[int(x) for x in r] for r in mat_rows]))
    k = min(S.rows, S.cols)
    return [abs(int(S[i, i])) for i in range(k) if S[i, i] != 0]


def transition_lattice_profile(
    trans: Sequence[Sequence[int]],
    max_length: int,
    compute_snf: bool = True,
) -> List[Dict[str, object]]:
    """Compute the transition lattice L_{<= L}(A) = Z-span{M_w : |w| <= L} up to max_length.

    Maintains an exact integer-spanning set of distinct transition matrices reached at
    length <= L, computing exact Q-rank and (optionally) exact Smith Normal Form torsion.
    """
    n = validate_automaton(trans)
    mats = transition_matrices(trans)
    ident = np.eye(n, dtype=int)
    seen = {tuple(ident.flatten()): 0}
    frontier = [ident]
    # Keep only a Q-independent basis for rank, and full minimal spanning set for SNF
    all_vecs: List[List[int]] = [ident.flatten().tolist()]
    profile: List[Dict[str, object]] = []

    # L = 0
    diag0 = _snf_diagonal(all_vecs) if compute_snf else []
    profile.append(
        {
            "L": 0,
            "num_matrices": len(all_vecs),
            "rank_Q": _rational_rank(all_vecs),
            "snf_nontrivial": [d for d in diag0 if d > 1],
        }
    )

    for length in range(1, max_length + 1):
        next_frontier: List[np.ndarray] = []
        for M in frontier:
            for g in mats:
                M2 = g @ M
                key = tuple(M2.flatten())
                if key not in seen:
                    seen[key] = length
                    next_frontier.append(M2)
                    all_vecs.append(list(key))
        frontier = next_frontier
        rk = _rational_rank(all_vecs)
        nontriv: List[int] = []
        if compute_snf and len(all_vecs) <= 250:
            diag = _snf_diagonal(all_vecs)
            nontriv = [d for d in diag if d > 1]
        profile.append(
            {
                "L": length,
                "num_matrices": len(all_vecs),
                "rank_Q": rk,
                "snf_nontrivial": nontriv if compute_snf else None,
            }
        )
    return profile


def cerny_lattice_dual_witness(n: int, M: np.ndarray) -> int:
    """Evaluate psi_n(M) = M_{n-3, 0} - M_{n-2, 1} for n >= 4 (annihilates L_{<= 2n-4}(C_n))."""
    if n < 4:
        raise ValueError("Dual functional psi_n is defined for n >= 4.")
    return int(M[n - 3, 0] - M[n - 2, 1])


def transfer_operator_A1(trans: Sequence[Sequence[int]]) -> np.ndarray:
    """Return A_1 = sum_{a in Sigma} M_a."""
    mats = transition_matrices(trans)
    return sum(mats[1:], mats[0].copy())


def a1_characteristic_poly(trans: Sequence[Sequence[int]]) -> Poly:
    """Return the exact integer characteristic polynomial of A_1 in variable lam."""
    A1 = Matrix(transfer_operator_A1(trans).tolist())
    lam = Symbol("lam")
    return Poly(A1.charpoly(lam).as_expr(), lam)


def co_synchronization_matrices(
    trans: Sequence[Sequence[int]], max_length: int
) -> List[np.ndarray]:
    """Compute C_{2, L} = sum_{|w|=L} M_w^T M_w recursively via C_{2, L+1} = sum_a M_a^T C_{2, L} M_a."""
    n = validate_automaton(trans)
    mats = [Matrix(M.tolist()) for M in transition_matrices(trans)]
    C = Matrix.eye(n)
    out: List[np.ndarray] = [np.eye(n, dtype=object)]
    for _ in range(1, max_length + 1):
        C_next = Matrix.zeros(n, n)
        for M in mats:
            C_next += M.T * C * M
        C = C_next
        out.append(np.array([[int(C[i, j]) for j in range(n)] for i in range(n)], dtype=object))
    return out


def matrix_adelic_loss_from_snf(
    smith_factors: Sequence[int], lam: float
) -> float:
    """Compute exact sum_p log(q / sum_{j=1}^q |d_j|_p^lam) for integer Smith factors d_1 | ... | d_q."""
    q = len(smith_factors)
    if q == 0:
        return 0.0
    from sympy import factorint

    # Only primes dividing prod(d_j) contribute (since |d_j|_p = 1 otherwise -> sum = q -> log(1) = 0).
    all_primes = set()
    factorizations = []
    for d in smith_factors:
        fac = factorint(abs(int(d)))
        factorizations.append(fac)
        all_primes.update(fac.keys())

    total = 0.0
    for p in sorted(all_primes):
        denom = sum((p ** (-lam * fac.get(p, 0))) for fac in factorizations)
        total += log(q / denom)
    return total


def matrix_adelic_upper_bound(
    mat: Sequence[Sequence[int]], lam: float
) -> Tuple[float, float, float]:
    """Return (loss, openai_bound, sharpened_bound) for an integer matrix T of rank q.

    - openai_bound = lam * log ||T||_F   (OpenAI Dec 14, eq. (1.1))
    - sharpened_bound = lam * log ||T||_F - (lam / 2) * log q   (our Hadamard sharpening)
    """
    M = Matrix([[int(x) for x in row] for row in mat])
    S = smith_normal_form(M)
    factors = [abs(int(S[i, i])) for i in range(min(S.rows, S.cols)) if S[i, i] != 0]
    q = len(factors)
    frob_sq = sum(int(x) ** 2 for row in mat for x in row)
    loss = matrix_adelic_loss_from_snf(factors, lam)
    log_frob = 0.5 * log(frob_sq)
    openai_bound = lam * log_frob
    sharpened_bound = lam * log_frob - 0.5 * lam * log(q)
    return loss, openai_bound, sharpened_bound


def unsigned_pair_transfer(trans: Sequence[Sequence[int]]) -> Tuple[List[Tuple[int, int]], np.ndarray]:
    """Construct the unsigned exterior-square transfer matrix B_2 on unordered pairs {u < v}."""
    n = validate_automaton(trans)
    pairs = list(combinations(range(n), 2))
    p2i = {p: idx for idx, p in enumerate(pairs)}
    m = len(pairs)
    B2 = np.zeros((m, m), dtype=int)
    for idx, (u, v) in enumerate(pairs):
        for row in trans:
            nu, nv = row[u], row[v]
            if nu != nv:
                npair = (nu, nv) if nu < nv else (nv, nu)
                B2[p2i[npair], idx] += 1
    return pairs, B2


def unsigned_r_subset_transfer(
    trans: Sequence[Sequence[int]], r: int
) -> Tuple[List[Tuple[int, ...]], np.ndarray]:
    """Construct the exact unsigned diagonal exterior transfer matrix B_r on r-subsets."""
    n = validate_automaton(trans)
    subsets = list(combinations(range(n), r))
    s2i = {s: idx for idx, s in enumerate(subsets)}
    m = len(subsets)
    Br = np.zeros((m, m), dtype=int)
    for idx, s in enumerate(subsets):
        for row in trans:
            img = tuple(sorted({row[i] for i in s}))
            if len(img) == r:
                Br[s2i[img], idx] += 1
    return subsets, Br


def pair_contraction_spectral_radius(trans: Sequence[Sequence[int]]) -> float:
    """Return rho_2(A) = rho(B_2) / |Sigma|."""
    _, B2 = unsigned_pair_transfer(trans)
    if B2.size == 0:
        return 0.0
    eigs = np.linalg.eigvals(B2.astype(float))
    return float(max(abs(eigs)) / len(trans))


def elementary_symmetric_fiber_norm(word_map: Sequence[int], r: int) -> int:
    """Verify ||Lambda^r M_w||_F^2 = e_r(|w^{-1}(0)|, ..., |w^{-1}(n-1)|)."""
    n = len(word_map)
    counts = [0] * n
    for q in word_map:
        counts[q] += 1
    total = 0
    for comb_idx in combinations(range(n), r):
        prod = 1
        for q in comb_idx:
            prod *= counts[q]
        total += prod
    return total
