# 15. Automaton-Native Arithmetic Tensor Geometry

Failure Logs `F01`, `F04`, and `F05` diagnosed why two natural placed-tensor encodings of automata fail to trigger OpenAI ETG/ATG's multi-site half-perimeter excess:
- **Word-sum tensors** $\mathcal T_{\mathcal A}^{(L)} = \sum_{w \in \Sigma^L} M_w \otimes e_w$ (`F01`, `F04`) suffer both max-rank polarity inversion on synchronizing words and an $L\log|\Sigma| = \Theta(n^2)$ word-entropy barrier.
- **State-compressed 3-site indicator tensors** $T_h^{(3)} = \sum_{\text{indep }(x,y,z)} e_x \otimes e_y \otimes e_z$ (`F05`) collapse on an $h$-safe $s$-set $S \in \Delta_h(\mathcal A)$ to a dense $s^3$-block of rank $O(1)$ ($\mathbf 1_S^{\otimes 3}$), inverting the sunflower diagonal polarity.

In this note, we introduce an **automaton-native placed tensor** that completely reverses `F05`'s polarity on safe sets and bridges OpenAI ATG's adelic comparison directly to Rényi-2 fiber entropy, Smith Normal Form deficits, and `ENT1–CP1` Shearer submodularity.

---

## 1. Multi-Word Orbit Tensors & Right-Cayley Monotonicity

Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n$ states. Denote the $r$-site **state identity diagonal tensor** by
$$\Delta_Q^{(r)} := \sum_{x \in Q} e_x^{\otimes r} \;\in\; (\mathbb Z^n)^{\otimes r}.$$
Given any $r$-tuple of words $\mathbf w = (w_1, \dots, w_r) \in (\Sigma^*)^r$, define the **$r$-site Multi-Word Orbit Tensor**
$$\Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r) := (M_{w_1} \otimes \cdots \otimes M_{w_r})\Delta_Q^{(r)} = \sum_{x \in Q} \bigotimes_{j=1}^r e_{\delta(x, w_j)} \;\in\; (\mathbb Z^n)^{\otimes r},$$
placed at $r$ distinct sites $\{p_1, \dots, p_r\} \subset \mathbb R^2$ (for $r = 3$, a unit equilateral triangle with $W(\{p_1, p_2, p_3\}) = \frac{3}{2}$).

**Theorem 15.1 [Proved Unconditionally + Conditional ETG/ATG] (Right-Cayley Monotonicity & Polarity Reversal on Safe Sets).**
1. *(Right-Cayley monotonicity)* For any word extensions $w_j \mapsto w_j u_j$ ($u_j \in \Sigma^*$),
   $$\Delta_{\mathcal A}^{(r)}(w_1 u_1, \dots, w_r u_r) = (M_{u_1} \otimes \cdots \otimes M_{u_r})\Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r)$$
   is an **integral single-site linear restriction** of $\Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r)$ (since each $M_{u_j} \in \{0, 1\}^{n \times n}$ has valuation $\ge 0$ at every prime). Consequently, under every ETG/ATG functional $\Pi$ (Definition 1.2 of Note 01), $\Pi\bigl(\Delta_{\mathcal A}^{(r)}(w_1 u_1, \dots, w_r u_r)\bigr) \le \Pi\bigl(\Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r)\bigr)$.
2. *(Polarity reversal on $h$-safe sets)* Let $S \in \Delta_h(\mathcal A)$ be an $h$-safe $s$-set ($|S| = s$), and let $w_1, w_2, w_3 \in \Sigma^{\le h}$ be any three words of length $\le h$. Then the restriction $\Delta_S^{(3)}(w_1, w_2, w_3) := \sum_{x \in S} e_{x w_1} \otimes e_{x w_2} \otimes e_{x w_3}$ is a **generalized diagonal tensor** supported on the three $s$-element image slices $S w_1, S w_2, S w_3 \subseteq Q$, and is **isomorphic (by independent local bijections on the three tensor factors)** to the shared diagonal tensor $D_{\{p_1, p_2, p_3\}}(s) = \sum_{j=1}^s e_j^{\otimes 3}$, which achieves maximal ETG/ATG geometric price
   $$H\bigl(\Delta_S^{(3)}(w_1, w_2, w_3)\bigr) = \frac{3}{2}\log s.$$
   Conversely, if $w_1 = w_2 = w_3 = w_0$ is a synchronizing word ($Q w_0 = \{q\}$), then $\Delta_{\mathcal A}^{(3)}(w_0, w_0, w_0) = n\, e_q^{\otimes 3}$ has tensor rank $1$ and geometric price $H = 0$ (and $\Pi_v = -\mathrm{val}_v(n)$).

