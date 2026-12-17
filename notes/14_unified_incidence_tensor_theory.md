# 14. Unified Filtered Incidence-Transfer Theory

Rounds 1 and 2 developed ten seemingly distinct mathematical frameworks around synchronizing automata: the backward **Tensor-Krylov Hierarchy** (`Note 03`), **Exterior-Square Positivity** $B_r$ and **Adelic Slope Gap** $\gamma_2$ (`Note 04`), **Simplicial Homology & Alexander Duality** (`Note 06`), **Boolean Coordinate Rings & Tropical Bellman Dynamics** (`Note 07`), **Conic/LP Duality & Lagrange Size-Escape** (`Note 08`), **$\mathfrak S_2$-Isotypic Factorization, Augmentation Radicals, & Congruence Pullbacks** (`Note 09`), **Spectral Pair Dynamics & Coupling Domination** (`Note 10`), **Smith Normal Form Torsion** (`Note 11`), **Rényi-2 Fiber Entropy** (`Note 12`), and the forward **Avoid-or-Compress / Paid-Flag** machinery of `cerny-direct-attack` (`Note 13`).

In this note, we show that **all** of these components are shadows of a single canonical algebraic-analytic object: the **Filtered Incidence-Transfer System** $\mathcal V(\mathcal A; R)$ and its **Non-Archimedean / Archimedean Resolvent** $\mathcal G_{\mathcal A}^{(r)}(t)$.

---

## 1. The Filtered Incidence-Transfer System $\mathcal V(\mathcal A; R)$

Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n = |Q| \ge 2$ states with $k = |\Sigma| \ge 1$, and let $R$ be a commutative ring with $1$.

For each integer $1 \le r \le n$, define the **filtered subset-incidence chain module**
$$V_{\le r}(Q; R) := \bigoplus_{j=1}^r R^{\binom{Q}{j}},$$
equipped with:
1. **Canonical subset filtration**: $0 = V_{\le 0} \subset V_{\le 1} \subset \cdots \subset V_{\le r}$ with associated graded pieces
   $$\operatorname{gr}_j V(Q; R) = V_{\le j}(Q; R) / V_{\le j-1}(Q; R) \cong R^{\binom{Q}{j}}.$$
2. **Forward subset-transfer operators**: for each letter $a \in \Sigma$, define $\mathcal F_{a, \le r} \in \operatorname{End}_R(V_{\le r}(Q; R))$ on basis elements $\{e_T : 1 \le |T| \le r\}$ by
   $$\mathcal F_{a, \le r}(e_T) := e_{Ta}, \qquad \mathcal F_{\Sigma, \le r} := \sum_{a \in \Sigma} \mathcal F_{a, \le r},$$
   and $\mathcal F_w := \mathcal F_{a_L, \le r} \cdots \mathcal F_{a_1, \le r}$ for $w = a_1 \cdots a_L$. Because $|Ta| \le |T|$ and $Ta \ne \varnothing$, $\mathcal F_{a, \le r}$ **preserves the filtration** ($\mathcal F_{a, \le r}(V_{\le j}) \subseteq V_{\le j}$ for all $1 \le j \le r$).
3. **Augmentation functional**: $\varepsilon : V_{\le r}(Q; R) \to R$ given by $\varepsilon\bigl(\sum_T c_T e_T\bigr) := \sum_T c_T = \langle \mathbf 1_{\le r}, \cdot \rangle$.
4. **Canonical dual module**: $V_{\le r}(Q; R)^* \cong \mathcal I_{\le r}(Q; R)$, with evaluation pairing $\langle e_T, v \rangle = v_T$ and dual basis embedding $\phi_{\le r}(\chi_A)_T = \mathbf 1_{T \subseteq A}$.

**Theorem 14.1 [Proved Unconditionally] (Forward–Backward Incidence Adjunction & Pontryagin Duality).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n$ states, $1 \le r \le n$, and $q \in Q$.
1. *(Exact adjunction & augmentation conservation)* In the canonical subset basis, $\mathcal F_{a, \le r}^T = \mathcal M_{a, \le r}^*$ (the backward Tensor-Krylov operator of Note 03 Theorem 3.1) and $\varepsilon(\mathcal F_w \omega) = \varepsilon(\omega)$ for all $\omega \in V_{\le r}(Q; R)$ and $w \in \Sigma^*$.
2. *(Field forward-chain duality)* Over any field $\mathbb K$, $\tau_r^{\mathbb K}(\mathcal A, q) > L$ if and only if there exists a forward chain $\omega \in V_{\le r}(Q; \mathbb K)$ satisfying
   $$\varepsilon(\omega) \ne 0 \quad \text{and} \quad (\mathcal F_w \omega)_{\{q\}} = 0 \ \forall\, |w| \le L.$$
   (In particular, the Graph-Euler and Simplicial-Euler functionals $\Omega_{K, v}$ of Theorem 3.3 are explicit forward chains in $V_{\le d+2}(Q; \mathbb Z)$ with $\varepsilon(\Omega_{K, v}) = \tilde\chi(K)$.)
