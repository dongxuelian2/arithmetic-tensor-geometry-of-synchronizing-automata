"""Curated cross-theory database of extremal, slowly synchronizing, and torsion automata."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

from automata import (
    TransitionTable,
    cerny,
    cpr4,
    kari6,
    validate_automaton,
)


def cerny_partner_n3() -> TransitionTable:
    """Second isomorphism class of binary synchronizing DFAs on n=3 with rt=4."""
    return [[1, 0, 0], [2, 0, 1]]


def agv_wielandt(n: int) -> TransitionTable:
    """Ananichev-Gusev-Volkov Wielandt-type binary DFA W_n (n >= 3) with rt = n^2 - 3n + 3."""
    if n < 3:
        raise ValueError("AGV Wielandt family requires n >= 3.")
    a = [(i + 1) if i < n - 1 else 1 for i in range(n)]
    b = [(i + 1) % n for i in range(n)]
    return [a, b]


def two_block(p: int, t: int, r: int = 1) -> Dict[str, Any]:
    """Uniform binary two-block family attaining ac(S, A) = min(n - r, 3t + 2) = min(q, 3m - 1)."""
    if t < 2 or not (1 <= r <= p - 3):
        raise ValueError("Require t >= 2 and 1 <= r <= p - 3.")
    n = p + 2 * t + 1
    s = p + t
    m = t + 1
    a = list(range(n))
    a[p - 2], a[p - 1] = p - 1, p - 2
    u_block = list(range(p, n))
    for q_state, nxt in zip(u_block, u_block[1:] + u_block[:1]):
        a[q_state] = nxt
    b = list(range(n))
    b[0] = p + t
    for q_state in range(1, p):
        b[q_state] = q_state - 1
    for j in range(2 * t):
        b[p + j] = p - 1 if j in (t - 1, 2 * t - 1) else p + j + 1
    s_mask = sum(1 << i for i in range(s))
    a_mask = sum(1 << i for i in range(r))
    return {
        "name": f"TwoBlock(p={p},t={t},r={r})",
        "trans": [a, b],
        "n": n,
        "s": s,
        "r": r,
        "m": m,
        "q": n - r,
        "S_mask": s_mask,
        "A_mask": a_mask,
        "expected_ac": min(n - r, 3 * t + 2),
    }


def full_cycle_sharp(n: int, m: int, r: int = 1) -> Dict[str, Any]:
    """Binary full-cycle sharp family attaining F_cyc(n, n-m, r) = min(s - r + 1, 2m + 1)."""
    s = n - m
    if m < 1 or n <= 2 * m or not (1 <= r < s):
        raise ValueError("Require m >= 1, n > 2m, 1 <= r < n - m.")
    a = [(i + 1) % n for i in range(n)]
    b = list(range(n))
    b[m - 1] = 2 * m - 1
    c = list(range(n))
    c[n - 2], c[n - 1] = n - 1, n - 2
    d = [c[b[i]] for i in range(n)]  # d = bc (right action)
    s_mask = sum(1 << i for i in range(m, n))
    a_mask = sum(1 << i for i in range(n - r, n))
    return {
        "name": f"FullCycleSharp(n={n},m={m},r={r})",
        "trans": [a, d],
        "n": n,
        "s": s,
        "r": r,
        "m": m,
        "S_mask": s_mask,
        "A_mask": a_mask,
        "expected_ac": min(s - r + 1, 2 * m + 1),
    }


def figure3_dzyga(p: int) -> TransitionTable:
    """Completed Dzyga / Szykula Figure 3 binary family on n = 3p states (p >= 3) with mu(0) = 4p."""
    if p < 3:
        raise ValueError("Figure 3 family requires p >= 3.")
    n = 3 * p
    a, b = list(range(n)), list(range(n))
    for i in range(1, 2 * p):
        a[i] = i + 1 if (i % 2 == 1) else i - 1
    for i in range(2 * p):
        b[i] = i + 1 if (i % 2 == 0) else i - 1
    a[2 * p], a[2 * p + 1], b[2 * p] = 2 * p + 1, 3, 2
    for i in range(2 * p + 2, n - 1, 2):
        a[i], a[i + 1] = i + 1, i
    for i in range(2 * p + 1, n - 1, 2):
        b[i], b[i + 1] = i + 1, i
    return [a, b]


def reducible_e2_ternary(n: int) -> TransitionTable:
    """Reducible E2 ternary family (h = 1, d = n - 2) with rt = n^2 - 5n + 7 for n >= 4."""
    if n < 4:
        raise ValueError("reducible_e2_ternary requires n >= 4.")
    a = [3 if q == 1 else (1 if q == 3 else q) for q in range(n)]
    b = [0, 1, 1, 0] + list(range(4, n))
    cycle = [0] + list(range(4, n)) + [2]
    c = list(range(n))
    for i, q in enumerate(cycle):
        c[q] = cycle[(i + 1) % len(cycle)]
    c[1], c[3] = 0, c[0]
    return [a, b, c]


def reducible_e2_binary(n: int) -> TransitionTable:
    """Reducible E2 binary family (h = 1, d = n - 2) with rt = n^2 - 6n + 11 for n >= 6."""
    if n < 6:
        raise ValueError("reducible_e2_binary requires n >= 6.")
    m = n - 2
    k_row = [(i + 1) % m for i in range(m)] + [1, 0]
    p_row = list(range(n))
    p_row[m - 1], p_row[m] = m, m - 1
    p_row[m - 2] = m + 1
    return [k_row, p_row]


def rystsov_h1_lift(m: int) -> TransitionTable:
    """Rystsov h=1 lift on n = m + 4 states (m >= 2) with quadratic corank prefix."""
    if m < 2:
        raise ValueError("rystsov_h1_lift requires m >= 2.")
    n = m + 4

    def swap(i: int, j: int) -> List[int]:
        row = list(range(n))
        row[i], row[j] = j, i
        return row

    return (
        [
            [1, 2, 3, 0] + list(range(4, n)),
            [1, 0, 3, 2] + list(range(4, n)),
            [0, 0, 4, 4, 1] + list(range(5, n)),
        ]
        + [swap(i, i + 1) for i in range(4, n - 1)]
    )


def short_return_irred(m: int, k: Optional[int] = None) -> TransitionTable:
    """Binary simple irreducible E2 short-return obstruction A_m on n = m + k states."""
    if m < 2:
        raise ValueError("short_return_irred requires m >= 2.")
    if k is None:
        k = m
    n = m + k
    b_set = {0} | set(range(m, n))
    c = [1 if q in b_set else (q + 1) % m for q in range(n)]
    a = list(range(n))
    a[0] = m
    for j in range(k - 1):
        a[m + j] = m + j + 1
    a[n - 1] = 1
    return [c, a]


def doubleton_stable(m: int) -> TransitionTable:
    """Simple binary doubleton-fibre rank-stable family D_m on n = 2m states."""
    if m < 2:
        raise ValueError("doubleton_stable requires m >= 2.")
    n = 2 * m
    u_gen = [x % m for x in range(n)]
    h_gen = [1 if x == n - 1 else x + 1 for x in range(n)]
    return [u_gen, h_gen]


def log_counter(d: int) -> TransitionTable:
    """Binary-counter family on n = 2^d - 1 states (rt = n - 1, all shortest histories rank d)."""
    if d < 2:
        raise ValueError("log_counter requires d >= 2.")
    n = (1 << d) - 1
    rows: TransitionTable = []
    for i in range(1, d):
        s = (1 << i) - 1
        rows.append([s if q == 0 else q for q in range(n)])
        rows.append(
            [s + 1 + q if q < s else (0 if q == s else (q - s - 1 if q <= 2 * s else q)) for q in range(n)]
        )
    return rows


def torsion_deg1_prime(p: int) -> TransitionTable:
    """Strongly connected (p+2)-state DFA exhibiting tau_1^{Q}(0) = 2 < 3 = tau_1^{F_p}(0)."""
    if p < 2:
        raise ValueError("Prime p >= 2 required.")
    l0 = [p + 1] + [0] * p + [p + 1]
    letters = [l0]
    for s in range(1, p + 1):
        row = [0] + [1 + ((i - 1 + s) % (p + 1)) for i in range(1, p + 2)]
        letters.append(row)
    return letters


def torsion_deg2_f2() -> TransitionTable:
    """5-state binary DFA with tau_2^{Q}(1) = 7 < 8 = tau_2^{F_2}(1) = tau_2^{Z}(1)."""
    return [[4, 2, 1, 3, 0], [3, 0, 2, 1, 1]]


def torsion_deg2_f3() -> TransitionTable:
    """5-state binary DFA with tau_2^{Q}(1) = 5 < 6 = tau_2^{F_3}(1) = tau_2^{Z}(1)."""
    return [[0, 2, 1, 1, 0], [2, 4, 3, 0, 1]]


def pure_prime_power_n6() -> TransitionTable:
    """Sharp 6-state strongly connected DFA (rt=4) with global pure prime-power torsion:
    tau_1^{Q} = sup_p tau_1^{F_p} = 1 < 2 = tau_1^{Z_2} = tau_1^{Z} (Thm 16.1).
    """
    rows = [
        [0, 0, 1, 1, 1],
        [1, 1, 0, 0, 1],
        [1, 0, 1, 0, 0],
        [0, 1, 0, 1, 0],
        [1, 0, 0, 1, 0],
    ]
    trans: TransitionTable = []
    for j, r in enumerate(rows):
        row = [0] * 6
        row[0] = (j % 5) + 1
        for i in range(5):
            s = i + 1
            row[s] = 0 if r[i] == 1 else (1 + ((s + j) % 5))
        trans.append(row)
    return trans


def _is_prime(n: int) -> bool:
    """Return True iff integer n >= 2 is prime."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def padic_depth_family(p: int, k: int) -> TransitionTable:
    """Strongly connected synchronizing DFA P_{p,k} on n = 2*p^k + 3 states
    separating Z/p^k Z from Z/p^{k+1} Z globally: tau_1^{Q} = sup_l tau_1^{F_l} = tau_1^{Z/p^k Z} = 1
    while tau_1^{Z/p^{k+1} Z} = tau_1^{Z_p} = tau_1^{Z} = 2 (Thm 16.2).
    """
    if not _is_prime(p) or k < 1:
        raise ValueError("Require prime p >= 2 and depth k >= 1.")
    m = p ** k
    size = 2 * m + 2
    n = size + 1
    # Build M_m = [[C_m, I_{m+1}], [C_m, J_{m+1}]] of dimension size x size
    trans: TransitionTable = []
    for j in range(size):
        row = [0] * n
        row[0] = 1 + (j % size)
        for s in range(1, n):
            r_idx = s - 1
            if j < m + 1:
                in_pre = (r_idx % (m + 1)) != j
            else:
                c_idx = j - (m + 1)
                in_pre = (r_idx == c_idx) if r_idx < m + 1 else True
            row[s] = 0 if in_pre else (1 + ((s + j) % size))
        trans.append(row)
    return trans


