# F04: Sunflower-Style Multi-Site Word Filtering on $\Sigma^L$

**Status:** Blocked at the word-entropy barrier.  
**Related Reference:** OpenAI *An exponential bound for sunflowers* (Nov 24, 2026) and [Problem 4](../notes/05_conjectures_and_open_problems.md#problem-4-genuinely-multi-site-r-ge-3-placed-tensors-and-the-half-perimeter-advantage) (`notes/05_conjectures_and_open_problems.md`).

---

## 1. Original Idea & Mathematical Motivation
In OpenAI's sunflower proof (Nov 24, 2026), $r$ groups of sites receive independent words from a family $\mathcal F$, local coordinate-wise linear filters annihilate non-sunflower tuples while preserving repeated-word diagonals, and comparing the output triangle width $W(S) \log N$ against independent input prices yields $\rho \log_2 N \le k f$.
We attempted to adapt this paradigm to bound the shortest reset word (or non-synchronizing word density) by placing $3$ copies of word-state evaluations on a unit equilateral triangle: if a local filter kills all non-synchronizing words $w \in \Sigma^L$ while preserving synchronizing words (or vice versa), the triangle half-perimeter excess ($\frac{3}{2} - 1 = \frac{1}{2}$) might constrain $L$.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Construction:* Encode a word $w = a_1\cdots a_L \in \Sigma^L$ along $L$ coordinate sites (or $3$ copies of $w$ at triangle vertices $\{x, y, z\}$), apply transition-matrix multiplications or exterior-square projections $\mathbf 1^T (\bigwedge^2 M_w)^{\otimes 2} \mathbf 1$ to test synchronization, and compare the input word-label cost $L \log |\Sigma|$ against the filtered output price.

## 3. Concrete Mathematical Obstacles Encountered
There are two fundamental obstructions that distinguish synchronizing automata from sunflowers:
1. **Exponential Word-Space vs Polynomial State-Space Mismatch:** Even if a local operation filters $w \in \Sigma^L$ into a shared state label $q_w \in Q$, the output shared-label price is at most $W(S) \log n = O(\log n)$, whereas the input word entropy grows linearly as $L \log |\Sigma|$. Since $\operatorname{rt}(\mathcal A) = \Theta(n^2)$ requires $L \log |\Sigma| = \Theta(n^2)$, any direct comparison between $L \log |\Sigma|$ and $O(\log n)$ is hopelessly swamped by $O(n^2)$ unless $L$ is decoupled from $|\Sigma|^L$!
2. **Non-Locality of Matrix Composition:** In the sunflower problem, admissibility is checked *coordinate-by-coordinate* (column $j$ independent of column $j'$), so the filter cost per coordinate is $O(1)$ independent of $k$. In an automaton, synchronization of $w = a_1 \cdots a_L$ is a **sequential composition** $M_{a_L} \cdots M_{a_1}$, whose state-tracking requires passing $n$-state (or $2^n$-subset) messages across all $L$ steps—costing $\Omega(L \log n)$ wire capacity along a path, which again scales linearly in $L$ without forbidding non-synchronizing words of length $(n-1)^2$.

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- Explicitly, for a 2-letter automaton on $n$ states, the fraction of non-synchronizing words at length $L$ decays as $\Theta(\rho_2(\mathcal A)^L)$. For $\mathcal C_n$, $\rho_2(\mathcal C_n) \approx 1 - c/n^3$, so non-synchronizing words remain $> 50\%$ of $\Sigma^L$ all the way up to $L = \Theta(n^3)$ (`experiments/results/cerny_spectrum.json`), far beyond $\operatorname{rt}(\mathcal C_n) = (n - 1)^2$. Thus any word-counting / uniform-measure filter over $\Sigma^L$ cannot even detect the $(n - 1)^2$ threshold!

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
Counting uniformly over $\Sigma^L$ sees the **random-walk / Markov mixing scale** $\Theta(n^3)$ on $\mathcal C_n$, not the **worst-case shortest-word scale** $(n - 1)^2$. To see $(n - 1)^2$, an invariant must test **existence** (span / cone / rank) rather than **typical density** over $\Sigma^L$. That realization motivated shifting from $\Sigma^L$-weighted sums to the **backward Tensor-Krylov span** $K_L^{(r)}(\mathcal A, q)$ in Note 03, which hits $(n - 1)^2$ on the nose for $\mathcal C_n$!

## 6. Additional Conditions Under Which the Route May Revive
- Replace uniform summation over $\Sigma^L$ with a **weighted / adversarial measure** supported on minimal-length subset-expanding words, OR replace word labels $w \in \Sigma^L$ with **compressed canonical representatives** in the transition semigroup of size $\le n^n$ (though $n\log n$ is still larger than $\log n$).
- Use 3-site ETG/ATG bounds not to bound $\operatorname{rt}(\mathcal A)$ via word counts, but to bound the **complexity of subset-compression circuits** (analogous to Valiant-hierarchy lower bounds in OpenAI Nov 24, 2026).