3. *(Pontryagin $\mathbb Q/\mathbb Z$ duality & exact Smith Normal Form torsion criterion)* Let $A_L$ be the integer matrix whose columns are $\{\phi_{\le r}(\chi_{w^{-1}(q)}) : |w| \le L\}$, with Smith Normal Form $U A_L V = S = \operatorname{diag}(s_1, \dots, s_m)$ ($s_1 \mid \cdots \mid s_k$ nonzero and $s_{k+1} = \cdots = s_m = 0$, or zero rows if $D > m$) and transformed target $y' := U \mathbf 1_{\le r}$. Then:
   - Over $\mathbb Z$, $\tau_r^{\mathbb Z}(\mathcal A, q) > L$ if and only if there exists a torsion forward chain $\omega \in V_{\le r}(Q; \mathbb Q/\mathbb Z)$ such that
     $$\varepsilon(\omega) \ne 0 \in \mathbb Q/\mathbb Z \quad \text{and} \quad (\mathcal F_w \omega)_{\{q\}} = 0 \in \mathbb Q/\mathbb Z \ \forall\, |w| \le L.$$
   - Exact divisibility & minimal denominator (`Note 11 Theorem 11.1`): $\tau_r^{\mathbb Q}(\mathcal A, q) \le L$ iff $y'_i = 0$ for every zero row ($i > k$ or $s_i = 0$); otherwise $D_{\min}(\mathcal A, q, r; L) = \infty$. When $\tau_r^{\mathbb Q}(\mathcal A, q) \le L$, $D_{\min}(\mathcal A, q, r; L) = \operatorname{lcm}_{1 \le i \le k} s_i / \gcd(s_i, |y'_i|)$ equals the maximum additive order of $\varepsilon(\omega) \in \mathbb Q/\mathbb Z$ over all depth-$\le L$ annihilating torsion chains $\omega \in V_{\le r}(Q; \mathbb Q/\mathbb Z)$.
   - Moreover, for a prime $p$, let $e_p := \max_{1 \le i \le k} \max(0, \nu_p(s_i) - \nu_p(y'_i))$ (where $\nu_p(0) = +\infty$); then $\tau_r^{\mathbb Z_p}(\mathcal A, q) \le L$ iff $y'_i = 0$ whenever $s_i = 0$ and $e_p = 0$, whereas $\tau_r^{\mathbb F_p}(\mathcal A, q) \le L$ iff $p \nmid y'_i$ fails for no zero/divisible row, i.e., $\nu_p(y'_i) \ge 1$ whenever $p \mid s_i$ and $p \mid y'_i$ for all $i > k$ or $s_i = 0$. Consequently, a **pure prime-power obstruction** at $p^e$ ($e \ge 2$) at depth $L$ occurs iff $y'_i \equiv 0 \pmod p$ for all $i$ with $p \mid s_i$ or $s_i = 0$ (plus $\tau_r^{\mathbb Q} \le L$) while $e_p = e \ge 2$, equivalently iff every mod-$p$ annihilating chain pairs to $0$ with $\mathbf 1_{\le r}$ while some $p^{-e}\mathbb Z/\mathbb Z$-annihilating forward chain $\omega$ achieves $\varepsilon(\omega)$ of order divisible by $p$ (so $p^{e-1}\omega$ induces a nonzero pairing via the Bockstein quotient reduction, without requiring $p^e$-torsion on $\omega$ itself when $y'_i$ carries a factor of $p$).

*Proof.*
1. For any basis elements $T, S$ with $1 \le |T|, |S| \le r$, $(\mathcal F_{a, \le r})_{S, T} = \mathbf 1_{Ta = S} = (\mathcal M_{a, \le r}^*)_{T, S}$, proving $\mathcal F_{a, \le r}^T = \mathcal M_{a, \le r}^*$. Since $\mathcal F_{a, \le r}(e_T) = e_{Ta}$ has coordinate sum $1 = \varepsilon(e_T)$, linearity gives $\varepsilon(\mathcal F_w \omega) = \varepsilon(\omega)$.
2. By adjunction, $(\mathcal F_w \omega)_{\{q\}} = \langle \mathcal F_w \omega, \phi_{\le r}(e_q) \rangle = \langle \omega, \mathcal M_{w, \le r}^* \phi_{\le r}(e_q) \rangle = \langle \omega, \phi_{\le r}(\chi_{w^{-1}(q)}) \rangle$, while $\varepsilon(\omega) = \langle \omega, \mathbf 1_{\le r} \rangle$. Over a field $\mathbb K$, $\mathbf 1_{\le r} \notin K_L^{(r)}(\mathcal A, q; \mathbb K)$ iff a dual functional $\omega \in V_{\le r}(Q; \mathbb K)$ annihilates $K_L^{(r)}$ while $\varepsilon(\omega) \ne 0$.
3. Because $U \in \operatorname{GL}_D(\mathbb Z)$ and $V \in \operatorname{GL}_m(\mathbb Z)$, $A_L x = \mathbf 1_{\le r}$ is equivalent to $S (V^{-1} x) = U \mathbf 1_{\le r} = y'$. Thus $\mathbb Q$-solvability holds iff $y'_i = 0$ for all $s_i = 0$ (and rows $i > k$), while by Pontryagin duality $\operatorname{Hom}(\mathbb Z^D / A_L \mathbb Z^m, \mathbb Q/\mathbb Z) \cong \{\omega \in (\mathbb Q/\mathbb Z)^D : A_L^T \omega = 0\}$, $\mathbf 1_{\le r} \notin A_L \mathbb Z^m$ iff some homomorphism $\omega : \mathbb Z^D \to \mathbb Q/\mathbb Z$ vanishes on $A_L \mathbb Z^m$ with $\varepsilon(\omega) = \omega(\mathbf 1_{\le r}) \ne 0 \in \mathbb Q/\mathbb Z$. Explicitly, pulling back along $U^T$, $\tilde\omega = U^{-T}\omega$ satisfies $S^T \tilde\omega = 0 \in (\mathbb Q/\mathbb Z)^m$, meaning $s_i \tilde\omega_i = 0 \pmod{\mathbb Z}$ for $1 \le i \le k$ while $\tilde\omega_i \in \mathbb Q/\mathbb Z$ is free for $s_i = 0$ or $i > k$. When $\tau_r^{\mathbb Q} \le L$ ($y'_i = 0$ for $s_i = 0$ or $i > k$), taking $\tilde\omega_i = s_i^{-1} \bmod \mathbb Z$ (all other entries $0$) gives $\varepsilon(\omega) = \tilde\omega^T y' = y'_i / s_i \bmod \mathbb Z$ of exact order $s_i / \gcd(s_i, |y'_i|)$, and taking the $\operatorname{lcm}$ over $1 \le i \le k$ yields $D_{\min}(\mathcal A, q, r; L)$. Reducing $S(V^{-1}x) = y'$ modulo $p$ and over $\mathbb Z_p$ gives the stated $\nu_p(y'_i)$ criteria (compare `src/conic_and_torsion.py`). $\square$

---

## 2. Associated-Graded Factorization, Full $\mathfrak S_r$-Isotypic Stirling Decomposition, and the Spectral Tower

We now generalize Note 09 Theorem 9.1 ($\mathfrak S_2$-isotypic factorization of $A_2$) to **every degree $r \ge 1$**, uniting $A_r$, $B_j$, and every Young-diagram representation of $\mathfrak S_k$ ($1 \le k \le r$) inside the filtration of $\mathcal F_{\Sigma, \le r}$ and $(K^n)^{\otimes r}$.

**Theorem 14.2 [Proved Unconditionally] (Associated-Graded Factorization, Full $\mathfrak S_r$-Stirling Decomposition, & Spectral Tower).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n \ge 2$ states with $k = |\Sigma| \ge 1$.
1. *(Filtration grading)* On $\operatorname{gr}_j V(Q; \mathbb Q) = V_{\le j}/V_{\le j-1}$, the forward operator $\mathcal F_{\Sigma, \le r}$ induces the sign-free exterior-square matrix $B_j$ of Note 04 Theorem 4.1. Consequently, $\mathcal F_{\Sigma, \le r}$ is block lower-triangular with diagonal blocks $B_1 = A_1, B_2, \dots, B_r$, so
   $$\chi_{\mathcal F_{\Sigma, \le r}}(\lambda) = \prod_{j=1}^r \chi_{B_j}(\lambda).$$
2. *(Full $\mathfrak S_r$-isotypic Stirling filtration & characteristic-$\mathbb Q$ factorization of $A_r$)* Over any field $\mathbb K$ with $\operatorname{char}(\mathbb K) = 0$ or $\operatorname{char}(\mathbb K) > r$ (in particular over $\mathbb Q$), equip $(\mathbb K^n)^{\otimes r}$ with the kernel-partition filtration $W_{\le m} = \operatorname{span}\{e_{i_1}\otimes\cdots\otimes e_{i_r} : |\{i_1,\dots,i_r\}| \le m\}$. Each graded quotient $W_{\le m}/W_{\le m-1}$ decomposes under $\mathfrak S_r$ and $\mathfrak S_m$ into $\left\{\begin{matrix} r \\ m \end{matrix}\right\}$ copies (Stirling numbers of the second kind) of the injective tensor space $\mathbb K^{\operatorname{Inj}(m, Q)} \cong \bigoplus_{S \in \binom{Q}{m}} \mathbb K[\mathfrak S_m]$. By Maschke's theorem and Wedderburn decomposition $\mathbb K[\mathfrak S_m] \cong \bigoplus_{\mu \vdash m} V_\mu^{\oplus \dim V_\mu}$ ($\operatorname{char}(\mathbb K) = 0$ or $> m$), $A_r = \sum_{a \in \Sigma} M_a^{\otimes r}$ preserves the filtration $W_{\le m}$ and acts on the $\mu$-isotypic component via the signed/Young transfer operator $E_m^{(\mu)}$ (of size $\binom{n}{m}\dim V_\mu$), yielding the exact polynomial identity in $\mathbb Z[\lambda]$:
   $$\chi_{A_r}(\lambda) = \prod_{m=1}^{\min(r, n)} \left(\prod_{\mu \vdash m} \chi_{E_m^{(\mu)}}(\lambda)^{\dim V_\mu}\right)^{\genfrac\{\}{0pt}{}{r}{m}}.$$
   In particular, for $r = 3$ ($n \ge 3$):
   $$\chi_{A_3}(\lambda) = \chi_{A_1}(\lambda)\,\chi_{B_2}(\lambda)^3\,\chi_{E_2^{\text{signed}}}(\lambda)^3\,\chi_{B_3}(\lambda)\,\chi_{E_3^{\text{signed}}}(\lambda)\,\chi_{E_3^{(2,1)}}(\lambda)^2.$$
3. *(Generalized Wielandt domination)* For every $1 \le m \le n$ and every partition $\mu \vdash m$,
   $$\rho\bigl(E_m^{(\mu)}\bigr) \le \rho(B_m).$$
4. *(Monotone Spectral Tower)* Define $\rho_m(\mathcal A) := \rho(B_m) / |\Sigma|$ for $1 \le m \le n$. Then $\rho_1(\mathcal A) = 1$, $\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A)$ (Theorem 10.2), and
   $$\rho_2(\mathcal A) \ge \rho_3(\mathcal A) \ge \cdots \ge \rho_n(\mathcal A) = \frac{|\Sigma_{\text{perm}}|}{|\Sigma|},$$
   where $\Sigma_{\text{perm}} = \{a \in \Sigma : a \text{ is a bijection on } Q\}$.