def phase_subdivide(trans: Sequence[Sequence[int]], d: int) -> TransitionTable:
    """d-fold phase-subdivision functor A^[d] on Q x Z/dZ (N = n*d states) with phase-breaker a_*.

    For T_p^[d], yields tau_1^{Q}((0,0)) = 2d and tau_1^{F_p}((0,0)) = tau_1^{Z}((0,0)) = 3d (Thm 16.3).
    """
    if d < 1:
        raise ValueError("Require d >= 1.")
    n = validate_automaton(trans)
    if d == 1:
        # Still adjoin breaker if desired, or return original when d == 1
        return [list(r) for r in trans]
    N = n * d

    def idx(q: int, t: int) -> int:
        return q * d + t

    new_trans: TransitionTable = []
    for row in trans:
        nrow = [0] * N
        for q in range(n):
            for t in range(d):
                nrow[idx(q, t)] = idx(q, t + 1) if t < d - 1 else idx(row[q], 0)
        new_trans.append(nrow)
    breaker = new_trans[0][:]
    breaker[idx(0, 0)] = idx(0, 0)
    new_trans.append(breaker)
    return new_trans


def binary_deg1_torsion_n7() -> TransitionTable:
    """Strongly connected 7-state binary DFA (rt = 7) with tau_1^{Q}(0) = 4 < 6 = tau_1^{F_2}(0) = tau_1^{Z}(0)."""
    return [[0, 4, 5, 0, 5, 6, 4], [6, 5, 1, 0, 3, 2, 3]]


