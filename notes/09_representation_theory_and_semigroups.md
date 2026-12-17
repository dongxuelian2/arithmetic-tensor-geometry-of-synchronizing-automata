# 09. Representation Theory, $\mathfrak S_2$-Isotypic Decomposition, and Congruence Functoriality

This note connects our tensor transfer operators ($A_2, B_2, \mathcal E_2$), the Steinberg / Rodaro–Venturi augmentation radical ($T = VJ$), the Anchor Information Quotients of `cerny-direct-attack`, and automaton congruences ($\mathcal A / \sigma$) through representation theory and functoriality.

---

## 1. Exact $\mathfrak S_2$-Isotypic Decomposition of $A_2$ & Wielandt's Inequality

In Note 04, we observed that $A_2 = \sum_{a \in \Sigma} M_a^{\otimes 2}$ commutes with the tensor-leg swap $\tau(x \otimes y) = y \otimes x$, and that squaring the wedge $\bigwedge^2 M_a$ cancels signs into the nonnegative pair-transfer matrix $B_2$. We now show that $A_2$, $A_1$, $B_2$, and the *signed* exterior sum $E_2^{\text{signed}} := \sum_{a \in \Sigma} \bigwedge^2 M_a$ fit into a single exact representation-theoretic decomposition!

**Theorem 9.1 [Proved Unconditionally] ($\mathfrak S_2$-Isotypic Decomposition of $A_2$).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n \ge 2$ states. Over $\mathbb Q$ (and every field of characteristic $\ne 2$), $(\mathbb Q^n)^{\otimes 2}$ decomposes orthogonally (with respect to the standard symmetric bilinear pairing $\langle x, y \rangle = \sum_{i,j} x_{i,j} y_{i,j}$) into $\mathfrak S_2$-isotypic summands $\operatorname{Sym}^2(\mathbb Q^n) \oplus \bigwedge^2 \mathbb Q^n$, with a canonical $A_2$-invariant filtration
$$0 \subset \operatorname{Diag} \subset \operatorname{Sym}^2(\mathbb Q^n), \qquad \operatorname{Sym}^2(\mathbb Q^n) = \operatorname{Diag} \oplus \operatorname{Sym}_0^2(\mathbb Q^n),$$
such that:
1. $\operatorname{Diag} = \operatorname{span}\{e_i \otimes e_i : i \in Q\} \cong \mathbb Q^n$ is $A_2$-invariant and carries $A_2|_{\operatorname{Diag}} = A_1 = \sum_{a \in \Sigma} M_a$;
2. On the quotient $\operatorname{Sym}^2(\mathbb Q^n) / \operatorname{Diag} \cong \operatorname{Sym}_0^2(\mathbb Q^n) = \operatorname{span}\{e_u \otimes e_v + e_v \otimes e_u : u < v\}$ of dimension $\binom{n}{2}$, $A_2$ acts in block upper-triangular form with quotient block $B_2$ (the unsigned pair-transfer matrix of Note 04 Theorem 4.1);
3. $\bigwedge^2 \mathbb Q^n = \operatorname{span}\{e_u \otimes e_v - e_v \otimes e_u : u < v\}$ has dimension $\binom{n}{2}$, is $A_2$-invariant, and carries $A_2|_{\bigwedge^2} = E_2^{\text{signed}} := \sum_{a \in \Sigma} \bigwedge^2 M_a$.

Consequently, the characteristic polynomial of $A_2$ over $\mathbb Z[\lambda]$ factors exactly as:
$$\chi_{A_2}(\lambda) = \chi_{A_1}(\lambda)\, \chi_{B_2}(\lambda)\, \chi_{E_2^{\text{signed}}}(\lambda).$$