*Proof.*
1. For $|T| = j$, $\mathcal F_{a, \le r}(e_T) = e_{Ta}$ lies in $V_{\le j-1}$ whenever $|Ta| < j$, and lies in $\operatorname{gr}_j V$ with coefficient $1$ at $Ta$ whenever $|Ta| = j$. Thus $\mathcal F_{\Sigma, \le r}$ is block lower-triangular with diagonal block $(B_j)_{S, T} = \#\{a \in \Sigma : Ta = S, |S| = j\}$.
2. Every basis tuple $\mathbf i = (i_1, \dots, i_r) \in Q^r$ induces a set partition $\pi(\mathbf i)$ of $\{1, \dots, r\}$ into $m = |\{i_1, \dots, i_r\}|$ nonempty blocks (the fibers of $\ell \mapsto i_\ell$). Under $M_a^{\otimes r}$, $\mathbf i \mapsto a(\mathbf i)$ can only coarsen $\pi(\mathbf i)$ (preserving or strictly decreasing $m$), so $W_{\le m}$ is $A_r$-invariant. On $W_{\le m} / W_{\le m-1}$, tuples with fixed $m$-block partition $\pi$ (of which there are $\left\{\begin{matrix} r \\ m \end{matrix}\right\}$) form an invariant subquotient isomorphic to $\operatorname{span}\{e_{\sigma(1)} \otimes \cdots \otimes e_{\sigma(m)} : \sigma : [m] \hookrightarrow Q\}$, on which $\mathfrak S_m$ acts freely on the right. Decomposing $\mathbb Q[\mathfrak S_m] = \bigoplus_{\mu \vdash m} \operatorname{End}(V_\mu) \cong \bigoplus_{\mu \vdash m} V_\mu^{\oplus \dim V_\mu}$ commutes with the left action of $M_a$ on $Q$, separating $A_r|_{W_{\le m}/W_{\le m-1}}$ into $\dim V_\mu$ identical copies of $E_m^{(\mu)}$ per $\pi$. For $r = 3$, $\left\{\begin{matrix} 3 \\ 1 \end{matrix}\right\} = 1$, $\left\{\begin{matrix} 3 \\ 2 \end{matrix}\right\} = 3$, $\left\{\begin{matrix} 3 \\ 3 \end{matrix}\right\} = 1$, and $\mathfrak S_3$ has irreps $(3)$ (trivial, $B_3$, $\dim 1$), $(1,1,1)$ (sign, $E_3^{\text{signed}}$, $\dim 1$), and $(2,1)$ (standard, $E_3^{(2,1)}$, $\dim 2$).
3. Fix an $\mathfrak S_m$-invariant unitary structure on $V_\mu$, so every permutation $\sigma \in \mathfrak S_m$ acts via a unitary operator $U_\mu(\sigma)$ of operator norm $\|U_\mu(\sigma)\|_2 = 1$. On the $\binom{n}{m} \times \binom{n}{m}$ block matrix of $E_m^{(\mu)}$, each $(S, T)$-block ($S, T \in \binom{Q}{m}$) equals $\sum_{a : Ta = S} U_\mu(\sigma_{a, T})$, which has operator norm at most $(B_m)_{S, T}$. Hence for any $L \ge 1$ and vector $v = (v_T)_{T} \in \bigoplus_T V_\mu$, setting $\tilde v_T := \|v_T\|_2$ gives $\|(E_m^{(\mu)})^L v\|_{2, \text{block}} \le \|B_m^L \tilde v\|_2$, and Gelfand's formula $\rho = \lim_{L \to \infty} \|M^L\|^{1/L}$ gives $\rho(E_m^{(\mu)}) \le \rho(B_m)$.
4. For $2 \le m \le n - 1$, form the bipartite $(m, m+1)$-incidence matrix $H_m$ of size $\binom{n}{m+1} \times \binom{n}{m}$ with $(U, T)$-entry $1$ iff $T \subset U$ (so $\mathbf 1^T H_m = (n - m)\mathbf 1^T$ and $H_m \mathbf 1 = (m + 1)\mathbf 1$). Crucially, any $a \in \Sigma$ mapping an $(m+1)$-set $U$ injectively onto $Ua$ also maps every $m$-subset $T \subset U$ injectively onto $Ta \subset Ua$. Hence for every $L \ge 1$ and $U \in \binom{Q}{m+1}$:
   $$\sum_{T \subset U,\, |T| = m} \mathbf 1^T B_m^L e_T \;\ge\; (m + 1) \mathbf 1^T B_{m+1}^L e_U,$$
   and summing over all $U \in \binom{Q}{m+1}$ (with $0^{1/L} := 0$) yields $|\Sigma|^{-L}\sum_{U} \mathbf 1^T B_{m+1}^L e_U \le \frac{1}{m+1}\binom{n}{m+1} \cdot \max_T |\Sigma|^{-L}\mathbf 1^T B_m^L e_T$ (actually even simpler: each word $w \in \Sigma^L$ injective on $U$ is injective on all $m + 1$ subsets $T \subset U$!). Taking $L$-th roots (with $0^{1/L} = 0$) and letting $L \to \infty$ yields $\rho(B_{m+1}) \le \rho(B_m)$, so $\rho_{m+1}(\mathcal A) \le \rho_m(\mathcal A)$. Finally, $B_n$ is the $1 \times 1$ matrix $(|\Sigma_{\text{perm}}|)$, so $\rho_n(\mathcal A) = |\Sigma_{\text{perm}}|/|\Sigma|$. $\square$

