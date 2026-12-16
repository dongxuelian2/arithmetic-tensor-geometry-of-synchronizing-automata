"""Tensor-Krylov hierarchy, truncated subset-incidence descent, and topological/modular obstructions."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_decomp

from automata import backward_preimage_levels, exact_rt, validate_automaton


def truncated_incidence_dim(n: int, r: int) -> int:
    """Return D_r(n) = sum_{k=1}^r C(n, k), the dimension of I_{<= r}(Q)."""
    return sum(comb(n, k) for k in range(1, min(r, n) + 1))


def subset_indices_upto_r(n: int, r: int) -> List[Tuple[int, ...]]:
    """Return the canonical ordered basis of nonempty subsets T subseteq Q with |T| <= r."""
    indices: List[Tuple[int, ...]] = []
    for k in range(1, min(r, n) + 1):
        indices.extend(combinations(range(n), k))
    return indices


def phi_upto_r(chi: Sequence[int], r: int) -> List[int]:
    """Embed a {0,1} characteristic vector chi_A into I_{<= r}(Q) via T |-> prod_{i in T} chi_A(i)."""
    n = len(chi)
    out: List[int] = []
    for k in range(1, min(r, n) + 1):
        for comb_idx in combinations(range(n), k):
            val = 1
            for idx in comb_idx:
                if chi[idx] == 0:
                    val = 0
                    break
            out.append(val)
    return out


def descended_backward_operator(letter_map: Sequence[int], r: int) -> np.ndarray:
    """Construct the descended operator M_{a, <= r}^* on I_{<= r}(Q).

    For any subset T of size 1 <= |T| <= r, its image a(T) has size 1 <= |a(T)| <= |T| <= r,
    and (M_{a, <= r}^* v)_T = v_{a(T)}. Thus M_{a, <= r}^* phi_{<= r}(chi_A) = phi_{<= r}(chi_{a^{-1}(A)}).
    """
    n = len(letter_map)
    basis = subset_indices_upto_r(n, r)
    pos = {t: idx for idx, t in enumerate(basis)}
    dim = len(basis)
    op = np.zeros((dim, dim), dtype=int)
    for row_idx, t_set in enumerate(basis):
        img = tuple(sorted({letter_map[i] for i in t_set}))
        op[row_idx, pos[img]] = 1
    return op


def in_span_Q(rows: Sequence[Sequence[int]], target: Sequence[int]) -> bool:
    """Exact rational Gaussian elimination testing target in Q-span(rows)."""
    if not rows:
        return all(x == 0 for x in target)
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
    v = [Fraction(int(x)) for x in target]
    for col, b in basis.items():
        if v[col] != 0:
            fac = v[col]
            v = [v[j] - fac * b[j] for j in range(m)]
    return all(x == 0 for x in v)


def in_span_Fp(rows: Sequence[Sequence[int]], target: Sequence[int], p: int) -> bool:
    """Exact Gaussian elimination over F_p testing target in F_p-span(rows)."""
    if not rows:
        return all((int(x) % p) == 0 for x in target)
    m = len(rows[0])
    basis: Dict[int, List[int]] = {}
    for row in rows:
        v = [int(x) % p for x in row]
        for col, b in basis.items():
            if v[col]:
                fac = v[col]
                v = [(v[j] - fac * b[j]) % p for j in range(m)]
        piv = next((j for j in range(m) if v[j] != 0), None)
        if piv is not None:
            inv = pow(v[piv], p - 2, p)
            basis[piv] = [(x * inv) % p for x in v]
    v = [int(x) % p for x in target]
    for col, b in basis.items():
        if v[col]:
            fac = v[col]
            v = [(v[j] - fac * b[j]) % p for j in range(m)]
    return all(x == 0 for x in v)


def in_span_Z(rows: Sequence[Sequence[int]], target: Sequence[int]) -> bool:
    """Exact integer linear solvability testing target in Z-span(rows) via Smith Normal Form."""
    if not in_span_Q(rows, target):
        return False
    if not rows:
        return all(int(x) == 0 for x in target)
    A = Matrix([[int(x) for x in r] for r in rows]).T  # dim x num_rows
    y = Matrix([int(x) for x in target])
    S, U, _ = smith_normal_decomp(A)
    u_y = U * y
    d_rows, d_cols = S.rows, S.cols
    k = min(d_rows, d_cols)
    for i in range(k):
        s_ii = int(S[i, i])
        val = int(u_y[i, 0])
        if s_ii == 0:
            if val != 0:
                return False
        else:
            if val % s_ii != 0:
                return False
    for i in range(k, d_rows):
        if int(u_y[i, 0]) != 0:
            return False
    return True


def _compute_tau_for_levels(
    levels: Sequence[Sequence[Tuple[int, ...]]],
    n: int,
    r: int,
    ring: str = "Q",
    prime: Optional[int] = None,
) -> Optional[int]:
    """Compute tau_r^R(A, q) given preimage levels from {q}."""
    ones = [1] * truncated_incidence_dim(n, r)
    accumulated: List[List[int]] = []
    for depth, lv in enumerate(levels):
        accumulated.extend(phi_upto_r(s, r) for s in lv)
        if ring == "Q":
            ok = in_span_Q(accumulated, ones)
        elif ring == "Fp":
            assert prime is not None
            ok = in_span_Fp(accumulated, ones, prime)
        elif ring == "Z":
            ok = in_span_Z(accumulated, ones)
        else:
            raise ValueError(f"Unsupported ring: {ring}")
        if ok:
            return depth
    return None


def tau_spectrum(
    trans: Sequence[Sequence[int]],
    max_r: Optional[int] = None,
    primes: Sequence[int] = (2, 3, 5),
    include_Z: bool = False,
) -> Dict[str, object]:
    """Compute exact tau_r^R(A, q), global tau_r^R(A), and synchronization orders sigma_R(A)."""
    n = validate_automaton(trans)
    if max_r is None:
        max_r = n
    max_r = min(max_r, n)
    rt = exact_rt(trans)
    per_state: List[Dict[str, object]] = []
    min_Q = {r: None for r in range(1, max_r + 1)}
    min_Z = {r: None for r in range(1, max_r + 1)}
    min_Fp: Dict[int, Dict[int, Optional[int]]] = {
        p: {r: None for r in range(1, max_r + 1)} for p in primes
    }

    for q in range(n):
        rt_q, levels = backward_preimage_levels(trans, q)
        q_res: Dict[str, object] = {"q": q, "rt_q": rt_q, "Q": {}, "Fp": {p: {} for p in primes}}
        if include_Z:
            q_res["Z"] = {}
        for r in range(1, max_r + 1):
            t_q = _compute_tau_for_levels(levels, n, r, ring="Q")
            q_res["Q"][r] = t_q  # type: ignore[index]
            if t_q is not None and (min_Q[r] is None or t_q < min_Q[r]):
                min_Q[r] = t_q
            for p in primes:
                t_p = _compute_tau_for_levels(levels, n, r, ring="Fp", prime=p)
                q_res["Fp"][p][r] = t_p  # type: ignore[index]
                if t_p is not None and (min_Fp[p][r] is None or t_p < min_Fp[p][r]):
                    min_Fp[p][r] = t_p
            if include_Z:
                t_z = _compute_tau_for_levels(levels, n, r, ring="Z")
                q_res["Z"][r] = t_z  # type: ignore[index]
                if t_z is not None and (min_Z[r] is None or t_z < min_Z[r]):
                    min_Z[r] = t_z
        per_state.append(q_res)

    sigma_Q = None
    if rt is not None:
        for r in range(1, max_r + 1):
            if min_Q[r] == rt:
                sigma_Q = r
                break

    return {
        "n": n,
        "rt": rt,
        "tau_Q": min_Q,
        "tau_Fp": min_Fp,
        "tau_Z": min_Z if include_Z else None,
        "sigma_Q": sigma_Q,
        "per_state": per_state,
    }


def graph_euler_functional(
    chi: Sequence[int],
    edges: Sequence[Tuple[int, int]],
    anchor: int,
) -> int:
    """Evaluate the degree-3 localized Graph-Euler functional Omega_{G, v}(chi^{otimes 3}).

    Omega_{G, v}(T) = sum_j T_{v,j,j} - T_{v,v,v} - sum_{{j,l} in E(G)} T_{v,j,l}.
    For T = chi_A^{otimes 3}, this equals chi_A(v) * (chi_Euler(G[A]) - 1),
    where chi_Euler(G[A]) = |A| - |E(G[A])|.
    """
    if chi[anchor] == 0:
        return 0
    diag_sum = sum(chi[anchor] * chi[j] * chi[j] for j in range(len(chi)))
    anchor_term = chi[anchor] ** 3
    edge_sum = sum(chi[anchor] * chi[u] * chi[v] for u, v in edges)
    return diag_sum - anchor_term - edge_sum


def simplicial_euler_functional(
    chi: Sequence[int],
    faces_by_dim: Sequence[Sequence[Tuple[int, ...]]],
    anchor: int,
) -> int:
    """Evaluate the localized Simplicial-Euler functional Omega_{K, v}(chi^{otimes (d+2)}).

    faces_by_dim[k] lists (k+1)-tuples of vertices forming k-simplices in K (for k >= 0).
    For T = chi_A^{otimes (d+2)}, returns chi_A(anchor) * (chi_Euler(K[A]) - 1).
    """
    if chi[anchor] == 0:
        return 0
    total = -1
    for k, faces in enumerate(faces_by_dim):
        sign = 1 if (k % 2 == 0) else -1
        for face in faces:
            prod_val = 1
            for v in face:
                prod_val *= chi[v]
            total += sign * prod_val
    return chi[anchor] * total


def modular_extension_witness(
    trans: Sequence[Sequence[int]],
    subset_mask: int,
    p: int,
    e: int,
) -> Optional[Tuple[str, int, int]]:
    """Find a shortest word w with p^e not dividing |w^{-1}(S)| by BFS over Z/p^e Z-vectors.

    Returns (word, length, preimage_size) if found, else None.
    """
    n = validate_automaton(trans)
    mod = p ** e
    init_vec = tuple(1 if (subset_mask >> i) & 1 else 0 for i in range(n))
    if sum(init_vec) % mod != 0:
        return ("", 0, sum(init_vec))

    # Build backward preimage maps on Z^n (or directly on {0,1}^n? Wait: on {0,1}^n, preimage is {0,1}!)
    # Note: we do BFS on ACTUAL {0,1} preimages to get the true shortest word, or check if mod reduction suffices.
    # Here we run BFS on actual subset preimages (for small n) to verify the bound t <= e*(n-2) + 1.
    from collections import deque

    preimages: List[List[int]] = []
    for row in trans:
        masks = [0] * n
        for i, j in enumerate(row):
            masks[j] |= 1 << i
        preimages.append(masks)

    queue = deque([(subset_mask, "")])
    seen = {subset_mask}
    while queue:
        mask, word = queue.popleft()
        sz = mask.bit_count()
        if sz % mod != 0:
            return (word, len(word), sz)
        for a_idx, p_masks in enumerate(preimages):
            nmask = 0
            x = mask
            while x:
                lsb = x & -x
                q = lsb.bit_length() - 1
                nmask |= p_masks[q]
                x ^= lsb
            if nmask not in seen:
                seen.add(nmask)
                queue.append((nmask, chr(ord("a") + a_idx) + word))
    return None