def coupled_circulant_rankdrop_n6() -> TransitionTable:
    """Strongly connected 6-state 3-letter DFA (rt = 7) with coupled 2-word rank drop
    rank_{F_2}(M_0 M_1^T) = 2 < 3 = rank_Q(M_0 M_1^T) and SNF = [1, 1, 2] (Thm 15.3).
    """
    return [[0, 0, 2, 2, 4, 4], [4, 0, 0, 2, 2, 4], [1, 2, 3, 4, 5, 2]]


def roman5() -> TransitionTable:
    """5-state 3-letter Roman extremal DFA attaining rt = 16 = (5-1)^2 with sigma_Q = 5."""
    return [[1, 2, 1, 3, 4], [2, 1, 0, 3, 4], [0, 4, 3, 2, 1]]


def global_fp_torsion_Gp(p: int) -> TransitionTable:
    """Strongly connected (p+2)-state synchronizing DFA G_p (rt = 2) with global
    tau_1^{Q} = sup_{l != p} tau_1^{F_l} = 1 < 2 = tau_1^{F_p} = tau_1^{Z} (Thm 21.1(1)).
    """
    if not _is_prime(p):
        raise ValueError("Require prime p >= 2.")
    n = p + 2
    k = p + 1
    trans: TransitionTable = []
    for j in range(k):
        row = [0] * n
        row[0] = j + 1
        for s in range(1, n):
            if s != j + 1:
                row[s] = 0
            elif j == 0:
                row[s] = 1
            else:
                row[s] = 1 + ((j + 1) % k)
        trans.append(row)
    return trans