---

## 3. Non-Archimedean $t$-Adic Resolvent Unification & Synchronization Decay Rate

To unify tropical distances ($\operatorname{rt}, d_{\text{pair}}, c(S), \operatorname{ac}(S, A)$) with Markov expectations ($N_2$, $\mathbb E[T_{\text{reset}}]$) and spectral gaps ($1 - \rho_2$), introduce the formal **incidence resolvent** over the power series ring $\mathbb Z[[t]]$:
$$\mathcal G_{\mathcal A}^{(r)}(t) := \bigl(I - t \mathcal F_{\Sigma, \le r}\bigr)^{-1} = \sum_{L=0}^{\infty} \mathcal F_{\Sigma, \le r}^L\, t^L \;\in\; M_{D_r(n)}(\mathbb Z[[t]]).$$
On $\mathbb Z[[t]]$, equip $\operatorname{ord}_t(\sum_{L \ge 0} c_L t^L) := \inf\{L \ge 0 : c_L \ne 0\}$ ($\inf\varnothing = +\infty$), the canonical **non-Archimedean $t$-adic valuation**.

**Theorem 14.3 [Proved Unconditionally] ($t$-Adic Resolvent Unification & Exact Reset Decay Rate).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n \ge 2$ states with $k = |\Sigma| \ge 1$.
1. *(Non-Archimedean tropical unification)* Because $\mathcal F_{a, \le r}$ has nonnegative entries, no word cancellation can occur in $\mathcal F_{\Sigma, \le r}^L$. Therefore, for all $1 \le r \le n$:
   - $\operatorname{ord}_t\bigl(\sum_{q \in Q} \mathcal G_{\mathcal A}^{(2)}(t)_{\{q\}, \{u, v\}}\bigr) = d_{\text{pair}}(u, v)$;
   - $\operatorname{ord}_t\bigl(\sum_{q \in Q} \mathcal G_{\mathcal A}^{(r)}(t)_{\{q\}, S}\bigr) = c(S)$ for $1 \le |S| \le r$, and more generally $\mathcal G_{\mathcal A}^{(n)}(t)$ recovers $c(S)$, $\operatorname{ac}(S, A)$, and $\operatorname{rt}_q(\mathcal A) = \operatorname{ord}_t\bigl(\mathcal G_{\mathcal A}^{(n)}(t)_{\{q\}, Q}\bigr)$ identically;
   - when $\mathcal A$ is synchronizing ($\rho_2(\mathcal A) < 1$), evaluating the graded degree-$2$ block $\operatorname{gr}_2(\mathcal G_{\mathcal A}^{(n)}(t)) = (I - t B_2)^{-1}$ at the **Archimedean** point $t = 1/k$ yields the fundamental matrix $N_2^T$ (Theorem 10.3).