*Proof.*
1. By $M_{w u} = M_u M_w$ (`Note 00`), $(M_{w_1 u_1} \otimes \cdots \otimes M_{w_r u_r})\Delta_Q^{(r)} = (M_{u_1} \otimes \cdots \otimes M_{u_r})(M_{w_1} \otimes \cdots \otimes M_{w_r})\Delta_Q^{(r)}$. Each $M_{u_j}$ is a $\{0, 1\}$-matrix acting at site $p_j$ alone, hence an admissible integral single-site restriction under Definition 1.2.
2. Since $S$ is $h$-safe and $|w_j| \le h$, the map $x \mapsto x w_j$ is a bijection $S \xrightarrow{\sim} S w_j$ for each $j \in \{1, 2, 3\}$. Extending each bijection $S w_j \xrightarrow{\sim} \{1, \dots, s\}$ independently on the three coordinate spaces $Q$ shows that $\Delta_S^{(3)}(w_1, w_2, w_3)$ is a generalized diagonal tensor locally permutation-isomorphic (via three independent permutations in $\mathfrak S_Q^3$) to $D_{\{p_1, p_2, p_3\}}(s)$, whose ETG/ATG price is $W(\{p_1, p_2, p_3\})\log s = \frac{3}{2}\log s$ (Note 01 §1.1). For a reset word $w_0$, $\delta(x, w_0) = q$ for all $x \in Q$, giving $n\, e_q^{\otimes 3}$ of rank $1$. $\square$

> **Critical Boundary Observation ([Failure Log F08](../failure_logs/F08_non_fiber_aligned_orbit_subrank.md)):** While $\Delta_S^{(3)}(w_1, w_2, w_3)$ itself has maximal diagonal subrank $s$ (reversing `F05`), extracting $\Delta_S^{(3)}$ from the full-state tensor $\Delta_{\mathcal A}^{(3)}(w_1, w_2, w_3)$ via **single-site** linear projections requires $S$ to be **fiber-aligned** with at least one $w_j$ (i.e. $S = w_j^{-1}(T)$ for some $T \subseteq Q w_j$). When $S$ splits across fibers of $w_1, w_2, w_3$, single-site restrictions cannot kill $Q \setminus S$ without altering $S$. See Failure Log `F08` for the exact fiber-alignment obstruction and its connection to `ENT1–CP1`.

---

## 2. The Diagonal Adelic–Rényi-2 Fiber-Entropy Chain

Consider the equal-word diagonal tensor $\Delta_{\mathcal A}^{(r)}(w, \dots, w) = \sum_{q \in Qw} f_q(w)\, e_q^{\otimes r}$, where $f_q(w) = |w^{-1}(\{q\})| \ge 1$ for $q \in Qw$ and $\sum_{q \in Qw} f_q(w) = n$. For any $\alpha > 0$, define the **global $p$-adic fiber-divisibility deficit** of $w$:
$$\mathcal D_{\text{arith}}^{(\alpha)}(w) := \sum_{p \text{ prime}} \log \frac{|Qw|}{\sum_{q \in Qw} |f_q(w)|_p^\alpha}.$$
(This sum has finitely many nonzero terms: only primes $p$ dividing at least one fiber size $f_q(w)$ contribute.)

**Theorem 15.2 [Proved Unconditionally + Conditional ATG Bridge] (Diagonal Adelic–Rényi-2 Fiber-Entropy Chain).**
For every complete DFA $\mathcal A$ on $n$ states, every word $w \in \Sigma^*$ with image size $m = |Qw| \ge 1$ and Rényi-2 fiber entropy $H_2(w) = -\log\sum_{q \in Qw}(f_q(w)/n)^2$, and every $\alpha > 0$:
1. *(Unconditional inequality chain)*
   $$\mathcal D_{\text{arith}}^{(\alpha)}(w) \;\le\; \frac{\alpha}{|Qw|} \sum_{q \in Qw} \log f_q(w) \;\le\; \alpha \log\frac{n}{|Qw|} \;\le\; \alpha\Bigl(\log n - \frac{1}{2}H_2(w) - \frac{1}{2}\log|Qw|\Bigr).$$
2. *(Exact equality cases)*
   - On any **permutation word** ($|Qw| = n$, all $f_q = 1$), all four quantities equal $0$.
   - Whenever **all nonempty fibers have equal size** ($f_q(w) = n/m$ for all $q \in Qw$), all four quantities are **identical** and equal $\alpha \log(n/m)$; in particular, on any **reset word** ($|Qw| = 1$, $f_q = n$, $H_2 = 0$), all four equal $\alpha \log n$.