def global_f7_torsion_n7() -> TransitionTable:
    """7-state 9-letter SC synchronizing DFA A_7 (rt = 2, n = 7 < 9 = |G_7|)
    attaining global tau_1^{Q} = 1 < 2 = tau_1^{F_7} (V49, Thm 21.1(2)).
    """
    M = (1, 2, 3, 4, 5, 6)
    pi = {r: (r % 6) + 1 for r in M}
    specs = [
        ({4, 5, 6}, 2),
        ({1, 2, 4, 6}, 1),
        ({1, 3, 4, 6}, 1),
        ({2, 3, 4, 6}, 2),
        ({1, 2, 5, 6}, 1),
        ({1, 3, 5, 6}, 1),
        ({2, 3, 5, 6}, 2),
        ({1, 2, 3, 4, 5}, 1),
    ]
    trans: TransitionTable = []
    for S, s in specs:
        trans.append([s] + [0 if r in S else pi[r] for r in M])
    trans.append([0] + [pi[r] for r in M])
    return trans


def fano_deletion_minor_n7() -> TransitionTable:
    """7-state 11-letter SC synchronizing DFA realizing the non-Fano deletion minor
    F_7^- -> F_7 at depth 1 (tau_1^{Q}(0) = 1 < 2 = tau_1^{F_2}(0), V76, Thm 21.1(3)).
    """
    n = 7

    def a_sub(S: set[int]) -> List[int]:
        row = [0] * n
        rem_targets = [1, 2, 3, 4, 5, 6]
        idx = 0
        for s in range(n):
            if s not in S:
                row[s] = rem_targets[idx]
                idx += 1
        return row

    sets = [
        {0, 1, 3, 4, 6},
        {0, 2, 3, 5, 6},
        {1, 2, 4, 5},
        {1},
        {2},
        {3},
        {1, 2},
        {1, 3},
        {2, 3},
        {1, 2, 3},
    ]
    trans = [a_sub(S) for S in sets]
    trans.append([0, 2, 3, 4, 5, 6, 1])  # cycle (1 2 3 4 5 6) fixing 0
    return trans