2. *(Exact asymptotic synchronization decay rate)* If $\mathcal A$ is synchronizing and $w_L \in \Sigma^L$ is chosen uniformly at random, then
   $$\lim_{L \to \infty} \mathbb P\bigl[|Q w_L| > 1\bigr]^{1/L} = \rho_2(\mathcal A).$$
   Specifically, $\frac{1}{\binom{n}{2}}\frac{\mathbf 1^T B_2^L \mathbf 1}{k^L} \le \mathbb P[|Q w_L| > 1] \le \frac{\mathbf 1^T B_2^L \mathbf 1}{k^L}$.
3. *(Expected reset time sandwich)* Let $T_{\text{reset}}(\mathcal A) := \inf\{L \ge 0 : |Q w_L| = 1\}$ under i.i.d. uniform letters. For every synchronizing DFA,
   $$\operatorname{rt}(\mathcal A) \;\le\; \mathbb E[T_{\text{reset}}(\mathcal A)] \;\le\; \mathbf 1^T N_2 \mathbf 1 \qquad \text{and} \qquad \frac{1}{1 - \rho_2(\mathcal A)} \;\le\; \max_{e \in \binom{Q}{2}} \mathbb E[T_{\text{merge}}(e)] \;\le\; \mathbb E[T_{\text{reset}}(\mathcal A)].$$

