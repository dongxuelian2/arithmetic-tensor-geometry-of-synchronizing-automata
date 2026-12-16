# F01: Direct ETG/ATG Pricing of the Word-Indexed Transition Tensor $\mathcal T_{\mathcal A}^{(L)}$

**Status:** Invalidated as a direct upper bound on $\operatorname{rt}(\mathcal A)$.  
**Related Theorem:** [Theorem 2.1](../notes/02_obstructions_and_polarity.md#1-the-monotonicity-polarity-obstruction) (`notes/02_obstructions_and_polarity.md`).

---

## 1. Original Idea & Mathematical Motivation
Encode all length-$L$ transitions of an automaton $\mathcal A = (Q, \Sigma, \delta)$ into the 3-tensor
$$\mathcal T_{\mathcal A}^{(L)} = \sum_{w \in \Sigma^L} M_w \otimes e_w,$$
placed at three non-collinear points $\{x_{\text{in}}, x_{\text{out}}, x_{\text{word}}\} \subset \mathbb R^2$. Since synchronization means some $M_w$ has rank $1$, the hope was that a geometric or local tensor functional $\Pi \in \{H, P_\lambda\}$—or its comparison gap $H - P_\lambda$—would reflect the emergence of rank-$1$ matrices at $L = \operatorname{rt}(\mathcal A)$.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Proposition A:* As $L$ crosses $\operatorname{rt}(\mathcal A)$, $H(\mathcal T_{\mathcal A}^{(L)})$ drops below $\|x_{\text{in}} - x_{\text{out}}\|\log n$ (or stabilizes only after $\operatorname{rt}(\mathcal A)$).
- *Attempted Proposition B:* Taking an integral linear projection at $x_{\text{word}}$ can isolate the rank-$1$ slice without obstruction from high-rank words.

## 3. Concrete Mathematical Obstacles Encountered
Every tensor functional $\Pi$ in OpenAI ETG/ATG is **monotone nonincreasing** under single-site integral linear maps (Definition 1.2 of Dec 14, 2026). Projecting $x_{\text{word}}$ onto a single coordinate $w_0 = b^L$ (for any bijective letter $b \in \Sigma$) is an integral $\{0,1\}$-projection at $x_{\text{word}}$ that outputs $M_{b^L}$, which is a permutation matrix of full rank $n$ and zero torsion.

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- **Theorem 2.1** proves conditionally on ETG/ATG that for EVERY automaton with a permutation letter (including $\mathcal C_n$, `CPR4`, and `Kari6`),
  $$H\bigl(\mathcal T_{\mathcal A}^{(L)}\bigr) \ge \|x_{\text{in}} - x_{\text{out}}\|\log n, \qquad P_\lambda\bigl(\mathcal T_{\mathcal A}^{(L)}\bigr) \ge \|x_{\text{in}} - x_{\text{out}}\|\log n \qquad \forall L \ge 0.$$
- Even on $\mathcal C_3$ ($\operatorname{rt} = 4$), $H(\mathcal T_{\mathcal C_3}^{(L)}) \ge \|x_{\text{in}} - x_{\text{out}}\|\log 3$ holds identically for $L = 0, 1, 2, 3, 4, \dots$.

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
ATG/ETG spectral functionals have **max-rank polarity**: $\Pi(\sum_w M_w \otimes e_w)$ is lower-bounded by the **highest-rank** slice $M_w$, whereas the Černý problem asks for the **lowest-rank** ($\operatorname{rank} = 1$) slice! To use ATG/ETG monotonicity for synchronization, one must either (a) annihilate high-rank slices before applying $\Pi$ (as in `F04`), or (b) invert the encoding so that synchronization *creates* a full-rank / all-ones structure (leading directly to our **Tensor-Krylov Hierarchy** in Note 03).

## 6. Additional Conditions Under Which the Route May Revive
- If one replaces $\mathcal T_{\mathcal A}^{(L)}$ by an **annihilating-rank** tensor whose value *drops to zero* only on non-synchronizing words and equals a shared diagonal *only* on synchronizing words (see `F04`), monotonicity polarity aligns with existential witness search.
- For automata with **no permutation letters** (every letter strictly contracts rank), the floor $\|x_{\text{in}} - x_{\text{out}}\|\log n$ disappears at $L \ge 1$, though the max-rank slice over $\Sigma^L$ still dominates over rank-$1$ slices.