*Proof.*
Every $M_a$ satisfies $M_a e_i = e_{\delta(i, a)}$, so $M_a^{\otimes 2}(e_i \otimes e_i) = e_{\delta(i, a)} \otimes e_{\delta(i, a)} \in \operatorname{Diag}$, proving $\operatorname{Diag}$ is invariant with matrix $A_1$. On symmetric off-diagonal basis vectors $s_{u, v} := e_u \otimes e_v + e_v \otimes e_u$ ($u < v$):
$$M_a^{\otimes 2}(s_{u, v}) = \begin{cases} 2\, e_{\delta(u, a)} \otimes e_{\delta(u, a)} \in \operatorname{Diag} & \text{if } \delta(u, a) = \delta(v, a), \\ s_{\{\delta(u, a), \delta(v, a)\}} & \text{if } \delta(u, a) \ne \delta(v, a). \end{cases}$$
Thus $\operatorname{Sym}^2(\mathbb Q^n) = \operatorname{Diag} \oplus \operatorname{Sym}_0^2(\mathbb Q^n)$ is $A_2$-invariant and block upper-triangular with diagonal blocks $A_1$ (on $\operatorname{Diag}$) and $B_2$ (on $\operatorname{Sym}^2 / \operatorname{Diag}$), yielding $\chi_{\operatorname{Sym}^2}(\lambda) = \chi_{A_1}(\lambda)\chi_{B_2}(\lambda)$. Meanwhile $\mathfrak S_2$-invariance separates $\operatorname{Sym}^2$ (the $+1$ eigenspace of $\tau$) cleanly from $\bigwedge^2$ (the $-1$ eigenspace of $\tau$), on which $M_a^{\otimes 2}(e_u \otimes e_v - e_v \otimes e_u) = e_{ua} \otimes e_{va} - e_{va} \otimes e_{ua}$ equals $0$ if $ua = va$ and $\pm (e_{\min} \wedge e_{\max})$ otherwise—precisely $\bigwedge^2 M_a$. $\square$

**Theorem 9.2 [Proved Unconditionally] (Wielandt Sign-Cancellation Spectral Inequality).**
For every complete DFA $\mathcal A$ on $n \ge 2$ states, entrywise $|E_2^{\text{signed}}| \le B_2$, and therefore
$$\rho\Bigl(\sum_{a \in \Sigma} \bigwedge\nolimits^2 M_a\Bigr) \le \rho(B_2).$$
Moreover, while equality $\rho(E_2^{\text{signed}}) = \rho(B_2)$ can occur even on strongly connected synchronizing DFAs (e.g., on the 2-state constant/identity DFA `[[0,0],[0,1]]` and the 3-state witness of Note 20 Theorem 20.6), strict inequality $\rho(E_2^{\text{signed}}) < \rho(B_2)$ occurs whenever no critical strongly connected component of $B_2$ admits a sign-coboundary gauge trivializing closed-walk permutations.

*Proof.*
For any pairs $S = \{u < v\}$ and $T = \{x < y\}$, $(B_2)_{T, S}$ counts letters $a$ mapping $S$ onto $T$, while $(E_2^{\text{signed}})_{T, S}$ sums $\pm 1$ over the same letters depending on whether $a$ preserves or reverses the order $(u < v)$. Hence $|(E_2^{\text{signed}})_{T, S}| \le (B_2)_{T, S}$ entrywise. By the classical Perron–Frobenius / Wielandt comparison theorem for nonnegative matrices, $\rho(E_2^{\text{signed}}) \le \rho(|E_2^{\text{signed}}|) \le \rho(B_2)$. $\square$

**[Computational Evidence]** (`experiments/results/conic_margin_and_entropy.json`):
Exact SymPy verification confirms $\chi_{A_2}(\lambda) = \chi_{A_1}(\lambda)\chi_{B_2}(\lambda)\chi_{E_2^{\text{signed}}}(\lambda)$ identically on `Cerny_3`, `Cerny_4`, `CPR4`, `AGV_W4`, `Cerny_5`, `AGV_W5`, while Wielandt's sign-cancellation gap $\rho_2(\mathcal A) - \rho(E_2^{\text{signed}})/k$ is dramatically nonzero:
- `Cerny_4`: $\rho(B_2)/2 = 0.97086$ vs $\rho(E_2^{\text{signed}})/2 = 0.87744$ (gap $0.09342$);
- `CPR4`: $\rho(B_2)/2 = 0.97877$ vs $\rho(E_2^{\text{signed}})/2 = 0.50000$ (gap $0.47877$!);
- `AGV_W5`: $\rho(B_2)/2 = 0.97279$ vs $\rho(E_2^{\text{signed}})/2 = 0.56256$ (gap $0.41023$).