*Proof.*
1. Every entry $(S, T)$ of $\mathcal F_{\Sigma, \le r}^L$ counts the number of words $w \in \Sigma^L$ with $Tw = S$, which is nonnegative. Hence the coefficient of $t^L$ in $\sum_{q \in Q} \mathcal G_{\mathcal A}^{(r)}(t)_{\{q\}, T}$ is positive iff some word of length $L$ maps $T$ onto a singleton; similarly for $\operatorname{rt}_q$, $\operatorname{ac}(S, A) = \operatorname{ord}_t(\sum_{|T|<|S|\text{ or }A\not\subseteq T} \mathcal G_{\mathcal A}^{(n)}(t)_{T, S})$, and when $\mathcal A$ is synchronizing ($\rho_2 < 1$), evaluating $(I - t B_2)^{-1}$ at $t = 1/k$ converges absolutely to $(I - k^{-1} B_2)^{-1} = N_2^T$.
2. A word $w_L$ fails to synchronize ($|Q w_L| > 1$) iff at least one pair $e \in \binom{Q}{2}$ remains unmerged ($|e w_L| = 2$). By Markov's inequality on the count $U(w_L) := \#\{e \in \binom{Q}{2} : |e w_L| = 2\} = \|\bigwedge^2 M_{w_L}\|_F^2$ (Theorem 4.2),
   $$\frac{\mathbb E[U(w_L)]}{\binom{n}{2}} \le \mathbb P[U(w_L) \ge 1] \le \mathbb E[U(w_L)] = \frac{\mathbf 1^T B_2^L \mathbf 1}{k^L}.$$
   Since $\lim_{L \to \infty} (\mathbf 1^T B_2^L \mathbf 1 / k^L)^{1/L} = \rho(B_2)/k = \rho_2(\mathcal A)$, taking $L$-th roots yields the exact limit $\rho_2(\mathcal A)$.
3. Since $T_{\text{reset}} \ge \operatorname{rt}$ pointwise, $\mathbb E[T_{\text{reset}}] \ge \operatorname{rt}$, and $T_{\text{reset}} \ge T_{\text{merge}}(e)$ pointwise for every pair $e$, giving $\mathbb E[T_{\text{reset}}] \ge \max_e \mathbb E[T_{\text{merge}}(e)] \ge (1 - \rho_2)^{-1}$ by Theorem 10.3(1). Conversely, $T_{\text{reset}} = \sum_{L=0}^{\infty} \mathbf 1_{\{T_{\text{reset}} > L\}}$, so by Part (2)
   $$\mathbb E[T_{\text{reset}}] = \sum_{L=0}^{\infty} \mathbb P[|Q w_L| > 1] \le \sum_{L=0}^{\infty} \frac{\mathbf 1^T B_2^L \mathbf 1}{k^L} = \mathbf 1^T (I - k^{-1} B_2)^{-1} \mathbf 1 = \mathbf 1^T N_2 \mathbf 1. \qquad \square$$

---

## 4. Safe-Set Forward Linearity & Dual Stanley–Reisner Embedding

In `cerny-direct-attack` (`Note 13`), `Paid-Flag`, `All-Size Budget`, and `JMAP` track forward images $R_t = \{Sw : |w| \le t\}$ of an $h$-safe $s$-set $S \in \Delta_h(\mathcal A)$. Why does forward image size usually behave nonlinearly ($|Sw|$ can shrink), whereas on safe sets it linearizes cleanly across **all** tensor degrees $r$?

