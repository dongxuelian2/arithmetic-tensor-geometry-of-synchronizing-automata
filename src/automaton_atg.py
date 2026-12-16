"""Automaton-Native Arithmetic Tensor Geometry (ATG) on multi-word orbit tensors,
diagonal adelic fiber-entropy chains, bipartite fiber-intersection Smith factors,
and multi-site entropic / Shearer submodularity bounds.
"""

from __future__ import annotations

import math
from collections import Counter
from itertools import combinations
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from sympy import Matrix, factorint
from sympy.matrices.normalforms import smith_normal_decomp

from automata import transition_matrices, validate_automaton
from conic_and_torsion import snf_torsion_analysis
from simplicial_topology import _exact_rank_Fp, _exact_rank_Q


def apply_word(trans: Sequence[Sequence[int]], word: Sequence[int]) -> List[int]:
    """Return the state map x |-> x * word as a list of length n."""
    n = validate_automaton(trans)
    state_map = list(range(n))
    for a in word:
        row = trans[a]
        state_map = [row[x] for x in state_map]
    return state_map


def word_matrix(trans: Sequence[Sequence[int]], word: Sequence[int]) -> np.ndarray:
    """Return the column-stochastic transition matrix M_w (M_w e_i = e_{i * w})."""
    n = validate_automaton(trans)
    f = apply_word(trans, word)
    M = np.zeros((n, n), dtype=int)
    for i, j in enumerate(f):
        M[j, i] = 1
    return M


def multi_word_orbit_tensor(
    trans: Sequence[Sequence[int]], words: Sequence[Sequence[int]]
) -> Dict[str, object]:
    """Compute Delta_A^{(r)}(w_1, ..., w_r) = sum_{x in Q} bigotimes_j e_{x * w_j}.

    Returns joint-fiber frequencies, image sizes, and explicit tensor array (for small n^r).
    """
    n = validate_automaton(trans)
    r = len(words)
    maps = [apply_word(trans, w) for w in words]
    tuples = [tuple(maps[j][x] for j in range(r)) for x in range(n)]
    counts = Counter(tuples)
    tensor = None
    if n ** r <= 50000:
        tensor = np.zeros((n,) * r, dtype=int)
        for tup, c in counts.items():
            tensor[tup] = c
    return {
        "n": n,
        "r": r,
        "joint_frequencies": dict(counts),
        "support_size": len(counts),
        "tensor": tensor,
        "marginal_image_sizes": [len(set(m)) for m in maps],
    }


def diagonal_adelic_fiber_chain(
    trans: Sequence[Sequence[int]], word: Sequence[int], alpha: float = 1.0
) -> Dict[str, object]:
    """Verify the unconditional Diagonal Adelic-Renyi-2 Fiber-Entropy Chain for word w:

        D_arith^{(alpha)}(w) <= (alpha/|Qw|) sum_{q in Qw} log f_q(w)
                             <= alpha log(n/|Qw|)
                             <= alpha (log n - (1/2) H_2(w) - (1/2) log |Qw|).
    """
    n = validate_automaton(trans)
    f = apply_word(trans, word)
    fibers = Counter(f)
    m = len(fibers)  # |Qw|
    freqs = list(fibers.values())

    # Collect all primes dividing any fiber size f_q(w)
    primes = sorted({p for fq in freqs for p in factorint(fq).keys()})
    d_arith = 0.0
    for p in primes:
        padic_sum = 0.0
        for fq in freqs:
            # v_p(fq):
            v = 0
            tmp = fq
            while tmp % p == 0:
                v += 1
                tmp //= p
            padic_sum += p ** (-alpha * v)
        d_arith += math.log(m / padic_sum)

    h_geom = (alpha / m) * sum(math.log(fq) for fq in freqs)
    am_gm_bound = alpha * math.log(n / m)
    sum_sq = sum(fq * fq for fq in freqs)
    h2 = -math.log(sum_sq / (n * n))
    renyi2_bound = alpha * (math.log(n) - 0.5 * h2 - 0.5 * math.log(m))

    eps = 1e-12
    chain_ok = (
        d_arith <= h_geom + eps
        and h_geom <= am_gm_bound + eps
        and am_gm_bound <= renyi2_bound + eps
    )
    return {
        "n": n,
        "image_size": m,
        "fibers": freqs,
        "alpha": alpha,
        "D_arith": d_arith,
        "alpha_h_geom": h_geom,
        "alpha_log_n_over_m": am_gm_bound,
        "renyi2_upper": renyi2_bound,
        "H2": h2,
        "chain_ok": chain_ok,
    }


