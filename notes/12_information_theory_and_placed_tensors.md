# 12. Information Theory, Rényi-2 Fiber Entropy, and Placed-Tensor Networks

This note links the Exterior-Square Positivity framework (Note 04) to **Rényi-2 fiber entropy**, translates the $K_{p, p}$ **Shearer / Loomis–Whitney entropy contraction** of `cerny-direct-attack` into OpenAI ETG/ATG mean-width and cone-tap inequalities, and investigates **state-compressed 3-site triple-merge tensors** designed to bypass Failure Log `F04`.

---

## 1. Exact Rényi-2 Fiber Entropy Identity & Spectral Jensen Bound

For any word $w \in \Sigma^*$ on a complete DFA $\mathcal A = (Q, \Sigma, \delta)$ ($|Q| = n \ge 2$), let $f_q(w) := |w^{-1}(\{q\})|$ be the fiber sizes and $p_q(w) := f_q(w) / n$ the backward pushforward probability distribution of the uniform distribution on $Q$. Define the **Shannon** and **Rényi-2** fiber entropies of $w$:
$$H_1(w) := -\sum_{q : f_q(w) > 0} \frac{f_q(w)}{n}\log\frac{f_q(w)}{n}, \qquad H_2(w) := -\log\sum_{q \in Q} \left(\frac{f_q(w)}{n}\right)^2.$$
Note that $w$ is synchronizing iff $H_1(w) = H_2(w) = 0$.

**Theorem 12.1 [Proved Unconditionally] (Exact Rényi-2 Exterior Identity & Spectral Jensen Bound).**
1. For every word $w \in \Sigma^*$:
   $$H_2(w) = -\log\left(1 - \frac{2}{n^2}\bigl\|\bigwedge\nolimits^2 M_w\bigr\|_F^2\right).$$
2. Taking the uniform expectation over $w \in \Sigma^L$ ($k = |\Sigma|$), by monotonicity of Rényi entropy ($H_1 \ge H_2$) and Jensen's inequality on $-\log(\cdot)$:
   $$\mathbb E_{w \in \Sigma^L}[H_1(w)] \;\ge\; \mathbb E_{w \in \Sigma^L}[H_2(w)] \;\ge\; -\log\left(1 - \frac{2}{n^2 k^L} \mathbf 1^T B_2^L \mathbf 1\right).$$
   In particular, for any synchronizing DFA, $\mathbb E_{w \in \Sigma^L}[H_2(w)]$ decays at least as fast as $O(L^{m-1}\rho_2(\mathcal A)^L)$? Wait: the *lower bound* decays at rate $\frac{2}{n^2 k^L}\mathbf 1^T B_2^L \mathbf 1 = \Theta(L^{m-1}\rho_2(\mathcal A)^L)$ as $L \to \infty$ (showing expected entropy remains bounded below by the pair-contraction rate up to the mixing scale $(1 - \rho_2)^{-1}$!).

*Proof.*
1. Because $\sum_{q \in Q} f_q(w) = n$, squaring gives
   $$n^2 = \Bigl(\sum_{q \in Q} f_q(w)\Bigr)^2 = \sum_{q \in Q} f_q(w)^2 + 2 \sum_{q_1 < q_2} f_{q_1}(w) f_{q_2}(w) = \sum_{q \in Q} f_q(w)^2 + 2 e_2\bigl(f_0(w), \dots, f_{n-1}(w)\bigr).$$
   By Note 04 Theorem 4.2, $e_2(f_0(w), \dots, f_{n-1}(w)) = \|\bigwedge^2 M_w\|_F^2$. Dividing by $n^2$ gives $\sum_q (f_q(w)/n)^2 = 1 - \frac{2}{n^2}\|\bigwedge^2 M_w\|_F^2$, and taking $-\log$ yields the identity.
2. By Jensen's inequality for the concave function $\log$ (so $H_1(w) \ge H_2(w)$ pointwise), and then Jensen's inequality for the convex function $x \mapsto -\log(1 - x)$ over uniform $w \in \Sigma^L$,
   $$\mathbb E[H_2(w)] = \mathbb E\Bigl[-\log\Bigl(1 - \frac{2}{n^2}\|\bigwedge\nolimits^2 M_w\|_F^2\Bigr)\Bigr] \ge -\log\Bigl(1 - \frac{2}{n^2}\mathbb E\bigl[\|\bigwedge\nolimits^2 M_w\|_F^2\bigr]\Bigr).$$
   By Note 04 Theorem 4.2, $\sum_{w \in \Sigma^L} \|\bigwedge^2 M_w\|_F^2 = \mathbf 1^T B_2^L \mathbf 1$. $\square$

**[Computational Evidence]** (`experiments/results/conic_margin_and_entropy.json`):
Verified to machine precision for `Cerny_3` ($L = 1..5$), `Cerny_4` ($L = 1..6$), and `CPR4` ($L = 1..6$). For example, on `Cerny_4` at $L = 6$: $\mathbb E[H_1] = 0.87059 > \mathbb E[H_2] = 0.81904 > 0.78596$ (Jensen $B_2^L$ bound).

---

## 2. Dictionary: Shearer / Loomis–Whitney Entropy Contraction vs. ETG/ATG Cone Taps

