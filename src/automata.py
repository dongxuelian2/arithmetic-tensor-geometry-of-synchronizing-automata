"""Automata constructions, exact synchronization algorithms, and benchmark families."""

from __future__ import annotations

from collections import deque
from itertools import combinations, permutations, product
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np


TransitionTable = List[List[int]]


def validate_automaton(trans: Sequence[Sequence[int]]) -> int:
    """Validate a complete DFA transition table and return the number of states."""
    if not trans:
        raise ValueError("Alphabet must be nonempty.")
    n = len(trans[0])
    if n < 1:
        raise ValueError("State set must be nonempty.")
    for a_idx, row in enumerate(trans):
        if len(row) != n:
            raise ValueError(f"Letter {a_idx} has length {len(row)}, expected {n}.")
        for q, target in enumerate(row):
            if not (0 <= target < n):
                raise ValueError(f"Invalid target {target} at letter {a_idx}, state {q}.")
    return n


def transition_matrices(trans: Sequence[Sequence[int]]) -> List[np.ndarray]:
    """Return {0,1} column-stochastic transition matrices M_a with M_a e_i = e_{delta(i, a)}."""
    n = validate_automaton(trans)
    mats: List[np.ndarray] = []
    for row in trans:
        M = np.zeros((n, n), dtype=int)
        for i, j in enumerate(row):
            M[j, i] = 1
        mats.append(M)
    return mats


def cerny(n: int) -> TransitionTable:
    """Return the n-state Cerny automaton C_n with reset threshold (n - 1)^2.

    Conventions (0-indexed states 0, ..., n - 1):
    - Letter 0 (a): n - 1 -> 0, and i -> i for 0 <= i < n - 1.
    - Letter 1 (b): i -> (i + 1) mod n.
    """
    if n < 2:
        raise ValueError("Cerny automaton requires n >= 2.")
    a = [0 if i == n - 1 else i for i in range(n)]
    b = [(i + 1) % n for i in range(n)]
    return [a, b]


def cpr4() -> TransitionTable:
    """Return the non-Cerny 4-state binary extremal automaton (rt = 9).

    Up to state relabeling and letter swap, there are exactly two isomorphism
    classes of 4-state binary DFAs with reset threshold 9: C_4 and this
    automaton (Cerny-Piricka-Rozenauerova 1971 / Trahtman classification).
    Letter 0: [0, 2, 1, 1] (a non-permutation with rank 3)
    Letter 1: [3, 1, 0, 2] (a 3-cycle (0 -> 3 -> 2 -> 0) fixing 1).
    """
    return [[0, 2, 1, 1], [3, 1, 0, 2]]


def kari6() -> TransitionTable:
    """Return Kari's 6-state extreme automaton (2001) with reset threshold 25.

    States {0, ..., 5}:
    - Letter 0: (0 -> 1 -> 2 -> 0)(3 -> 5 -> 4 -> 3)
    - Letter 1: [0, 1, 3, 2, 2, 5]
    """
    return [[1, 2, 0, 5, 3, 4], [0, 1, 3, 2, 2, 5]]


def exact_rt(trans: Sequence[Sequence[int]]) -> Optional[int]:
    """Compute the exact reset threshold by BFS on the nonempty subset automaton."""
    n = validate_automaton(trans)
    full = (1 << n) - 1
    if n == 1:
        return 0
    queue = deque([(full, 0)])
    seen = {full}
    while queue:
        state_mask, dist = queue.popleft()
        if state_mask & (state_mask - 1) == 0:
            return dist
        for row in trans:
            next_mask = 0
            x = state_mask
            while x:
                lsb = x & -x
                i = lsb.bit_length() - 1
                next_mask |= 1 << row[i]
                x ^= lsb
            if next_mask not in seen:
                seen.add(next_mask)
                queue.append((next_mask, dist + 1))
    return None


