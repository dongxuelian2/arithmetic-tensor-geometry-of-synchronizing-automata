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


def strongly_connected_components(trans: Sequence[Sequence[int]]) -> List[List[int]]:
    """Return strongly connected components of the underlying digraph in topological order."""
    n = validate_automaton(trans)
    adj: List[List[int]] = [list(dict.fromkeys(row[i] for row in trans)) for i in range(n)]
    index_counter = 0
    indices = [-1] * n
    lowlink = [0] * n
    stack: List[int] = []
    on_stack = [False] * n
    sccs: List[List[int]] = []

    def strongconnect(v: int) -> None:
        nonlocal index_counter
        indices[v] = index_counter
        lowlink[v] = index_counter
        index_counter += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif on_stack[w]:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            comp: List[int] = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(sorted(comp))

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)
    # Tarjan produces reverse topological order; reverse so sinks appear last
    sccs.reverse()
    return sccs


def is_strongly_connected(trans: Sequence[Sequence[int]]) -> bool:
    """Return True iff the automaton digraph is strongly connected."""
    return len(strongly_connected_components(trans)) == 1


def sink_scc(trans: Sequence[Sequence[int]]) -> Optional[List[int]]:
    """Return the unique sink strongly connected component if one exists, else None."""
    n = validate_automaton(trans)
    sccs = strongly_connected_components(trans)
    comp_of = [0] * n
    for cid, comp in enumerate(sccs):
        for v in comp:
            comp_of[v] = cid
    sinks: List[List[int]] = []
    for cid, comp in enumerate(sccs):
        is_sink = True
        for v in comp:
            for row in trans:
                if comp_of[row[v]] != cid:
                    is_sink = False
                    break
            if not is_sink:
                break
        if is_sink:
            sinks.append(comp)
    if len(sinks) == 1:
        return sinks[0]
    return None


def congruence_generated(
    trans: Sequence[Sequence[int]], pairs: Sequence[Tuple[int, int]]
) -> List[Tuple[int, ...]]:
    """Compute the smallest automaton congruence containing the given state pairs."""
    n = validate_automaton(trans)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> bool:
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rx < ry:
            parent[ry] = rx
        else:
            parent[rx] = ry
        return True

    work = deque()
    for u, v in pairs:
        if union(u, v):
            work.append((u, v))
    while work:
        u, v = work.popleft()
        for row in trans:
            nu, nv = row[u], row[v]
            if union(nu, nv):
                work.append((nu, nv))

    groups: Dict[int, List[int]] = {}
    for q in range(n):
        groups.setdefault(find(q), []).append(q)
    return [tuple(g) for g in sorted(groups.values())]


def quotient_automaton(
    trans: Sequence[Sequence[int]], classes: Sequence[Sequence[int]]
) -> TransitionTable:
    """Build the quotient DFA A/sigma given a congruence partition of Q."""
    n = validate_automaton(trans)
    class_of = [-1] * n
    for cid, cls in enumerate(classes):
        for q in cls:
            if class_of[q] != -1:
                raise ValueError("Classes must form a partition of Q.")
            class_of[q] = cid
    if any(c == -1 for c in class_of):
        raise ValueError("Classes must cover all states of Q.")
    quot: TransitionTable = []
    for row in trans:
        qrow = []
        for cls in classes:
            rep = cls[0]
            target_cid = class_of[row[rep]]
            for q in cls[1:]:
                if class_of[row[q]] != target_cid:
                    raise ValueError("Partition is not a congruence for all letters.")
            qrow.append(target_cid)
        quot.append(qrow)
    return quot


def corank_profile(trans: Sequence[Sequence[int]], max_len: int) -> List[int]:
    """Compute D(L) = max_{|w| <= L} (n - |Qw|) for 0 <= L <= max_len via subset BFS."""
    n = validate_automaton(trans)
    full = (1 << n) - 1
    seen = {full}
    frontier = [full]
    best = 0
    profile = [0]
    for _ in range(1, max_len + 1):
        nf: List[int] = []
        for mask in frontier:
            for row in trans:
                nmask = 0
                x = mask
                while x:
                    lsb = x & -x
                    i = lsb.bit_length() - 1
                    nmask |= 1 << row[i]
                    x ^= lsb
                if nmask not in seen:
                    seen.add(nmask)
                    nf.append(nmask)
                    corank = n - nmask.bit_count()
                    if corank > best:
                        best = corank
        frontier = nf
        profile.append(best)
    return profile


def pure_compression_length(trans: Sequence[Sequence[int]], subset_mask: int) -> Optional[int]:
    """Compute c(S) = min{|w| : |Sw| < |S|} via BFS on reachable subsets from S."""
    n = validate_automaton(trans)
    s_size = subset_mask.bit_count()
    if s_size <= 1:
        return 0
    queue = deque([(subset_mask, 0)])
    seen = {subset_mask}
    while queue:
        mask, dist = queue.popleft()
        if mask.bit_count() < s_size:
            return dist
        for row in trans:
            nmask = 0
            x = mask
            while x:
                lsb = x & -x
                i = lsb.bit_length() - 1
                nmask |= 1 << row[i]
                x ^= lsb
            if nmask not in seen:
                seen.add(nmask)
                queue.append((nmask, dist + 1))
    return None


def avoid_or_compress_length(
    trans: Sequence[Sequence[int]], subset_mask: int, protected_mask: int
) -> Optional[int]:
    """Compute ac(S, A) = min{|w| : |Sw| < |S| or A not subseteq Sw}."""
    n = validate_automaton(trans)
    s_size = subset_mask.bit_count()
    if (subset_mask & protected_mask) != protected_mask:
        return 0
    if s_size <= 1:
        return 0
    queue = deque([(subset_mask, 0)])
    seen = {subset_mask}
    while queue:
        mask, dist = queue.popleft()
        if mask.bit_count() < s_size or (mask & protected_mask) != protected_mask:
            return dist
        for row in trans:
            nmask = 0
            x = mask
            while x:
                lsb = x & -x
                i = lsb.bit_length() - 1
                nmask |= 1 << row[i]
                x ^= lsb
            if nmask not in seen:
                seen.add(nmask)
                queue.append((nmask, dist + 1))
    return None


def compress_with_another(trans: Sequence[Sequence[int]], state: int) -> Optional[int]:
    """Compute mu(q) = min{|w| : qw = rw for some r != q}."""
    n = validate_automaton(trans)
    if not (0 <= state < n):
        raise ValueError("State out of range.")
    dists = pair_distances(trans)
    vals = [
        dists[(min(state, r), max(state, r))]
        for r in range(n)
        if r != state and dists[(min(state, r), max(state, r))] is not None
    ]
    return min(vals) if vals else None


def short_pair_graph(trans: Sequence[Sequence[int]], h: int) -> List[Tuple[int, int]]:
    """Return sorted list of unordered pairs {u < v} mergeable in <= h letters (edges of P_h)."""
    dists = pair_distances(trans)
    return sorted(p for p, d in dists.items() if d is not None and d <= h)
