"""Simplicial complexes, persistent homology filtrations, and Alexander duality for DFAs."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

from automata import backward_preimage_levels, pair_distances, validate_automaton


def _exact_rank_Q(rows: Sequence[Sequence[int]]) -> int:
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


def _exact_rank_Fp(rows: Sequence[Sequence[int]], p: int) -> int:
    """Compute exact rank over F_p via modular Gaussian elimination."""
    if not rows:
        return 0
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
    return len(basis)


class SimplicialComplex:
    """Finite abstract simplicial complex on vertex ground set {0, ..., n - 1}."""

    def __init__(self, n: int, maximal_faces: Iterable[Sequence[int]]) -> None:
        self.n = n
        self.faces_by_dim: Dict[int, List[Tuple[int, ...]]] = {}
        face_sets: Dict[int, Set[Tuple[int, ...]]] = {}
        for f in maximal_faces:
            fs = tuple(sorted(set(int(x) for x in f)))
            if not fs:
                continue
            for k in range(1, len(fs) + 1):
                dim = k - 1
                s = face_sets.setdefault(dim, set())
                for sub in combinations(fs, k):
                    s.add(sub)
        for dim in sorted(face_sets):
            self.faces_by_dim[dim] = sorted(face_sets[dim])
        self.max_dim = max(self.faces_by_dim.keys()) if self.faces_by_dim else -1

    @classmethod
    def from_independence_edges(cls, n: int, edges: Sequence[Tuple[int, int]]) -> "SimplicialComplex":
        """Build the flag independence complex Ind(G) of a simple graph G on {0, ..., n - 1}."""
        adj = [set() for _ in range(n)]
        for u, v in edges:
            if u != v:
                adj[u].add(v)
                adj[v].add(u)
        # Collect all maximal independent sets via Bron-Kerbosch on the complement graph
        non_adj = [set(range(n)) - adj[i] - {i} for i in range(n)]
        max_indep: List[Tuple[int, ...]] = []

        def bron_kerbosch(r_set: Set[int], p_set: Set[int], x_set: Set[int]) -> None:
            if not p_set and not x_set:
                if r_set:
                    max_indep.append(tuple(sorted(r_set)))
                return
            u = next(iter(p_set | x_set))
            for v in list(p_set - non_adj[u]):
                bron_kerbosch(r_set | {v}, p_set & non_adj[v], x_set & non_adj[v])
                p_set.remove(v)
                x_set.add(v)

        bron_kerbosch(set(), set(range(n)), set())
        return cls(n, max_indep)

    def f_vector(self) -> List[int]:
        """Return [f_0, f_1, ..., f_{max_dim}] (number of k-simplices for k >= 0)."""
        if self.max_dim < 0:
            return []
        return [len(self.faces_by_dim.get(k, [])) for k in range(self.max_dim + 1)]

    def euler_characteristic(self) -> int:
        """Return chi(K) = sum_{k >= 0} (-1)^k f_k."""
        return sum((1 if k % 2 == 0 else -1) * cnt for k, cnt in enumerate(self.f_vector()))

    def reduced_euler_characteristic(self) -> int:
        """Return chi_tilde(K) = chi(K) - 1 (with chi_tilde(empty) = -1)."""
        return self.euler_characteristic() - 1

    def boundary_matrix(self, k: int) -> List[List[int]]:
        """Return the boundary matrix partial_k: C_k -> C_{k-1} (rows indexed by (k-1)-faces)."""
        k_faces = self.faces_by_dim.get(k, [])
        km1_faces = self.faces_by_dim.get(k - 1, [])
        if k <= 0 or not k_faces or not km1_faces:
            return []
        pos = {f: idx for idx, f in enumerate(km1_faces)}
        mat = [[0] * len(k_faces) for _ in range(len(km1_faces))]
        for col, sigma in enumerate(k_faces):
            for j in range(len(sigma)):
                sub = sigma[:j] + sigma[j + 1 :]
                mat[pos[sub]][col] = 1 if (j % 2 == 0) else -1
        return mat

    def _betti_common(self, ring: str = "Q", prime: int = 2, reduced: bool = False) -> List[int]:
        if self.max_dim < 0:
            return []
        ranks: Dict[int, int] = {}
        for k in range(1, self.max_dim + 1):
            mat = self.boundary_matrix(k)
            if not mat:
                ranks[k] = 0
            elif ring == "Q":
                ranks[k] = _exact_rank_Q(mat)
            else:
                ranks[k] = _exact_rank_Fp(mat, prime)
        ranks[self.max_dim + 1] = 0
        if reduced:
            # Augmentation partial_0: C_0 -> R has rank 1 whenever f_0 > 0
            ranks[0] = 1 if len(self.faces_by_dim.get(0, [])) > 0 else 0
        else:
            ranks[0] = 0

        bettis: List[int] = []
        for k in range(self.max_dim + 1):
            c_k = len(self.faces_by_dim.get(k, []))
            ker_k = c_k - ranks[k]
            im_kp1 = ranks[k + 1]
            bettis.append(ker_k - im_kp1)
        return bettis

    def betti_Q(self, reduced: bool = False) -> List[int]:
        """Compute exact Betti numbers (or reduced Betti numbers) over Q."""
        return self._betti_common(ring="Q", reduced=reduced)

    def betti_Fp(self, p: int, reduced: bool = False) -> List[int]:
        """Compute exact Betti numbers (or reduced Betti numbers) over F_p."""
        return self._betti_common(ring="Fp", prime=p, reduced=reduced)

    def alexander_dual(self) -> "SimplicialComplex":
        """Return combinatorial Alexander dual K^vee = {F subseteq Q : Q \\ F not in K}."""
        full = set(range(self.n))
        all_faces: Set[Tuple[int, ...]] = set()
        for faces in self.faces_by_dim.values():
            all_faces.update(faces)
        dual_faces: List[Tuple[int, ...]] = []
        for k in range(1, self.n):
            for sub in combinations(range(self.n), k):
                comp = tuple(sorted(full - set(sub)))
                if comp not in all_faces:
                    dual_faces.append(sub)
        return SimplicialComplex(self.n, dual_faces)


def merge_independence_filtration(
    trans: Sequence[Sequence[int]], max_h: Optional[int] = None
) -> List[Dict[str, object]]:
    """Build Delta_h(A) = Ind(P_h) across pair-merge horizons h = 0, 1, ..."""
    n = validate_automaton(trans)
    dists = pair_distances(trans)
    finite_dists = [d for d in dists.values() if d is not None]
    top_h = max(finite_dists) if finite_dists else 0
    if max_h is not None:
        top_h = min(top_h, max_h)
    filtration: List[Dict[str, object]] = []
    for h in range(top_h + 1):
        edges = [p for p, d in dists.items() if d is not None and d <= h]
        sc = SimplicialComplex.from_independence_edges(n, edges)
        filtration.append(
            {
                "h": h,
                "num_edges": len(edges),
                "f_vector": sc.f_vector(),
                "chi": sc.euler_characteristic(),
                "reduced_betti_Q": sc.betti_Q(reduced=True),
                "reduced_betti_F2": sc.betti_Fp(2, reduced=True),
                "complex": sc,
            }
        )
    return filtration


def backward_preimage_complex_filtration(
    trans: Sequence[Sequence[int]], target_state: int
) -> List[Dict[str, object]]:
    """Build B_L(A, q) = downward closure of {w^{-1}(q) : |w| <= L} for L = 0..rt_q."""
    n = validate_automaton(trans)
    _, levels = backward_preimage_levels(trans, target_state)
    accumulated: List[Tuple[int, ...]] = []
    filtration: List[Dict[str, object]] = []
    for depth, lv in enumerate(levels):
        for chi in lv:
            subset = tuple(i for i, bit in enumerate(chi) if bit == 1)
            if subset:
                accumulated.append(subset)
        sc = SimplicialComplex(n, accumulated)
        filtration.append(
            {
                "L": depth,
                "num_preimages": len(accumulated),
                "f_vector": sc.f_vector(),
                "chi": sc.euler_characteristic(),
                "reduced_betti_Q": sc.betti_Q(reduced=True),
                "reduced_betti_F2": sc.betti_Fp(2, reduced=True),
                "complex": sc,
            }
        )
    return filtration


def cyclic_interval_complex(n: int, k: int) -> SimplicialComplex:
    """Build the cyclic-interval simplicial complex C(n, k) generated by all k-intervals mod n."""
    if not (1 <= k <= n):
        raise ValueError("Require 1 <= k <= n.")
    facets = [tuple(sorted((i + j) % n for j in range(k))) for i in range(n)]
    return SimplicialComplex(n, facets)


def theoretical_cyclic_interval_betti(n: int, k: int) -> Tuple[int, int]:
    """Return (degree d, Betti rank b_d) of C(n, k) for 2 <= k <= n - 1 per Theorem 17.1.

    With m = n - k and n = q(m + 1) + r (0 <= r <= m):
    - if r == 0: wedge of m spheres S^{2q - 2} -> (2q - 2, m)
    - if r >= 1: single sphere S^{2q - 1} -> (2q - 1, 1)
    """
    if not (2 <= k <= n - 1):
        raise ValueError("Require 2 <= k <= n - 1.")
    m = n - k
    q, r = divmod(n, m + 1)
    if r == 0:
        return (2 * q - 2, m)
    return (2 * q - 1, 1)