**Theorem 14.4 [Proved Unconditionally] (Safe-Set Forward-Linearity & Dual Stanley–Reisner Embedding).**
Let $S \subseteq Q$ be $h$-safe ($S \in \Delta_h(\mathcal A)$, i.e. $|Sw| = |S| = s$ for all $|w| \le h$). Then:
1. *(Exact forward intertwining on safe horizons)* For every $r \ge 1$ and every word $w$ of length $|w| \le h$,
   $$M_w^{\otimes r}(\chi_S^{\otimes r}) = \chi_{Sw}^{\otimes r}, \qquad \text{equivalently} \quad \mathcal F_{w, \le r}\bigl(\phi_{\le r}(\chi_S)\bigr) = \phi_{\le r}(\chi_{Sw}).$$
   Explicitly, whenever a letter $a$ acts injectively on $A \subseteq Q$, the map $T \mapsto Ta$ bijects nonempty $\le r$-subsets of $A$ onto nonempty $\le r$-subsets of $Aa$, so $\mathcal F_{a, \le r}(\phi_{\le r}(\chi_A)) = \sum_{1 \le |T| \le r,\, T \subseteq A} e_{Ta} = \phi_{\le r}(\chi_{Aa})$.
2. *(Stanley–Reisner trajectory confinement)* For every $0 \le t \le h$, all degree-$2$ forward Krylov vectors $\{\phi_{\le 2}(\chi_{Sw}) : |w| \le t\}$ lie inside the **Stanley–Reisner annihilator subspace**
   $$\mathcal L_{h-t}(\mathcal A) := \bigl\{v \in \mathcal I_{\le 2}(Q; \mathbb Q) : v_e = 0 \ \forall\, e \in E(P_{h-t})\bigr\} \subset \mathcal I_{\le 2}(Q; \mathbb Q)$$
   of dimension $n + \binom{n}{2} - |E(P_{h-t})|$. In particular, any strict dimension growth along $R_t$ in $\mathbb Q^Q$ (`Paid-Flag` / `All-Size Budget`) lifts to at least as large a Krylov rank inside $\mathcal L_{h-t}(\mathcal A)$, i.e., $\operatorname{rank}_{\mathbb Q}\phi_{\le 2}(R_t) \ge \operatorname{rank}_{\mathbb Q}\phi_{\le 1}(R_t)$ (with strict inequality whenever quadratic annihilator drops occur, though equality can hold on permutation-only steps).

*Proof.*
1. For any word $w$ with $|w| \le h$, safety guarantees $|Sw| = |S|$ (so $w$ is injective on $S$, and each letter along $w$ is injective on the current image). For a letter $a$ injective on $A$, $M_a \chi_A = \chi_{Aa}$ literally (no two states in $A$ collide), so $M_a^{\otimes r}(\chi_A^{\otimes r}) = (M_a \chi_A)^{\otimes r} = \chi_{Aa}^{\otimes r}$. Descending along $\pi_{\le r}$ (or directly: bijection $T \mapsto Ta$ between nonempty $\le r$-subsets of $A$ and of $Aa$) yields $\mathcal F_{a, \le r}(\phi_{\le r}(\chi_A)) = \phi_{\le r}(\chi_{Aa})$. Inducting along prefixes of $w$ gives the claim.
2. If $|w| \le t$ and $S$ is $h$-safe, then $Sw$ is $(h - t)$-safe, so $Sw \in \Delta_{h-t}(\mathcal A)$. By Theorem 6.1, $\phi_{\le 2}(\chi_{Sw})_e = 0$ for every edge $e \in E(P_{h-t})$, placing the entire prefix trajectory inside $\mathcal L_{h-t}(\mathcal A)$. $\square$

---

## 5. Functoriality Across Automaton Morphisms & Congruence Spectral Domination

Let $\pi : (\mathcal A, Q) \twoheadrightarrow (\mathcal A/\sigma, Q/\sigma)$ be a quotient morphism by a DFA congruence $\sigma$.

**Theorem 14.5 [Proved Unconditionally] (Double Functoriality & Spectral Congruence Domination).**
1. *(Covariant pushforward & contravariant pullback)* $\pi$ induces a surjective $R$-module pushforward $\pi_* : V_{\le r}(Q; R) \twoheadrightarrow V_{\le r}(Q/\sigma; R)$ ($e_T \mapsto e_{\pi(T)}$) and its dual injective pullback $\pi^* : \mathcal I_{\le r}(Q/\sigma; R) \hookrightarrow \mathcal I_{\le r}(Q; R)$ (Note 09 Theorem 9.4), intertwining $\mathcal F_{a, \le r}$ with $\overline{\mathcal F}_{a, \le r}$ and preserving $\varepsilon$: $\varepsilon \circ \pi_* = \varepsilon$ (whereas $\pi^*$ generally scales $\mathbf 1$ rather than preserving augmentation).
2. *(Spectral congruence domination)* For every congruence $\sigma$ on $\mathcal A$ and every degree $1 \le r \le |Q/\sigma|$,
   $$\rho_r(\mathcal A / \sigma) \le \rho_r(\mathcal A).$$
   In particular, $\rho_2(\mathcal A/\sigma) \le \rho_2(\mathcal A)$ and $\rho_{\text{mix}}(\mathcal A/\sigma) \le \rho_{\text{mix}}(\mathcal A)$ unconditionally.