def deg2_pure_pp_n5() -> TransitionTable:
    """Minimal-state (n = 5, k = 13) SC synchronizing DFA (rt = 2) with global
    degree-2 pure 2-power torsion: tau_2^{Q} = sup_p tau_2^{F_p} = 1 < 2 = tau_2^{Z} (Thm 21.2(5)).
    """
    return [
        [0, 2, 0, 4, 1],
        [2, 3, 4, 0, 2],
        [0, 4, 1, 0, 3],
        [4, 0, 0, 3, 4],
        [0, 0, 3, 4, 0],
        [0, 0, 0, 1, 2],
        [3, 4, 1, 2, 0],
        [0, 1, 0, 3, 0],
        [1, 0, 3, 0, 1],
        [2, 0, 4, 1, 0],
        [3, 4, 0, 0, 0],
        [4, 1, 0, 3, 0],
        [1, 0, 0, 0, 0],
    ]


def binary_pure_pp_n8() -> TransitionTable:
    """First strongly connected binary DFA (n = 8, rt = 4) with degree-1 pure 2-power
    torsion at q = 2: tau_1^{Q}(2) = sup_p tau_1^{F_p}(2) = 3 < 4 = tau_1^{Z_2}(2) = tau_1^{Z}(2).
    """
    return [[6, 5, 4, 1, 4, 2, 7, 2], [1, 5, 0, 7, 7, 3, 6, 5]]


def binary_pure_pp_n7() -> TransitionTable:
    """7-state binary synchronizing DFA (rt = 5, non-SC) with degree-1 pure 2-power
    torsion at q = 0: tau_1^{Q}(0) = sup_p tau_1^{F_p}(0) = 3 < 4 = tau_1^{Z_2}(0) = tau_1^{Z}(0).
    """
    return [[2, 2, 5, 6, 6, 1, 1], [6, 0, 0, 3, 1, 5, 2]]


def binary_3way_rankdrop_n6() -> TransitionTable:
    """First binary SC synchronizing DFA (n = 6, rt = 2) with pure 3-way mod-2 rank drop
    on words (0, 01, 0001): SNF(F_1) = [4, 1, 1, 0, 0, 0] while F_2, F_3 & pairwise = [1, 1].
    """
    return [[3, 3, 3, 4, 2, 3], [5, 1, 0, 0, 1, 0]]


def pure_3way_rankdrop_n4() -> TransitionTable:
    """4-state 4-letter SC synchronizing DFA (rt = 2) with pure 3-way mod-2 drop
    on (0, 1, 2): SNF(F_1) = [1, 1, 2] and zero pairwise mod-2 drops (W35).
    """
    return [[0, 0, 1, 2], [0, 0, 0, 1], [0, 0, 1, 0], [1, 2, 3, 0]]


def sc_wielandt_eq_n3() -> TransitionTable:
    """3-state 3-letter SC synchronizing DFA attaining rho(E_2^{signed}) = rho(B_2) = (1+sqrt(17))/6 (W16)."""
    return [[0, 0, 1], [0, 2, 1], [1, 2, 1]]


def sc_s3_wielandt_eq_n4() -> TransitionTable:
    """4-state 5-letter SC synchronizing DFA (rt = 1) attaining exact S_3-isotypic Wielandt
    equality rho(B_3) = rho(E_3^{sgn}) = rho(E_3^{2,1}) = (1+sqrt(17))/10 (V36).
    """
    return [[0, 0, 1, 3], [0, 2, 1, 3], [1, 2, 1, 3], [0, 0, 0, 0], [3, 0, 0, 0]]


def instant_mix_binary_Mn(n: int) -> TransitionTable:
    """Binary SC synchronizing DFA family M_n (n >= 4, rt = 2) achieving simultaneous
    instantaneous mixing rho_mix = 0 and rho_2 = 0 with non-uniform stationary law (V39).
    """
    if n < 4:
        raise ValueError("instant_mix_binary_Mn requires n >= 4.")
    if n == 4:
        return [[0, 2, 0, 2], [1, 3, 1, 3]]
    a = [0, 2, 4, 2] + list(range(5, n)) + [0]
    b = [1, 3, 1, 3] + [1] * (n - 4)
    return [a, b]