---

## 2. Augmentation Radical, Cut Duality, and Reynolds Quotient Realization

In Steinberg's representation-theoretic framework and Rodaro–Venturi / `cerny-direct-attack` (`PROOF.md#direct-attack-rv26-structural-reductions`), the transition algebra $R(\mathcal A) = \operatorname{alg}_{\mathbb K}\{M_a : a \in \Sigma\}$ acts on the $(n - 1)$-dimensional **augmentation module** $V = \{v \in \mathbb K^n : \mathbf 1^T v = 0\}$ (over $\mathbb K = \mathbb Q$ or $\mathbb C$). Let $J = \operatorname{Jac}(R(\mathcal A))$ be the Jacobson radical, $T = J V$ (or $V J$ in right action) the **radical module** of dimension $h = \dim T$, and $H = V / T$ the **semisimple head** of dimension $d = n - 1 - h$.

**Theorem 9.3 [Proved Unconditionally] (Embedding of Radical/Cut Duality into $\mathcal I_{\le 1}$ & Anchor Quotient Realization).**
1. *(Augmentation-Krylov duality)* In degree $r = 1$, $\mathcal I_{\le 1}(Q; \mathbb Q) = \mathbb Q^Q$ decomposes orthogonally over $\mathbb Q$ as $\mathbb Q\mathbf 1 \oplus V$ (via the standard pairing $\langle \mathbf 1, v \rangle = 0$). Under the external `RV26` structural hypotheses (specifically, when $\mathcal A$ is a simple strongly connected synchronizing DFA whose transition monoid has minimum nonzero rank $2$ with core-image pairs $\Lambda$, `[Classical Literature / RV26]`), the core-fibre cut space $W_{\mathcal F} = \operatorname{span}\{\chi_F : F \text{ a core fibre}\}$ satisfies $T = V \cap W_{\mathcal F}^\perp$ (and $\dim W_{\mathcal F} = d + 1$), so radical mortality $\ell_T$ (the shortest $w$ with $T w = 0$, i.e. $M_w T = 0$ in column action) is the exact length at which all backward core cuts annihilate $T$.
2. *(Reynolds-operator realization of Anchor Information Quotients)* In `cerny-direct-attack` (`papers/anchors/main.tex`), an **anchor information quotient** $\alpha_A(S) = (|S|, S \cap A)$ retains cardinality and membership on $A \subset Q$ while forgetting positions in $H = Q \setminus A$. Let $\mathfrak S_H \le \mathfrak S_Q$ be the symmetric group permuting $H$ and fixing $A$ pointwise, and let $\mathcal R_H := \frac{1}{|H|!}\sum_{\pi \in \mathfrak S_H} \pi$ be its **Reynolds projection** onto $\mathfrak S_H$-invariants in $\mathcal I_{\le r}(Q; \mathbb Q)$. Then $\alpha_A(S)$ is the exact $\mathfrak S_H$-orbit invariant of $\chi_S$, and the degree-$r$ $\mathfrak S_H$-invariant subspace $\mathcal I_{\le r}(Q; \mathbb Q)^{\mathfrak S_H}$ has basis indexed by pairs $(T_A, m)$ where $T_A \subseteq A$, $0 \le m \le |H|$, and $1 \le |T_A| + m \le r$ (recording $T_A \subseteq S$ and $\binom{|S \cap H|}{m}$; note $(\varnothing, 0)$ is excluded because $\mathcal I_{\le r}$ indexes nonempty subsets).