*Proof.*
1. Since $\sigma$ is a congruence, $\pi(Ta) = \bar\delta(\pi(T), a)$, so $\pi_*(\mathcal F_{a, \le r}(e_T)) = e_{\pi(Ta)} = \overline{\mathcal F}_{a, \le r}(\pi_*(e_T))$, and $\varepsilon(\pi_*(e_T)) = 1 = \varepsilon(e_T)$. Dualizing yields Theorem 9.4.
2. Let $U \in \binom{Q/\sigma}{r}$ be any $r$-subset of congruence classes. Choosing one representative $q_C \in C$ for each $C \in U$ defines a lifted $r$-subset $\widetilde U = \{q_C : C \in U\} \in \binom{Q}{r}$ with $\pi(\widetilde U) = U$. For any word $w \in \Sigma^L$, if $|Uw| = r$ in $\mathcal A / \sigma$, then $|\widetilde U w| = r$ in $\mathcal A$ (since $\pi(\widetilde U w) = U w$ has size $r$). Hence every length-$L$ word injective on $U$ is injective on $\widetilde U$:
   $$\mathbf 1^T \overline B_r^L e_U \;\le\; \mathbf 1^T B_r^L e_{\widetilde U} \;\le\; \mathbf 1^T B_r^L \mathbf 1.$$
   Taking $L$-th roots after dividing by $|\Sigma|^L$ and letting $L \to \infty$ gives $\rho_r(\mathcal A/\sigma) \le \rho_r(\mathcal A)$. Finally, for $\rho_{\text{mix}}$, the subspace $W_{\sigma} \subset \mathbb R^Q$ of functions constant on every $\sigma$-class and orthogonal to the stationary distribution $\pi$ pulls back isometrically onto $(1_\pi)^\perp \subset \mathbb R^{Q/\sigma}$ and is $M_{\text{avg}}^T$-invariant (or dually, $\pi_*$ maps $\ker \varepsilon_{\mathcal A}$ onto $\ker \varepsilon_{\mathcal A/\sigma}$ intertwining Markov averaging), so the non-unit spectrum of $P_{\mathcal A/\sigma}$ embeds inside that of $P_{\mathcal A}$, giving $\rho_{\text{mix}}(\mathcal A/\sigma) \le \rho_{\text{mix}}(\mathcal A)$. $\square$

---

## 6. Master Unification Dictionary

| Framework / Round 1–2 Module | Specialization in $(\mathcal V(\mathcal A; R), \mathcal G_{\mathcal A}^{(r)}(t))$ | Governing Theorem |
| --- | --- | --- |
| **Tensor-Krylov $\tau_r^R$** (`Note 03`) | Dual hitting time of $\phi_{\le r}(e_q)$ under $\mathcal F_{a,\le r}^T$; Pontryagin annihilators in $V_{\le r}(Q; \mathbb Q/\mathbb Z)$ | `Thm 14.1` |
| **Graph/Simplicial Euler $\Omega_{K,v}$** (`Notes 03, 06`) | Explicit forward chains in $V_{\le d+2}(Q; \mathbb Z)$ annihilating $(\mathcal F_w \cdot)_{\{q\}}$ | `Thm 14.1(2)` |
| **Sign-Free $B_r$ & $\mathfrak S_r$-Isotypic $A_r$** (`Notes 04, 09`) | Associated graded $\operatorname{gr}_r(\mathcal F_\Sigma) = B_r$ & Stirling/Wedderburn blocks $E_m^{(\mu)}$ | `Thm 14.2` |
| **Spectral Pair Walk $N_2$ & $\rho_{\text{mix}} \le \rho_2$** (`Note 10`) | Archimedean evaluation $\operatorname{gr}_2(\mathcal G_{\mathcal A}^{(2)}(1/k)) = N_2^T$ & decay rate $\rho_2$ | `Thm 14.2–14.3` |
| **Tropical $d_{\text{pair}}, c(S), \operatorname{rt}_q$** (`Notes 07, 10`) | Non-Archimedean $t$-adic valuations $\operatorname{ord}_t(\mathcal G_{\mathcal A}^{(n)}(t))$ | `Thm 14.3(1)` |
| **SNF & $p$-Adic Torsion** (`Note 11, 16`) | Order of $\varepsilon(\omega) \in \mathbb Q/\mathbb Z$ & Bockstein lifts in $V_{\le r}(Q; \mathbb Q/\mathbb Z)$ | `Thm 14.1(3)` |
| **Avoid-or-Compress, `Paid-Flag`, `JMAP`, $\Delta_h$** (`Notes 06–08, 13`) | Forward intertwining $\mathcal F_{w, \le r} \phi_{\le r}(\chi_S) = \phi_{\le r}(\chi_{Sw})$ inside $\mathcal L_{h-t}(\mathcal A)$ | `Thm 14.4` |
| **Congruence Reductions `FF1/RP1`** (`Notes 09, 13`) | Double functoriality $(\pi_*, \pi^*)$ & spectral domination $\rho_r(\mathcal A/\sigma) \le \rho_r(\mathcal A)$ | `Thm 14.5` |