def bipartite_fiber_intersection_analysis(
    trans: Sequence[Sequence[int]],
    u: Sequence[int],
    v: Sequence[int],
    primes: Sequence[int] = (2, 3, 5),
) -> Dict[str, object]:
    """Analyze the 2-word bipartite fiber-intersection matrix T = M_u M_v^T = Delta_A^{(2)}(u, v).

    Computes rank over Q and F_p (detecting modular rank drops), Smith Normal Form,
    Frobenius norm, joint Renyi-2 entropy, and verifies the sharpened Matrix Adelic Comparison.
    """
    n = validate_automaton(trans)
    Mu = word_matrix(trans, u)
    Mv = word_matrix(trans, v)
    T = Mu @ Mv.T  # T[i, j] = |u^{-1}(i) cap v^{-1}(j)|
    rows_list = T.tolist()
    rk_Q = _exact_rank_Q(rows_list)
    rk_Fp = {p: _exact_rank_Fp(rows_list, p) for p in primes}
    rank_drop_primes = [p for p in primes if rk_Fp[p] < rk_Q]

    S, _, _ = smith_normal_decomp(Matrix(rows_list))
    smith = [abs(int(S[i, i])) for i in range(min(S.rows, S.cols)) if int(S[i, i]) != 0]
    frob = float(np.linalg.norm(T, "fro"))
    h2_joint = -math.log((frob * frob) / (n * n))

    # Verify sharpened Matrix Adelic Inequality at lambda = 1:
    # sum_p log(q / sum_j |d_j|_p) <= log ||T||_F - (1/2) log q
    all_primes = sorted({p for d in smith for p in factorint(d).keys()})
    adelic_lhs = 0.0
    for p in all_primes:
        s_p = 0.0
        for d in smith:
            vp = 0
            tmp = d
            while tmp % p == 0:
                vp += 1
                tmp //= p
            s_p += p ** (-vp)
        adelic_lhs += math.log(rk_Q / s_p)
    sharpened_rhs = math.log(frob) - 0.5 * math.log(rk_Q)

    return {
        "n": n,
        "matrix": rows_list,
        "rank_Q": rk_Q,
        "rank_Fp": rk_Fp,
        "rank_drop_primes": rank_drop_primes,
        "smith_factors": smith,
        "frob_norm": frob,
        "H2_joint": h2_joint,
        "adelic_lhs_lam1": adelic_lhs,
        "sharpened_rhs_lam1": sharpened_rhs,
        "sharpened_adelic_ok": adelic_lhs <= sharpened_rhs + 1e-12,
    }


def find_modular_rank_drop_word_pair(
    trans: Sequence[Sequence[int]], max_len: int = 4, primes: Sequence[int] = (2, 3, 5)
) -> Optional[Dict[str, object]]:
    """Search short words |u|, |v| <= max_len for rank_{F_p}(M_u M_v^T) < rank_Q(M_u M_v^T)."""
    k = len(trans)
    words: List[Tuple[int, ...]] = [()]
    for length in range(1, max_len + 1):
        prev = [w for w in words if len(w) == length - 1]
        for w in prev:
            for a in range(k):
                words.append(w + (a,))

    # Deduplicate by state-map tuple to prune search cleanly
    map_to_word: Dict[Tuple[int, ...], Tuple[int, ...]] = {}
    for w in words:
        mp = tuple(apply_word(trans, w))
        if mp not in map_to_word:
            map_to_word[mp] = w
    uniq_words = list(map_to_word.values())
    for u in uniq_words:
        for v in uniq_words:
            res = bipartite_fiber_intersection_analysis(trans, u, v, primes=primes)
            if res["rank_drop_primes"]:
                res["word_u"] = list(u)
                res["word_v"] = list(v)
                return res
    return None


def _shannon_and_renyi2_from_counts(counts: Counter, n: int) -> Tuple[float, float]:
    h1 = -sum((c / n) * math.log(c / n) for c in counts.values())
    h2 = -math.log(sum((c / n) ** 2 for c in counts.values()))
    return h1, h2


def multi_word_entropic_price(
    trans: Sequence[Sequence[int]], words: Sequence[Sequence[int]]
) -> Dict[str, object]:
    """Compute joint Shannon/Renyi-2 entropies and verify Shearer / half-perimeter inequalities."""
    n = validate_automaton(trans)
    r = len(words)
    maps = [apply_word(trans, w) for w in words]
    full_counts = Counter(tuple(maps[j][x] for j in range(r)) for x in range(n))
    h1_full, h2_full = _shannon_and_renyi2_from_counts(full_counts, n)

    marginals_h1: Dict[Tuple[int, ...], float] = {}
    marginals_h2: Dict[Tuple[int, ...], float] = {}
    for sz in range(1, r + 1):
        for sub in combinations(range(r), sz):
            cnt = Counter(tuple(maps[j][x] for j in sub) for x in range(n))
            h1_s, h2_s = _shannon_and_renyi2_from_counts(cnt, n)
            marginals_h1[sub] = h1_s
            marginals_h2[sub] = h2_s

    shearer_3site_ok: Optional[bool] = None
    shearer_3site_excess: Optional[float] = None
    if r == 3:
        pair_half = 0.5 * (
            marginals_h1[(0, 1)] + marginals_h1[(0, 2)] + marginals_h1[(1, 2)]
        )
        shearer_3site_excess = pair_half - h1_full
        shearer_3site_ok = shearer_3site_excess >= -1e-12

    return {
        "n": n,
        "r": r,
        "H1_joint": h1_full,
        "H2_joint": h2_full,
        "marginals_H1": {str(k): v for k, v in marginals_h1.items()},
        "marginals_H2": {str(k): v for k, v in marginals_h2.items()},
        "shearer_3site_ok": shearer_3site_ok,
        "shearer_3site_excess": shearer_3site_excess,
    }
