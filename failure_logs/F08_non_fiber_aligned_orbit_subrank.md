# F08: Non-Fiber-Aligned Orbit Subrank Obstruction for $\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3)$

**Status:** Structural boundary condition identified on multi-word orbit tensors.  
**Related Theorem:** [Theorem 15.1](../notes/15_automaton_arithmetic_tensor_geometry.md) (`notes/15_automaton_arithmetic_tensor_geometry.md`), [Failure Log F05](F05_state_compressed_3site_tensor.md).

---

## 1. Original Idea & Mathematical Motivation
In `F05`, state-compressed indicator tensors $T_h^{(3)}$ failed because independent cliques produced rank-1 $\mathbf 1_S^{\otimes 3}$. To reverse polarity, Note 15 introduced the **3-site Multi-Word Orbit Tensor** $\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3) = \sum_{x \in Q} e_{x w_1} \otimes e_{x w_2} \otimes e_{x w_3}$, whose restriction $\Delta_S^{(3)}(w_1, w_2, w_3)$ to any $h$-safe $s$-set $S \in \Delta_h(\mathcal A)$ ($|w_j| \le h$) is a **generalized diagonal tensor** of diagonal subrank $s$ (isomorphic to $D_3(s) = \sum_{j=1}^s e_j^{\otimes 3}$ along independent mode bijections $w_j|_S^{-1}$, `Theorem 15.1(2)`).

A natural hope was that **every** $h$-safe $s$-set $S$ inside $\mathcal A$ could therefore be isolated from $\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3)$ via single-site linear restrictions $f_1 \otimes f_2 \otimes f_3$ to certify geometric price $H(\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3)) \ge \frac{3}{2}\log s$.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Proposition:* Given $S \in \Delta_h(\mathcal A)$ of size $s$ and words $w_1, w_2, w_3 \in \Sigma^{\le h}$, there exist linear maps $f_1, f_2, f_3 : \mathbb Z^n \to \mathbb Z^s$ such that $(f_1 \otimes f_2 \otimes f_3)\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3) = D_3(s)$.

## 3. Concrete Mathematical Obstacles Encountered
For each state $x \in Q \setminus S$, its images $(x w_1, x w_2, x w_3)$ can collide with $\{S w_1\} \times \{S w_2\} \times \{S w_3\}$!
1. If $S$ is **not** a union of fibers of $w_j$ for at least one site $j \in \{1, 2, 3\}$ (i.e., $S w_j \cap (Q \setminus S) w_j \ne \varnothing$ for all $j = 1, 2, 3$), then no coordinate projection $e_q \mapsto \mathbf 1_{q \in S w_j} e_q$ can annihilate $Q \setminus S$ without also colliding or annihilating states inside $S$!
2. Even allowing arbitrary linear combinations $f_j \in \operatorname{End}(\mathbb Z^n, \mathbb Z^s)$, killing a state $x \in Q \setminus S$ whose image $x w_j$ agrees with $y w_j$ ($y \in S$) at all three sites forces $f_j(e_{x w_j}) = f_j(e_{y w_j})$ at whichever site $j$ separates nothing—meaning $(f_1 \otimes f_2 \otimes f_3)$ cannot distinguish $x$ from $y$ unless $x w_j \ne y w_j$ at some site $j$, and when $x w_1 = y_1 w_1$, $x w_2 = y_2 w_2$, $x w_3 = y_3 w_3$ for distinct $y_1, y_2, y_3 \in S$, killing $x$ creates off-diagonal cross terms in $S^3$!

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- Concrete counterexample on $\mathcal C_4$ ($n = 4, h = 1$): take $w_1 = a$, $w_2 = b$, $w_3 = \varepsilon$. Here $a(0) = a(1) = 1$, so $S = \{0, 2, 3\}$ is **not** $a$-safe; take $h = 1, S = \{1, 2\}$ ($a$ and $b$ are both injective on $\{1, 2\}$, so $\{1, 2\} \in \Delta_1(\mathcal C_4)$!). Under $w_1 = a = [1, 1, 2, 3]$, $0 \in Q \setminus S$ satisfies $0 a = 1 = 1 a$, while under $w_2 = b = [1, 2, 3, 0]$, $0 b = 1$ is disjoint from $\{1, 2\} b = \{2, 3\}$, so **site 2** ($b$) *does* isolate $S$ ($S$ is $b$-fiber-aligned because $b$ is a permutation)!
- By contrast, when $w_1 = w_2 = w_3 = a$ (or non-permutation words on `TwoBlock`), $S$ is not fiber-aligned with any $w_j$ whenever $(Q \setminus S) w_j \subseteq S w_j$ for all $j$.

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
`Theorem 15.1(2)` holds **intrinsically** on $\Delta_S^{(3)}(w_1, w_2, w_3)$, and lifts to $\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3)$ whenever at least one site $j$ separates $S$ from $Q \setminus S$ ($S w_j \cap (Q \setminus S) w_j = \varnothing$, i.e. $S$ is $w_j$-fiber-aligned—automatic if $w_j$ is a permutation letter, or if $S$ is a preimage union!). Without fiber alignment, $(Q \setminus S)$-contributions interfere with $S$ under single-site linear restrictions.

## 6. Additional Conditions Under Which the Route May Revive (Round 4 Bypasses — Note 22)
- **Three Verified F08 Bypasses (`Note 22 Theorem 22.2`):**
  1. **Permutation-site fiber-alignment:** Including at least one **permutation / injective-on-$S$ separating** word (or restricting to fiber-aligned preimage unions $S = w_j^{-1}(T)$) isolates $\Delta_S^{(3)}$ cleanly from $\Delta_{\mathcal A}^{(3)}$.
  2. **Non-fiber-aligned linear isolation via $\mathbb Z$-flattening / complementary-word difference:** Even when $(Q \setminus S)w_j \subseteq S w_j$ holds at every site $j$, replacing coordinate indicators by linear differences across contrasting word triples `(w_1, w_2, w_3)` or mode-$1$ flattenings cancels the $Q \setminus S$ interference directly inside $\mathbb Z$ (verified in `Note 22`!).
  3. **Entropic Shearer & Rényi-2 Submodularity (`Theorem 15.4` & `Note 22`):** The Shearer/Shannon entropic inequalities bypass single-site linear isolation completely under `ENT1–CP1`, while noting that Rényi-$2$ entropy $H_2$ does **not** obey Shearer/submodularity universally (`Note 22 Theorem 22.3`).
