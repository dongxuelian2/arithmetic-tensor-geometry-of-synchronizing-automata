# Research programme

## Target

Determine whether placed-tensor geometry and arithmetic comparison can produce new quantitative bounds for synchronizing finite automata, with the Černý conjecture as the principal long-term target.

## 1. Establish the mathematical bridge

Read the original arithmetic tensor geometry and adelic comparison preprints, including the December 14 follow-up listed in the upstream release history. Record exact definitions, theorem hypotheses, proof dependencies, and the status of independent verification.

Construct a placement of tensor legs that reflects the transition structure rather than an arbitrary drawing of states. Determine which operations in the transition semigroup correspond to admissible tensor operations and how their geometric costs relate to word length. A lower bound on a representation cost alone does not imply an upper bound on reset length.

## 2. Seek an effective compression estimate

Study the exterior-power action on subset basis vectors and the avoid-or-compress projection in [the foundations](notes/foundations.md).

For \(S\subseteq Q\), seek a computable nonnegative potential \(F(S)\) that distinguishes equal-cardinality subsets with different compression distances. A sufficient certificate for the full conjecture is:

- \(F(Q)\le(n-1)^2\);
- \(F(S)=0\) for singletons;
- for every reachable non-singleton subset \(S\), some letter \(a\) satisfies \(F(Sa)\le F(S)-1\).

Nonnegativity and strict descent then force a singleton within the bound. The exact shortest reset distance already satisfies the descent condition, so the challenge is a useful independently bounded expression, not mere existence.

A more modest first milestone is a provable upper bound on the shortest compressing or avoid-or-compress word for a class of subsets or automata.

## 3. Test geometric and arithmetic candidates

Use the shared-word counting tensors to investigate observables derived from spectral data, subset geometry, and path multiplicities. Individual transition matrices have field-independent rank; arithmetic information must arise from richer objects, such as counts or combinations of distinct words.

For any use of a placed-tensor or adelic theorem, explicitly verify the required placement, field, norm, admissible operations, and comparison assumptions.

## 4. Computational baselines

- Exact breadth-first search on the nonempty subset automaton.
- Pair-automaton distances as a low-dimensional baseline.
- The standard Černý family, checking its exact reset threshold.
- Exhaustive small complete deterministic automata, with reproducible enumeration and clearly stated symmetry reductions.

Compare candidate observables on equal-cardinality subsets. Record counterexamples to proposed inequalities as well as positive evidence. Distinguish empirical patterns from proved statements.

## 5. Acceptance criteria

A substantive advance must supply at least one of the following: a new provable synchronization or compression estimate, a rigorous structural restriction on extremal automata, or a tensor-geometric invariant with a demonstrable advantage over standard representations.

Before committing to a full formalization, establish the mathematical statement and its proof dependencies. Computational experiments and Lean verification will support specific claims once they are available.