def ingleton_violator_n4() -> TransitionTable:
    """4-state 5-letter SC synchronizing DFA (rt = 2) whose 4-word orbit distribution
    (letters 1, 2, 3, 4) violates Ingleton's inequality: Ing = 1.5*log2(3) - 2.5 < 0 (V56).
    """
    return [[1, 2, 3, 0], [0, 1, 1, 1], [0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1]]


def fano_forward_torsion_n7() -> TransitionTable:
    """7-state cyclic Fano-complement permutation realizing forward safe-set mod-2
    torsion at depth t = 6 < h = 7: SNF(phi_{<=2}(R_6)) = [1^6, 2] (V50, Thm 21.4(2)).
    """
    return [[5, 0, 6, 1, 3, 2, 4]]


def exp_spectral_gap_binary(n: int) -> TransitionTable:
    """Binary SC synchronizing family A_m / Ahat_m (n >= 5, rt <= floor((n-1)/2) + 1)
    attaining exponential contraction gap (1 - rho_2)^{-1} >= 2^{floor((n-1)/2)} (W11, Thm 20.4(2)).
    """
    if n < 5:
        raise ValueError("exp_spectral_gap_binary requires n >= 5.")
    if n % 2 == 1:
        m = (n - 1) // 2
        z = 2 * m
        a = [i + 1 for i in range(m - 1)] + [z] + [m + i + 1 for i in range(m - 1)] + [z] + [0]
        b = [0] * m + [m] * (m + 1)
        return [a, b]
    m = (n - 2) // 2
    z = 2 * m
    w = 2 * m + 1
    a = [i + 1 for i in range(m - 1)] + [z] + [m + i + 1 for i in range(m - 1)] + [z, w, w]
    b = [0] * m + [m] * (m + 1) + [0]
    return [a, b]


def get_round4_extended_atlas() -> List[Dict[str, Any]]:
    """Return the Round 4 extended atlas combining Round 3 with all verified Round 4 synchronizing DFAs."""
    entries = get_round3_extended_atlas() + [
        {"name": "Roman5", "trans": roman5(), "family": "Slow-Ternary"},
        {"name": "GlobalFp_p2", "trans": global_fp_torsion_Gp(2), "family": "Global-Torsion"},
        {"name": "GlobalF7_n7", "trans": global_f7_torsion_n7(), "family": "Global-Torsion"},
        {"name": "FanoMinor_n7", "trans": fano_deletion_minor_n7(), "family": "Matroid-Torsion"},
        {"name": "Deg2PurePP_n5", "trans": deg2_pure_pp_n5(), "family": "Pure-PrimePower-Torsion"},
        {"name": "BinaryPurePP_n8", "trans": binary_pure_pp_n8(), "family": "Pure-PrimePower-Torsion"},
        {"name": "BinaryPurePP_n7", "trans": binary_pure_pp_n7(), "family": "Pure-PrimePower-Torsion"},
        {"name": "Binary3WayDrop_n6", "trans": binary_3way_rankdrop_n6(), "family": "MultiSite-ATG"},
        {"name": "Pure3WayDrop_n4", "trans": pure_3way_rankdrop_n4(), "family": "MultiSite-ATG"},
        {"name": "SCWielandtEq_n3", "trans": sc_wielandt_eq_n3(), "family": "Spectral-Extremal"},
        {"name": "SCS3WielandtEq_n4", "trans": sc_s3_wielandt_eq_n4(), "family": "Spectral-Extremal"},
        {"name": "InstantMix_M6", "trans": instant_mix_binary_Mn(6), "family": "Instantaneous-Mixing"},
        {"name": "IngletonViolator_n4", "trans": ingleton_violator_n4(), "family": "Entropic-ATG"},
        {"name": "ExpGapBin_n7", "trans": exp_spectral_gap_binary(7), "family": "Exponential-Gap"},
    ]
    for e in entries:
        n = validate_automaton(e["trans"])
        e["n"] = n
        e["k"] = len(e["trans"])
    return entries


