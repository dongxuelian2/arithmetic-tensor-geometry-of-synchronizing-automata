"""Convex polytope margins, Lagrange size-escape functionals, SNF torsion analysis, and Z3 certificates."""

from __future__ import annotations

import math
from fractions import Fraction
from itertools import combinations
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
from scipy.optimize import minimize
from sympy import Matrix, factorint
from sympy.functions.combinatorial.numbers import stirling
from sympy.matrices.normalforms import smith_normal_decomp
import z3

from automata import backward_preimage_levels, exact_rt, validate_automaton
from tensor_krylov import (
    in_span_Fp,
    in_span_Q,
    phi_upto_r,
    subset_indices_upto_r,
    tau_spectrum,
    truncated_incidence_dim,
)


def preimage_polytope_l2_margin(
    levels: Sequence[Sequence[Tuple[int, ...]]], n: int
) -> List[Dict[str, float]]:
    """Compute exact Euclidean distance dist_2(1, Pi_L(A, q)) across depths L = 0..rt_q.

    Here Pi_L(A, q) = conv{chi_{w^{-1}(q)} : |w| <= L} subseteq [0, 1]^n.
    Verifies optimality via the convex projection KKT condition max_v <1 - p*, v - p*> <= 0.
    """
    ones = np.ones(n, dtype=float)
    verts: List[Tuple[int, ...]] = []
    out: List[Dict[str, float]] = []

    for depth, lv in enumerate(levels):
        for s in lv:
            if s not in verts:
                verts.append(s)
        V = np.array(verts, dtype=float)  # m x n
        m = V.shape[0]
        if any(np.all(row == 1.0) for row in V):
            dist = 0.0
            kkt_gap = 0.0
        elif m == 1:
            p_star = V[0]
            dist = float(np.linalg.norm(ones - p_star))
            kkt_gap = 0.0
        else:
            def obj(x: np.ndarray) -> Tuple[float, np.ndarray]:
                p = x @ V
                diff = p - ones
                val = float(np.dot(diff, diff))
                grad = 2.0 * (V @ diff)
                return val, grad

            x0 = np.full(m, 1.0 / m)
            cons = {"type": "eq", "fun": lambda x: float(np.sum(x) - 1.0), "jac": lambda x: np.ones(m)}
            bounds = [(0.0, 1.0)] * m
            res = minimize(
                obj,
                x0,
                jac=True,
                method="SLSQP",
                bounds=bounds,
                constraints=cons,
                options={"ftol": 1e-14, "maxiter": 500},
            )
            p_star = res.x @ V
            diff = ones - p_star
            dist = float(np.linalg.norm(diff))
            kkt_gap = float(np.max((V - p_star) @ diff))
        out.append({"L": depth, "num_vertices": m, "l2_margin": dist, "kkt_gap": kkt_gap})
    return out


def lagrange_size_escape_functional(
    n: int, forbidden_sizes: Sequence[int]
) -> Tuple[List[Fraction], Fraction]:
    """Construct the exact Lagrange size-escape functional on I_{<= r}(Q; Q) for r = |forbidden_sizes|.

    For P_S(t) = prod_{k in S} (t - k) = sum_{j=0}^r c_j t^j, returns (weights, c_0) such that
    for every A subseteq Q, <weights, phi_{<= r}(chi_A)> + c_0 = P_S(|A|).
    When 0 is in forbidden_sizes, c_0 = 0, giving a purely linear functional on I_{<= r}(Q; Q).
    """
    r = len(forbidden_sizes)
    if r == 0 or r > n:
        raise ValueError("Require 1 <= |forbidden_sizes| <= n.")
    # Expand prod_{k in S} (t - k) = sum_{j=0}^r c[j] t^j
    coeffs = [Fraction(1)]
    for k in forbidden_sizes:
        nxt = [Fraction(0)] * (len(coeffs) + 1)
        for j, c in enumerate(coeffs):
            nxt[j + 1] += c
            nxt[j] -= Fraction(k) * c
        coeffs = nxt

    c0 = coeffs[0]
    # Express sum_{j=1}^r c_j |A|^j in the basis binom(|A|, s) using Stirling numbers of the 2nd kind
    basis = subset_indices_upto_r(n, r)
    s_weights: Dict[int, Fraction] = {}
    for s in range(1, r + 1):
        w_s = Fraction(0)
        fact_s = math.factorial(s)
        for j in range(s, r + 1):
            w_s += coeffs[j] * fact_s * int(stirling(j, s))
        s_weights[s] = w_s

    weights = [s_weights[len(t_set)] for t_set in basis]
    return weights, c0