3. **[Proved Conditionally on OpenAI ATG]** Placing $\Delta_{\mathcal A}^{(r)}(w, \dots, w)$ on $S \subset \mathbb R^2$ of half-perimeter $W = W(S) > 0$, its geometric cost is $H = W\log|Qw|$, its archimedean Frobenius height is $h_\infty = \frac{1}{2}\log\sum_{q \in Qw} f_q(w)^2 = \log n - \frac{1}{2}H_2(w)$, and at scale $\lambda = \alpha W$ its local $p$-adic price satisfies $P_{\lambda, p} = \operatorname{soft}_W\bigl(-\alpha W \operatorname{ord}_p(f_q)\log p : q \in Qw\bigr) = W \log \sum_{q \in Qw} |f_q(w)|_p^\alpha$, so $\mathcal D_{\text{arith}}^{(\alpha)}(w) = \frac{1}{W}\sum_p (H - P_{\lambda, p})$—meaning Theorem 15.2(1) gives an **unconditional sharpening** of OpenAI's Simultaneous Adelic Comparison (`thm:A3`) on all diagonal orbit tensors.

*Proof.*
1. For the first inequality, concavity of $\log$ gives at every prime $p$:
   $$\log\frac{m}{\sum_{q \in Qw} p^{-\alpha \operatorname{ord}_p(f_q)}} = -\log\left(\frac{1}{m}\sum_{q \in Qw} p^{-\alpha \operatorname{ord}_p(f_q)}\right) \le \frac{\alpha}{m}\sum_{q \in Qw} \operatorname{ord}_p(f_q)\log p.$$
   Summing over all primes $p$ yields $\sum_p \log(\cdots) \le \frac{\alpha}{m}\sum_{q \in Qw} \log f_q(w)$ by unique prime factorization.
   For the second inequality, concavity of $\log$ on $\{f_q(w)\}_{q \in Qw}$ gives $\frac{1}{m}\sum_{q \in Qw} \log f_q(w) \le \log\bigl(\frac{1}{m}\sum_{q \in Qw} f_q(w)\bigr) = \log(n/m)$.
   For the third inequality, Cauchy–Schwarz on $(f_q)_{q \in Qw}$ gives $\sum_{q \in Qw} f_q^2 \ge \frac{1}{m}(\sum_{q \in Qw} f_q)^2 = \frac{n^2}{m}$. Dividing by $n^2$ and taking $-\log$ gives $H_2(w) \le \log m$, hence $\frac{1}{2}H_2(w) + \frac{1}{2}\log m \le \log m$, i.e. $\log(n/m) \le \log n - \frac{1}{2}H_2(w) - \frac{1}{2}\log m$.
2. When all $f_q = n/m$, $\operatorname{ord}_p(f_q)$ is constant across $q \in Qw$, making Jensen's inequality in step 1 an equality, AM–GM an equality, and Cauchy–Schwarz an equality ($H_2 = \log m$).
3. By OpenAI Dec 14 Definition 1.2, a diagonal tensor $\sum_{q \in Qw} f_q e_q^{\otimes r}$ is a direct sum of scalar-multiplied rank-1 terms $f_q e_q^{\otimes r}$, each having local valuation $-\alpha W \operatorname{ord}_p(f_q)\log p$ at scale $\lambda = \alpha W$ and $H(e_q^{\otimes r}) = 0$, so direct-sum $\operatorname{soft}_W$ yields $P_{\lambda, p} = W \log \sum_q |f_q|_p^\alpha$ and $H = W\log m$. $\square$

---

## 3. Two-Word Bipartite Fiber-Intersection Adelic Comparison & Modular Rank Drops

Passing from $r = 1$ word to **$r = 2$ distinct words** $(u, v)$ turns the orbit tensor into a **bipartite fiber-intersection matrix**:
$$\Delta_{\mathcal A}^{(2)}(u, v) = M_u M_v^T \in \mathbb Z_{\ge 0}^{n \times n}, \qquad \bigl(M_u M_v^T\bigr)_{i, j} = \bigl|u^{-1}(\{i\}) \cap v^{-1}(\{j\})\bigr|.$$
By `Prop F.1`, every single word matrix $M_w$ has $\operatorname{rank}_K(M_w) = |Qw|$ independent of the field $K$. By contrast, the **two-word intersection matrix** $M_u M_v^T$ exhibits genuine arithmetic variation across fields!

**Theorem 15.3 [Proved Unconditionally] (Bipartite Fiber-Intersection Adelic Comparison & Modular Rank Drops).**
Let $u, v \in \Sigma^*$ be any two words on $\mathcal A$, and put $T = M_u M_v^T$ of rank $q = \operatorname{rank}_{\mathbb Q}(T) \ge 1$ with nonzero Smith invariant factors $d_1 \mid \cdots \mid d_q$.
1. *(Joint Rényi-2 entropy & Frobenius height)* Defining the joint fiber Rényi-2 entropy $H_2(Xu, Xv) := -\log \sum_{i, j} \bigl(\frac{T_{i,j}}{n}\bigr)^2$, one has $\|T\|_F = n e^{-H_2(Xu, Xv)/2}$.
2. *(Sharpened two-word adelic comparison)* For every $\lambda > 0$,
   $$\sum_{p \text{ prime}} \log\frac{q}{\sum_{j=1}^q |d_j|_p^\lambda} \;\le\; \lambda\log n - \frac{\lambda}{2}H_2(Xu, Xv) - \frac{\lambda}{2}\log q.$$