def get_round3_extended_atlas() -> List[Dict[str, Any]]:
    """Return the Round 3 extended atlas adding pure prime-power, binary torsion, and coupled-rank DFAs."""
    entries = get_core_atlas() + [
        {"name": "PurePP_n6", "trans": pure_prime_power_n6(), "family": "Pure-PrimePower-Torsion"},
        {"name": "PadicDepth_2_1", "trans": padic_depth_family(2, 1), "family": "Pure-PrimePower-Torsion"},
        {"name": "PadicDepth_2_2", "trans": padic_depth_family(2, 2), "family": "Pure-PrimePower-Torsion"},
        {"name": "BinaryTorsion_n7", "trans": binary_deg1_torsion_n7(), "family": "Arithmetic-Torsion"},
        {"name": "CoupledRankDrop_n6", "trans": coupled_circulant_rankdrop_n6(), "family": "Bipartite-ATG"},
    ]
    for e in entries:
        n = validate_automaton(e["trans"])
        e["n"] = n
        e["k"] = len(e["trans"])
    return entries


def get_core_atlas() -> List[Dict[str, Any]]:
    """Return a standardized list of benchmark automata spanning Cerny, slow, E2, and torsion families."""
    entries: List[Dict[str, Any]] = [
        {"name": "Cerny_3", "trans": cerny(3), "family": "Cerny"},
        {"name": "CernyPartner_3", "trans": cerny_partner_n3(), "family": "Slow-Binary"},
        {"name": "Cerny_4", "trans": cerny(4), "family": "Cerny"},
        {"name": "CPR4", "trans": cpr4(), "family": "Slow-Binary"},
        {"name": "AGV_W4", "trans": agv_wielandt(4), "family": "AGV-Wielandt"},
        {"name": "RedE2_Ternary4", "trans": reducible_e2_ternary(4), "family": "Reducible-E2"},
        {"name": "ShortRet_Irred4", "trans": short_return_irred(2, 2), "family": "Irred-E2-ShortReturn"},
        {"name": "Doubleton_4", "trans": doubleton_stable(2), "family": "Doubleton-Stable"},
        {"name": "TorsionDeg1_p2", "trans": torsion_deg1_prime(2), "family": "Arithmetic-Torsion"},
        {"name": "Cerny_5", "trans": cerny(5), "family": "Cerny"},
        {"name": "AGV_W5", "trans": agv_wielandt(5), "family": "AGV-Wielandt"},
        {"name": "RedE2_Ternary5", "trans": reducible_e2_ternary(5), "family": "Reducible-E2"},
        {"name": "TorsionDeg2_F2_5", "trans": torsion_deg2_f2(), "family": "Arithmetic-Torsion"},
        {"name": "TorsionDeg2_F3_5", "trans": torsion_deg2_f3(), "family": "Arithmetic-Torsion"},
        {"name": "TorsionDeg1_p3", "trans": torsion_deg1_prime(3), "family": "Arithmetic-Torsion"},
        {"name": "Cerny_6", "trans": cerny(6), "family": "Cerny"},
        {"name": "Kari6", "trans": kari6(), "family": "Kari"},
        {"name": "AGV_W6", "trans": agv_wielandt(6), "family": "AGV-Wielandt"},
        {"name": "RedE2_Ternary6", "trans": reducible_e2_ternary(6), "family": "Reducible-E2"},
        {"name": "RedE2_Binary6", "trans": reducible_e2_binary(6), "family": "Reducible-E2"},
        {"name": "Rystsov_h1_6", "trans": rystsov_h1_lift(2), "family": "Reducible-E2"},
        {"name": "ShortRet_Irred6", "trans": short_return_irred(3, 3), "family": "Irred-E2-ShortReturn"},
        {"name": "Doubleton_6", "trans": doubleton_stable(3), "family": "Doubleton-Stable"},
        {"name": "LogCounter_7", "trans": log_counter(3), "family": "Optimal-History"},
        {"name": "TwoBlock_9", "trans": two_block(4, 2, 1)["trans"], "family": "Two-Block"},
        {"name": "Figure3_9", "trans": figure3_dzyga(3), "family": "Dzyga-Figure3"},
    ]
    for e in entries:
        n = validate_automaton(e["trans"])
        e["n"] = n
        e["k"] = len(e["trans"])
    return entries