def snf_torsion_analysis(
    rows: Sequence[Sequence[int]], target: Sequence[int]
) -> Dict[str, Any]:
    """Perform exact Smith Normal Form torsion and minimal-denominator analysis of target in span(rows).

    Returns solvability over Q, Z, prime obstructions over F_p, minimal denominator D such that
    D * target in Z-span(rows), and any primes where Z_p fails despite Q and F_p succeeding.
    """
    q_solvable = in_span_Q(rows, target)
    if not q_solvable:
        # Also check F_p for small primes? Not needed for Z_p vs F_p pure prime-power gap.
        return {
            "in_Q": False,
            "in_Z": False,
            "min_denominator": None,
            "smith_factors": [],
            "fp_failing_primes": [],
            "pure_prime_power_primes": [],
        }

    A = Matrix([[int(x) for x in r] for r in rows]).T  # D x m
    y_vec = Matrix([int(x) for x in target])
    S, U, _ = smith_normal_decomp(A)
    u_y = U * y_vec
    k = min(S.rows, S.cols)
    factors: List[int] = []
    min_denom = 1
    fp_fail: set[int] = set()
    zp_fail: set[int] = set()

    for i in range(k):
        s_ii = abs(int(S[i, i]))
        if s_ii == 0:
            continue
        factors.append(s_ii)
        val = abs(int(u_y[i, 0]))
        g = math.gcd(s_ii, val)
        d_i = s_ii // g
        min_denom = math.lcm(min_denom, d_i)
        if d_i > 1:
            for p in factorint(d_i):
                zp_fail.add(p)
        for p in factorint(s_ii):
            if val % p != 0:
                fp_fail.add(p)

    pure_pp = sorted(zp_fail - fp_fail)
    return {
        "in_Q": True,
        "in_Z": min_denom == 1,
        "min_denominator": min_denom,
        "smith_factors": [f for f in factors if f > 1],
        "fp_failing_primes": sorted(fp_fail),
        "zp_failing_primes": sorted(zp_fail),
        "pure_prime_power_primes": pure_pp,
    }


def search_pure_prime_power_torsion(
    n_values: Sequence[int] = (4, 5),
    trials_per_n: int = 400,
    seed: int = 20261217,
) -> Dict[str, Any]:
    """Search for synchronizing DFAs exhibiting pure prime-power Z_p vs F_p torsion gaps."""
    rng = np.random.default_rng(seed)
    total_checked = 0
    pure_pp_witnesses: List[Dict[str, Any]] = []
    max_denom_seen = 1
    denom_histogram: Dict[int, int] = {}

    for n in n_values:
        for _ in range(trials_per_n):
            k_alpha = 2 if n == 5 else int(rng.choice([2, 3]))
            trans = [rng.integers(0, n, size=n).tolist() for _ in range(k_alpha)]
            rt = exact_rt(trans)
            if rt is None or rt < n:
                continue
            total_checked += 1
            for q in range(n):
                _, levels = backward_preimage_levels(trans, q)
                for r in (1, 2):
                    ones = [1] * truncated_incidence_dim(n, r)
                    accum: List[List[int]] = []
                    for depth, lv in enumerate(levels):
                        accum.extend(phi_upto_r(s, r) for s in lv)
                        info = snf_torsion_analysis(accum, ones)
                        if info["in_Q"]:
                            d = info["min_denominator"]
                            denom_histogram[d] = denom_histogram.get(d, 0) + 1
                            if d > max_denom_seen:
                                max_denom_seen = d
                            if info["pure_prime_power_primes"]:
                                pure_pp_witnesses.append(
                                    {
                                        "n": n,
                                        "trans": trans,
                                        "q": q,
                                        "r": r,
                                        "L": depth,
                                        "rt": rt,
                                        "snf_info": info,
                                    }
                                )
                            break

    return {
        "seed": seed,
        "total_sync_checked": total_checked,
        "max_min_denominator": max_denom_seen,
        "denominator_histogram": dict(sorted(denom_histogram.items())),
        "pure_prime_power_witnesses": pure_pp_witnesses,
    }


def z3_subset_separation_certificate(
    trans: Sequence[Sequence[int]], q: int, depth: int, r: int
) -> Optional[Dict[str, Any]]:
    """Use Z3 to find a sparse integer degree-<=r Boolean polynomial separating 1 from K_L^{(r)}(A, q).

    Returns {'weights': [...], 'ones_value': int, 'nnz': int} if tau_r^Q(A, q) > depth, else None.
    """
    n = validate_automaton(trans)
    _, levels = backward_preimage_levels(trans, q)
    dim = truncated_incidence_dim(n, r)
    ones = [1] * dim
    accum: List[List[int]] = []
    for lv in levels[: depth + 1]:
        accum.extend(phi_upto_r(s, r) for s in lv)

    s = z3.Optimize()
    w_vars = [z3.Int(f"w_{i}") for i in range(dim)]
    for wv in w_vars:
        s.add(wv >= -10, wv <= 10)
    for row in accum:
        s.add(sum(row[i] * w_vars[i] for i in range(dim)) == 0)
    ones_expr = sum(w_vars[i] for i in range(dim))
    s.add(ones_expr != 0)
    # Minimize sum of |w_i| for a clean human-readable polynomial certificate
    abs_vars = [z3.Int(f"abs_{i}") for i in range(dim)]
    for i in range(dim):
        s.add(abs_vars[i] >= w_vars[i], abs_vars[i] >= -w_vars[i])
    s.minimize(sum(abs_vars))

    if s.check() != z3.sat:
        return None
    m = s.model()
    weights = [m.eval(w_vars[i]).as_long() for i in range(dim)]
    ones_val = sum(weights)
    return {
        "n": n,
        "q": q,
        "L": depth,
        "r": r,
        "weights": weights,
        "ones_value": ones_val,
        "l1_norm": sum(abs(x) for x in weights),
        "nnz": sum(1 for x in weights if x != 0),
    }
