# F05: State-Compressed 3-Site Triple-Merge Tensors $T_h^{(3)}$

**Status:** Blocked by rank-polarity mismatch on independent cliques.  
**Related References:** [Note 12 §3](../notes/12_information_theory_and_placed_tensors.md#3-state-compressed-3-site-triple-merge-tensors-bypassing-f04) (`notes/12_information_theory_and_placed_tensors.md`), [Failure Log F04](F04_triangle_sunflower_filtering.md), and [Problem 4](../notes/05_conjectures_and_open_problems.md).

---

## 1. Original Idea & Mathematical Motivation
In `F04`, placing word indices $w \in \Sigma^L$ on a triangle failed because the word-count entropy $L\log|\Sigma| = \Theta(n^2)$ swamped the geometric margin $O(\log n)$. To eliminate the $\Sigma^L$ factor completely, we introduced the **state-compressed horizon-$h$ triple-merge tensor**
$$T_h^{(3)} := \sum_{\substack{x, y, z \in Q \\ \{x, y\}, \{y, z\}, \{x, z\} \notin E(P_h)}} e_x \otimes e_y \otimes e_z \;\in\; (\mathbb Z^n)^{\otimes 3},$$
placed at the three vertices of a unit equilateral triangle $\{p_1, p_2, p_3\} \subset \mathbb R^2$ ($W(\{p_1, p_2, p_3\}) = \frac{3}{2}$, each 2-site cut width $= 1$). The hope was that an $h$-safe subset $S \in \Delta_h(\mathcal A)$ of size $s$ would generate a large shared-label price $H(T_h^{(3)}) \approx \frac{3}{2}\log s$ (or high tensor rank) incompatible with pairwise cuts.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Proposition:* On an $h$-safe $s$-set $S \in \Delta_h(\mathcal A)$ (every pair in $S$ is outside $E(P_h)$), restricting $T_h^{(3)}$ to $S \times S \times S$ yields an asymptotic / geometric price $\ge \frac{3}{2}\log s$ (or $\Omega(\log s)$), bounding $\alpha(P_h)$ or $c(S)$.

## 3. Concrete Mathematical Obstacles Encountered
Restricting $T_h^{(3)}$ to $S \times S \times S$ (where $S \in \Delta_h(\mathcal A)$ has **no** edges in $P_h$) includes **every** ordered triple $(x, y, z) \in S^3$ (or every triple of distinct states if diagonal pairs $\{x, x\}$ are excluded)!
1. If diagonals are included ($x = y$ allowed since $\{x, x\} \notin E(P_h)$), then $T_h^{(3)}|_{S^3} = \mathbf 1_S^{\otimes 3}$, which has **tensor rank $1$** and geometric price $H(\mathbf 1_S^{\otimes 3}) = 0$!
2. Even if diagonals are explicitly excluded ($x \ne y \ne z \ne x$), on $S^3$ we have
   $$\sum_{\substack{x, y, z \in S \\ x, y, z\text{ distinct}}} e_x \otimes e_y \otimes e_z = \mathbf 1_S^{\otimes 3} - \sum_{x \in S} (e_x \otimes e_x \otimes \mathbf 1_S + e_x \otimes \mathbf 1_S \otimes e_x + \mathbf 1_S \otimes e_x \otimes e_x) + 2 \sum_{x \in S} e_x \otimes e_x \otimes e_x.$$
   While the last term $2 \Delta_3(s)$ is a shared diagonal of size $s$ (price $\frac{3}{2}\log s$!), it appears **summed** with $\mathbf 1_S^{\otimes 3}$ and three matrix-times-vector terms! Crucially, under local single-site linear restrictions, one **cannot** cancel the three cross terms $\sum_x e_x \otimes e_x \otimes \mathbf 1_S$ without simultaneously killing $\sum_x e_x^{\otimes 3}$ (for instance, projecting at $p_3$ to $\mathbf 1_S^\perp$ kills $\mathbf 1_S^{\otimes 3}$ and $\sum_x e_x \otimes e_x \otimes \mathbf 1_S$, leaving $\sum_{x \in S} e_x \otimes e_x \otimes (\mathbf 1_S - s e_x)$? No—that's still a rank-$\le s$ sum, and its remaining rank is just the 2-site cut rank $s$, NOT a strict 3-site triangle excess!).

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- Algebraically, $\sum_{x, y, z \in S\text{ distinct}} e_x \otimes e_y \otimes e_z$ on $s = |S|$ states is invariant under $\mathfrak S_S$ and has exact symmetric tensor rank $\le s + 3$ and Strassen subrank $\le 1$? Actually, wait: by symmetry, any 3-site projection isolating $D_3(s)$ must break the $\mathbf 1_S$ mode simultaneously on all three legs, which only occurs via subtraction—not a single-site linear restriction! Worse, for a complete graph $K_s$ ($S \in \Delta_h$), the tensor $T_h^{(3)}|_{S^3}$ is **dense** ($s^3 - O(s^2)$ ones) rather than diagonal ($s$ ones), inverting the sunflower diagonal polarity just like `F01`.

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
Even after compressing words $\Sigma^L$ down to states $Q$, encoding *independent* sets as dense hyperedges $\sum_{x,y,z \in S} e_x \otimes e_y \otimes e_z$ collapses tensor rank to $O(1)$ (on $\mathbf 1_S^{\otimes 3}$). To trigger OpenAI ETG/ATG's half-perimeter advantage ($\frac{3}{2} > 1$), an independent set $S$ (or non-synchronizing configuration) must map to a **sparse shared diagonal** $\sum_{x \in S} e_x^{\otimes 3}$, while merged/compressed configurations map to **zero** or low-rank cross-terms!

## 6. Additional Conditions Under Which the Route May Revive
- Invert the encoding via **complement / edge-indicator filtering**: start with the diagonal tensor $\Delta_3(n) = \sum_{x \in Q} e_x \otimes e_x \otimes e_x$ (which already costs $\frac{3}{2}\log n$) and filter via automaton transitions/word projections so that surviving diagonal elements correspond to unmerged classes, OR encode **skew/ordered triple non-mergers** where $x, y, z$ are coupled via three distinct quotient projections (e.g., $\mathbb F_p$ linear projections as in `ENT1–CP1`, Note 12 §2).