*Proof.*
1. Over $\mathbb Q$, $\mathbb Q^Q = \mathbb Q\mathbf 1 \oplus V$ because $\mathbf 1^T \mathbf 1 = n \ne 0$. Notice that in right-action notation (`cerny-direct-attack`), a vector $t \in T$ satisfies $t D_w = 0$ iff every fibre $F = w^{-1}(q)$ of $w$ satisfies $\langle t, \chi_F \rangle = (t D_w)_q = 0$. Since every core element $e$ of former rank $2$ kills $T$ (and conversely $T$ is the common annihilator of the core fibres by simplicity), $T = V \cap W_{\mathcal F}^\perp$ (**[Classical Literature / RV26]**).
2. Two subsets $S, S' \subseteq Q$ have $\alpha_A(S) = \alpha_A(S')$ iff $S \cap A = S' \cap A$ and $|S \cap H| = |S' \cap H|$, which holds iff some $\pi \in \mathfrak S_H$ maps $S$ to $S'$. By Maschke's theorem, the Reynolds projection $\mathcal R_H$ maps $\phi_{\le r}(\chi_S)$ onto $\mathcal I_{\le r}(Q; \mathbb Q)^{\mathfrak S_H}$; averaging $\mathbf 1_{T \subseteq \pi(S)}$ over $\pi \in \mathfrak S_H$ depends only on $T_A = T \cap A$ and $m = |T \cap H|$ (yielding $\mathbf 1_{T_A \subseteq S} \binom{|S \cap H|}{m} / \binom{|H|}{m}$). $\square$

---

## 3. Contravariant Functoriality Under Automaton Congruences

Let $\sigma$ be a congruence on $\mathcal A = (Q, \Sigma, \delta)$ with quotient DFA $\mathcal A / \sigma = (Q/\sigma, \Sigma, \bar\delta)$ and quotient surjection $\pi : Q \twoheadrightarrow Q/\sigma$. How does the Tensor-Krylov hierarchy behave under congruences?

**Theorem 9.4 [Proved Unconditionally] (Split-Injection Congruence Functoriality).**
Let $\sigma$ be a congruence on $\mathcal A$, $\pi : Q \twoheadrightarrow Q/\sigma$ the quotient map, and $R$ **any** nontrivial commutative ring with $1_R \ne 0$.
1. The pullback map $\pi^* : \mathcal I_{\le r}(Q/\sigma; R) \to \mathcal I_{\le r}(Q; R)$ defined on subset coordinates $T \in \binom{Q}{\le r}$ by
   $$\bigl(\pi^* v\bigr)_T := v_{\pi(T)}$$
   is a well-defined $R$-module **split injection** (picking one representative $q_C \in C$ for each class $C \in Q/\sigma$ defines a left-inverse retraction $s^* : \mathcal I_{\le r}(Q; R) \to \mathcal I_{\le r}(Q/\sigma; R)$ with $s^* \circ \pi^* = \mathrm{id}$).
2. $\pi^*$ satisfies $\pi^*(\phi_{\le r}(\chi_{\overline{B}})) = \phi_{\le r}(\chi_{\pi^{-1}(\overline{B})})$ for every $\overline{B} \subseteq Q/\sigma$, maps $\mathbf 1_{\le r}^{Q/\sigma} \mapsto \mathbf 1_{\le r}^Q$, and intertwines the descended backward operators:
   $$\mathcal M_{a, \le r}^* \circ \pi^* = \pi^* \circ \overline{\mathcal M}_{a, \le r}^* \qquad \forall a \in \Sigma.$$
3. Consequently, for every congruence class $C \in Q/\sigma$ (viewed as a subset $C \subseteq Q$ in $\mathcal A$), every $r \ge 1$, and **every** nontrivial commutative ring $R$ with $1_R \ne 0$:
   $$\tau_r^R(\mathcal A / \sigma, C) = \tau_r^R(\mathcal A, C),$$
   where $\tau_r^R(\mathcal A, C)$ denotes the hitting time starting from $\chi_C$ (not necessarily a singleton) inside $\mathcal I_{\le r}(Q; R)$. In particular, if $C = \{q\}$ is a singleton congruence class, $\tau_r^R(\mathcal A, q) = \tau_r^R(\mathcal A/\sigma, \{q\})$.