3. *(Genuine modular rank drops $\operatorname{rank}_{\mathbb F_p}(M_u M_v^T) < \operatorname{rank}_{\mathbb Q}(M_u M_v^T)$)* Unlike single words $M_w$, two-word intersection matrices of strongly connected synchronizing DFAs can exhibit coupled circulant / Hadamard rank drops modulo primes $p$: on the $6$-state $3$-letter strongly connected synchronizing DFA (`coupled_circulant_rankdrop_n6`, $\operatorname{rt} = 7$), $M_{a_0} M_{a_1}^T$ has nonzero block $\begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix}$, giving $\operatorname{SNF} = (1, 1, 2)$, $\operatorname{rank}_{\mathbb Q}(M_{a_0} M_{a_1}^T) = 3$, and $\operatorname{rank}_{\mathbb F_2}(M_{a_0} M_{a_1}^T) = 2 < 3$.

*Proof.*
1. $\|T\|_F^2 = \sum_{i,j} T_{i,j}^2 = n^2 e^{-H_2(Xu, Xv)}$.
2. Direct substitution of $\|T\|_F = n e^{-H_2(Xu, Xv)/2}$ into Proposition 1.1 (Note 01).
3. Direct verification (`src/automaton_atg.py` and Suite 20 of `src/verify_theorems.py`): $\det \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} = 2$, so its $\mathbb F_2$-rank drops from $3$ to $2$. $\square$

---

## 4. Multi-Site Entropic Submodularity & Automaton Cone-Tap Functional

Let $X$ be a uniformly random state in $Q$. For any $r$-tuple of words $(w_1, \dots, w_r)$, define the **multi-word random vector** $(Y_1, \dots, Y_r) := (X w_1, \dots, X w_r)$ whose joint probability mass function is $n^{-1} \Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r)$.

**Theorem 15.4 [Proved Unconditionally] (Automaton Multi-Word Shearer & Half-Perimeter Inequalities).**
1. *(3-word triangle half-perimeter inequality)* For any three words $w_1, w_2, w_3 \in \Sigma^*$ on any complete DFA $\mathcal A$,
   $$H_1(X w_1, X w_2, X w_3) \;\le\; \frac{1}{2}\Bigl(H_1(X w_1, X w_2) + H_1(X w_2, X w_3) + H_1(X w_1, X w_3)\Bigr).$$
   More generally, for any $(p+2)$-word placement where two words $(w_0, w_1)$ determine the remaining $p$ words $w_{r+2} = \psi_r(w_0, w_1)$ via the `ENT1–CP1` affine/bipartite incidence structure of `cerny-direct-attack` (specifically, a $K_{p, p}$-avoiding bipartite core incidence over $\mathbb F_p$ in which $(X w_0, X w_1)$ is reconstructed up to a $2$-to-$1$ ambiguity from $(X w_2, \dots, X w_{p+1})$ via coordinatewise projections satisfying the `ENT1–CP1` rank/collision assumptions, Note 12 §2), the OpenAI cone-tap bound specializes unconditionally to
   $$H_1(X w_0, X w_1) \le \frac{1 + \log_p 2}{p}\sum_{r=0}^{p-1} H_1(X w_{r+2}).$$
2. *(Monotonicity under suffix extensions)* For any suffix $u_j \in \Sigma^*$, $H_1(X w_1 u_1, \dots, X w_r u_r) \le H_1(X w_1, \dots, X w_r)$ and $H_2(X w_1 u_1, \dots, X w_r u_r) \le H_2(X w_1, \dots, X w_r)$.

*Proof.*
1. The first inequality is Shearer's lemma applied to the uniform $2$-cover $\{\{1,2\}, \{2,3\}, \{1,3\}\}$ of $\{1,2,3\}$ (each coordinate covered twice), matching the half-perimeter $\frac{3}{2}$ of the unit triangle in ETG/ATG. The second is the unconditional `ENT1–CP1` contraction of `cerny-direct-attack` (Note 12 §2) realized on the empirical orbit distribution of $(w_0, w_1, w_2, \dots, w_{p+1})$.
2. Applying deterministic maps $y_j \mapsto y_j u_j$ on each coordinate cannot increase either Shannon entropy $H_1$ or Rényi-2 entropy $H_2$ (since collision probability $\sum_{\mathbf z} p(\mathbf z)^2$ is nondecreasing under coarse-graining: $(\sum a_i)^2 \ge \sum a_i^2$ for $a_i \ge 0$). $\square$
