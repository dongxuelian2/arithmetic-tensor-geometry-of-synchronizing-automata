# F07: Small-$n$ Absence of Pure Prime-Power ($\mathbb Z_p$ vs. $\mathbb F_p$) Torsion Gaps in Synchronizing DFAs

**Status:** Negative search result for $n \le 6$ (with exact algebraic $n \le 4$ impossibility proved); open for $n \ge 5$ structured constructions.  
**Related Results:** [Theorem 11.1 & Proposition 11.3](../notes/11_arithmetic_lattices_and_padic_torsion.md) (`notes/11_arithmetic_lattices_and_padic_torsion.md`) and [Problem 3(2)](../notes/05_conjectures_and_open_problems.md).

---

## 1. Original Idea & Mathematical Motivation
Round 1 discovered synchronizing DFAs on $n = 5$ states with $\tau_2^{\mathbb F_p}(\mathcal A, q) > \tau_2^{\mathbb Q}(\mathcal A, q)$, and Round 2 Theorem 11.2 constructed an infinite family with $\tau_1^{\mathbb F_p} > \tau_1^{\mathbb Q}$. Open Problem 3(2) asks the deeper $p$-adic question: can a synchronizing DFA satisfy
$$\tau_r^{\mathbb Z}(\mathcal A, q) > \max\Bigl(\tau_r^{\mathbb Q}(\mathcal A, q),\; \sup_{p \text{ prime}} \tau_r^{\mathbb F_p}(\mathcal A, q)\Bigr),$$
i.e., a **pure prime-power obstruction** where $\mathbf 1_{\le r}$ lies in the $\mathbb Q$-span and every $\mathbb F_p$-span, yet fails $\mathbb Z_p$-solvability at some prime power $p^e$ ($e \ge 2$)?

## 2. Attempted Propositions & Proof Sketches
- *Attempted Search:* Sample synchronizing DFAs on $n = 4, 5, 6$ states (2- and 3-letter) and compute exact Smith Normal Form minimal denominators $D_{\min}$ (Theorem 11.1) at $\tau_r^{\mathbb Q}(\mathcal A, q)$ for $r = 1, 2$, looking for $p^2 \mid s_i$ with $1 \le \nu_p((U\mathbf 1)_i) < \nu_p(s_i)$ and $p \mid (U\mathbf 1)_j$ for all $j$ with $p \mid s_j$.

## 3. Concrete Mathematical Obstacles Encountered
Two distinct obstructions govern small $n$:
1. **Unconditional Hadamard/SNF obstruction at $n \le 4, r = 1$ (Proposition 11.3(1)):** Every $k \times k$ $\{0, 1\}$-matrix with $k \le 4$ has $|\det| \le 3 < 4$, so no Smith invariant factor $s_i$ can ever be divisible by $p^2 \ge 4$. Thus pure prime-power torsion is **mathematically impossible** in degree $r = 1$ for $n \le 4$!
2. **Preimage-closure sparsity in small random DFAs ($n = 4, 5, 6$):** Even though $5 \times 5$ $\{0, 1\}$-matrices *can* algebraically exhibit pure prime-power torsion ($2$ out of $1500$ random $\{0, 1\}$-matrices at $n = 5$, Proposition 11.3(2)), backward preimages of a DFA at depth $\tau_r^{\mathbb Q}$ are constrained by disjointness of letter preimage partitions ($a^{-1}(0) \sqcup \cdots \sqcup a^{-1}(n-1) = Q$) and transition closure, making $D_{\min} > 1$ rare ($7/944$ at $D_{\min} = 2$ in the seeded atlas search) and $4 \mid s_i$ with $2 \mid (U\mathbf 1)_i$ unobserved in $1320+$ random synchronizing trials.

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- In `experiments/results/torsion_and_padic_atlas.json` ($120$ synchronizing samples at $n = 4, 5$; $944$ $\mathbb Q$-solvable evaluations): `denominator_histogram = {1: 937, 2: 7}`, `pure_prime_power_witnesses = []`.
- In an extended $1200$-trial random search at $n = 5, 6$ (`q = 0`, $r = 1, 2$): $303$ at $D_{\min} = 1$, $1$ at $D_{\min} = 2$, $0$ pure prime-power hits.
- Random $\{0, 1\}$-matrix baseline ($1500$ matrices per $n$): $n = 4$ (`pure_pp = 0`, max denom $3$), $n = 5$ (`pure_pp = 2`, first explicit matrix with $\operatorname{SNF} = [1, 1, 1, 1, 4]$ and $D_{\min} = 2$), $n = 6$ (`pure_pp = 4`), $n = 7$ (`pure_pp = 7`).

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
Searching blindly over random binary DFAs at $n \le 6$ misses pure prime-power torsion because (a) $r = 1, n \le 4$ is forbidden by Hadamard's determinant bound, and (b) at $n = 5, 6$ the event probability in unstructured random DFAs is $< 10^{-3}$. However, the existence of an explicit $5 \times 5$ $\{0, 1\}$-matrix with $\operatorname{SNF} = \operatorname{diag}(1, 1, 1, 1, 4)$ and $\mathbf 1 \in (\mathbb Q\text{-span} \cap \bigcap_p \mathbb F_p\text{-span}) \setminus \mathbb Z_2\text{-span}$ proves there is **no** purely linear-algebraic obstruction for $n \ge 5$!

## 6. Additional Conditions Under Which the Route May Revive
- Reverse-engineer a $5$-state (or $6$-state) multi-letter synchronizing DFA whose depth-$\le 2$ backward preimages of $\{0\}$ realize the $5 \times 5$ matrix of Proposition 11.3(2) (analogous to how we constructed `torsion_deg1_prime(p)` in Theorem 11.2 by planting a target preimage family + cyclic permutations + an auxiliary reset transition!).
- Alternatively, test degree $r = 2$ on $n \ge 4$ where $D_2(4) = 10 > 5$ allows Smith factors divisible by $4$ or $9$ even at $n = 4$.