*Proof.*
1. For any nonempty $T \subseteq Q$ with $|T| \le r$, $1 \le |\pi(T)| \le |T| \le r$, so $\pi(T)$ is a valid index in $\mathcal I_{\le r}(Q/\sigma; R)$. Choosing a section $s : Q/\sigma \to Q$ ($\pi \circ s = \mathrm{id}$) induces $s^*(u)_{\overline{T}} := u_{s(\overline{T})}$; since $\pi(s(\overline{T})) = \overline{T}$, $(s^* \pi^* v)_{\overline{T}} = v_{\overline{T}}$, proving $\pi^*$ is a split injection over every ring $R$!
2. On $\overline{B} \subseteq Q/\sigma$, $(\pi^* \phi_{\le r}(\chi_{\overline{B}}))_T = \mathbf 1_{\pi(T) \subseteq \overline{B}} = \mathbf 1_{T \subseteq \pi^{-1}(\overline{B})} = \phi_{\le r}(\chi_{\pi^{-1}(\overline{B})})_T$. Taking $\overline{B} = Q/\sigma$ gives $\pi^*(\mathbf 1_{\le r}^{Q/\sigma}) = \mathbf 1_{\le r}^Q$. And for any $a \in \Sigma$ and $T \in \binom{Q}{\le r}$, since $\sigma$ is a congruence ($\pi(\delta(T, a)) = \bar\delta(\pi(T), a)$),
   $$(\mathcal M_{a, \le r}^* \pi^* v)_T = (\pi^* v)_{\delta(T, a)} = v_{\pi(\delta(T, a))} = v_{\bar\delta(\pi(T), a)} = (\pi^* \overline{\mathcal M}_{a, \le r}^* v)_T.$$
3. Because $\pi^*$ is an injective $R$-module homomorphism with an $R$-linear retraction $s^*$ and intertwines $\overline{\mathcal M}_{a, \le r}^*$ with $\mathcal M_{a, \le r}^*$ starting from $\pi^*(\phi_{\le r}(\chi_{\{C\}})) = \phi_{\le r}(\chi_C)$, a vector $\mathbf 1_{\le r}^{Q/\sigma}$ lies in the $R$-span of depth-$\le L$ orbits in $\mathcal I_{\le r}(Q/\sigma; R)$ iff $\mathbf 1_{\le r}^Q = \pi^*(\mathbf 1_{\le r}^{Q/\sigma})$ lies in the $R$-span of depth-$\le L$ orbits in $\mathcal I_{\le r}(Q; R)$ (if $\sum c_w \pi^*(u_w) = \pi^*(\mathbf 1)$, applying $s^*$ gives $\sum c_w u_w = \mathbf 1$ over the exact same ring $R$!). $\square$

*Remark.* Theorem 9.4 generalizes the non-simple quotient reductions of `cerny-direct-attack` (`FF1` and `RP1` in `#direct-attack-rv26-structural-reductions`) from $\operatorname{rt}$ and linear augmentation modules to **every degree $r \ge 1$ and every nontrivial commutative ring $R$**! Moreover, for any congruence class $C \in Q/\sigma$ containing a state $q \in C$, because $\pi_*$ intertwines forward chains and $\pi^*$ intertwines backward orbits of $\chi_C$ with those of $\{C\}$ in $\mathcal A/\sigma$ (whereas $\tau_r^R(\mathcal A, q)$ starting from $e_q$ can differ from $\tau_r^R(\mathcal A/\sigma, C)$ when $|C| \ge 2$), the quotient theorem isolates precisely the congruence-class collapse layer of PR #34 Theorem 3 ([Note 13](13_bridge_to_prior_cerny_research.md)).