def backward_preimage_levels(
    trans: Sequence[Sequence[int]], target_state: int
) -> Tuple[Optional[int], List[List[Tuple[int, ...]]]]:
    """Run backward preimage BFS from {target_state} to Q.

    Returns (rt_q, levels), where levels[d] lists distinct characteristic
    vectors (as 0/1 tuples) of preimages w^{-1}({target_state}) first reached at
    shortest length d <= rt_q (or all reachable preimages if Q is unreachable).
    """
    n = validate_automaton(trans)
    if not (0 <= target_state < n):
        raise ValueError(f"target_state {target_state} out of range for n={n}.")
    preimages: List[List[int]] = []
    for row in trans:
        masks = [0] * n
        for i, j in enumerate(row):
            masks[j] |= 1 << i
        preimages.append(masks)

    init_mask = 1 << target_state
    full_mask = (1 << n) - 1
    seen = {init_mask: 0}
    frontier = [init_mask]
    levels_masks: List[List[int]] = [[init_mask]]
    rt_q: Optional[int] = 0 if n == 1 else None
    depth = 0
    while frontier and rt_q is None:
        depth += 1
        next_frontier: List[int] = []
        for mask in frontier:
            for p_masks in preimages:
                nmask = 0
                x = mask
                while x:
                    lsb = x & -x
                    q = lsb.bit_length() - 1
                    nmask |= p_masks[q]
                    x ^= lsb
                if nmask not in seen:
                    seen[nmask] = depth
                    next_frontier.append(nmask)
                    if nmask == full_mask and rt_q is None:
                        rt_q = depth
        if next_frontier:
            levels_masks.append(next_frontier)
        frontier = next_frontier

    levels_tuples: List[List[Tuple[int, ...]]] = []
    for lv in levels_masks:
        levels_tuples.append(
            [tuple((m >> i) & 1 for i in range(n)) for m in lv]
        )
    return rt_q, levels_tuples


def exact_rt_by_state(trans: Sequence[Sequence[int]]) -> List[Optional[int]]:
    """Return [rt_q for q in range(n)], where rt_q is min |w| with Qw = {q}."""
    n = validate_automaton(trans)
    return [backward_preimage_levels(trans, q)[0] for q in range(n)]


def pair_distances(trans: Sequence[Sequence[int]]) -> Dict[Tuple[int, int], Optional[int]]:
    """Compute shortest merging word length for every unordered pair {u, v}."""
    n = validate_automaton(trans)
    pairs = list(combinations(range(n), 2))
    rev_adj: Dict[Tuple[int, int], List[Tuple[int, int]]] = {p: [] for p in pairs}
    merging: List[Tuple[int, int]] = []
    for u, v in pairs:
        merges_directly = False
        for row in trans:
            nu, nv = row[u], row[v]
            if nu == nv:
                merges_directly = True
            else:
                npair = (nu, nv) if nu < nv else (nv, nu)
                rev_adj[npair].append((u, v))
        if merges_directly:
            merging.append((u, v))

    dist: Dict[Tuple[int, int], Optional[int]] = {p: None for p in pairs}
    queue = deque()
    for p in merging:
        dist[p] = 1
        queue.append(p)
    while queue:
        cur = queue.popleft()
        d = dist[cur]
        assert d is not None
        for prev_p in rev_adj[cur]:
            if dist[prev_p] is None:
                dist[prev_p] = d + 1
                queue.append(prev_p)
    return dist


def canonical_binary_form(trans: Sequence[Sequence[int]]) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Return canonical representation of a 2-letter DFA up to state relabeling and letter swap."""
    n = validate_automaton(trans)
    if len(trans) != 2:
        raise ValueError("canonical_binary_form expects a 2-letter alphabet.")
    best: Optional[Tuple[Tuple[int, ...], Tuple[int, ...]]] = None
    for perm in permutations(range(n)):
        inv = [0] * n
        for i, p in enumerate(perm):
            inv[p] = i
        t0 = tuple(perm[trans[0][inv[i]]] for i in range(n))
        t1 = tuple(perm[trans[1][inv[i]]] for i in range(n))
        cand = min((t0, t1), (t1, t0))
        if best is None or cand < best:
            best = cand
    assert best is not None
    return best


def enumerate_canonical_binary_sync(n: int) -> List[Tuple[TransitionTable, int]]:
    """Exhaustively enumerate all isomorphism classes of synchronizing binary DFAs on n states.

    Intended for small n (e.g. n = 2, 3).
    """
    if n > 3:
        raise ValueError("Exhaustive enumeration is intended only for n <= 3.")
    seen = set()
    results: List[Tuple[TransitionTable, int]] = []
    all_funcs = list(product(range(n), repeat=n))
    for a in all_funcs:
        if len(set(a)) == n:
            # At least one letter must be non-bijective; we only skip when a is bijective
            # if we ensure b is non-bijective, or just check both.
            pass
        for b in all_funcs:
            if len(set(a)) == n and len(set(b)) == n:
                continue
            rt = exact_rt([a, b])
            if rt is not None:
                c = canonical_binary_form([a, b])
                if c not in seen:
                    seen.add(c)
                    results.append(([list(c[0]), list(c[1])], rt))
    return results