In `cerny-direct-attack` (`PROOF.md#direct-attack-rv26-structural-reductions`, `ENT1–CP1`), one of the sharpest results proves that for a simple synchronizing DFA with local group $C_p$ ($p \ge 3$ prime), the set of core image $p$-tuples $\Lambda$ obeys the subquadratic packing bound
$$|\Lambda| \le P_p(n) = \frac{n^{1 + \log_p 2} - n}{p}$$
(forcing $\operatorname{rt}(\mathcal A) < n^{2 + \log_p 2}/(p(p-1))$ and eliminating $C_3$ from cubic asymptotics!). Its proof rests on the **$K_{p, p}$ entropy contraction inequality**: for any joint distribution $(I, V)$ supported on two $p$-element blocks in a $K_{p, p}$-avoiding bipartite core incidence,
$$H(I, V) \le \frac{1 + \log_p 2}{p}\sum_{r=0}^{p-1} H(I + r V)$$
(where $I + r V$ are the $p$ linear projections over $\mathbb F_p$, proved via **Shearer's / Loomis–Whitney** submodularity!).

**Structural Connection to OpenAI ETG/ATG (Note 01 §1.4):**
In OpenAI's *Simultaneous Adelic Comparison* (Dec 14, 2026, Propositions B.2 & B.5), **cone-tap bounds** and **sector widths** $W_I(S)$ generalize **Shearer's inequality / submodular entropy projections** to arbitrary placed tensors! Specifically:
- Placing the random variables $(I, V, I + V, \dots, I + (p-1)V)$ as legs of an empirical distribution tensor at $p + 2$ sites on a polygon in $\mathbb R^2$, each projection $(I, V) \mapsto I + r V$ is a linear restriction (over $\mathbb F_p$);
- In ETG/ATG, a shared label / empirical joint distribution with flat marginals has price bounded by the **entropic cone-tap functional** $(W_I(A \cup B) - W_I(A))\operatorname{Ent}(f)$, which specializes to Shearer-type sum-of-marginal-entropy bounds for finite fields $\mathbb F_p$!
- **Key difference**: `ENT1–CP1` works directly in Shannon entropy on a *single* concrete random pair $(I, V)$ inside the $K_{p, p}$-free core incidence geometry (requiring no asymptotic tensor power $Y^{\otimes N}$ and remaining **[Proved Unconditionally]**), whereas ETG/ATG lifts such submodular inequalities to general multilinear tensors over $\overline{\mathbb Q}$ and $\mathbb Z_p$.

---

## 3. State-Compressed 3-Site Triple-Merge Tensors (Bypassing `F04`)

In Failure Log `F04`, placing $3$ copies of the **word** $w \in \Sigma^L$ on a triangle hit an insurmountable barrier: word entropy $L \log|\Sigma| = \Theta(n^2)$ overwhelms the state-space output $O(\log n)$. To bypass `F04`, we replace word indices by **state indices** via the **horizon-$h$ triple-merge indicator tensor**:
$$T_h^{(3)} := \sum_{\substack{x, y, z \in Q \\ \{x, y\}, \{y, z\}, \{x, z\} \notin E(P_h)}} e_x \otimes e_y \otimes e_z \;\in\; (\mathbb Z^n)^{\otimes 3},$$
placed on an equilateral triangle $\{p_1, p_2, p_3\} \subset \mathbb R^2$ of side length $1$ (so $W(\{p_1, p_2, p_3\}) = \frac{3}{2}$, whereas each 2-site cut has width $1$).

- **Word-entropy barrier bypassed:** $T_h^{(3)}$ has dimension $n \times n \times n$ (independent of $|\Sigma|^L$!) and encodes all **non-mergeable triangles** (size-3 independent sets of $P_h$, i.e. 2-faces of the merge-independence complex $\Delta_h(\mathcal A)$ from Note 06!).
- **Why does $T_h^{(3)}$ still encounter a barrier for bounding $\operatorname{rt}(\mathcal A)$?**
  1. For any $h < \operatorname{diam}(P)$, every edge $\{x, y\} \notin E(P_h)$ contributes $e_x \otimes e_x \otimes e_y$ if diagonal pairs were allowed, AND even on distinct triples $(x, y, z)$, $T_h^{(3)}$ contains the full $s$-clique of any $h$-safe $s$-set $S \in \Delta_h(\mathcal A)$ (which only has diagonal subrank $\le s$ if $S$ is partitioned, wait: $\sum_{x \ne y \ne z \in S} e_x \otimes e_y \otimes e_z$ has border rank $O(1)$! Wait: $\mathbf 1_S^{\otimes 3} = \sum_{x, y, z \in S} e_x \otimes e_y \otimes e_z$ is rank $1$, and subtracting diagonals gives a tensor of tensor rank $\le 4$!).
  2. Even worse, when $h$ is fixed ($h \ll \operatorname{rt}(\mathcal A)$), $T_h^{(3)}$ has **low** tensor rank on large cliques (the exact opposite polarity of a large shared diagonal $D_{\{p_1, p_2, p_3\}}(q)$!). See [Failure Log F05](../failure_logs/F05_state_compressed_3site_tensor.md).

This clarifies precisely what is needed for Problem 4 in Note 05: a genuinely useful 3-site ATG/ETG tensor for automata must have **high diagonal subrank** on obstructions (or encode the *non-edges* / *distinct equivalence classes* so that a large independent set creates a large shared label $D_3(s)$ rather than a low-rank $\mathbf 1_S^{\otimes 3}$!).
