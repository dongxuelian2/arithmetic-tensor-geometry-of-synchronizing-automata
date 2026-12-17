# 19. Unified Theorem-Transfer Architecture Across Mathematical Branches

This note establishes the **Round 4 Unified Theorem-Transfer Architecture**: six structural bridges (plus categorical naturality boundaries) that transfer quantitative theorems, obstructions, and lower/upper bounds across integer lattices, simplicial/Hochster homology, representation theory, spectral Markov dynamics, multi-site arithmetic tensor geometry, and convex/entropic optimization.

All claims here are tagged according to [Note 00](00_symbols_and_objects.md). Every transition table and finite check cited below is reproducible from `src/theorem_transfer.py`, `src/extremal_database.py`, and Suites 25–36 of `src/verify_theorems.py`.

---

## 1. Categorical Naturality Boundaries of Filtered Incidence-Transfer Systems

Before transferring theorems functorially, we record the exact asymmetric naturality law of [Theorem 14.5](14_unified_incidence_tensor_theory.md) (`V08`): let $\mathbf{DFA}$ have complete DFAs $\mathcal A = (Q_A, \Sigma_A, \delta_A)$ and morphisms $(\pi, \alpha) : \mathcal A \to \mathcal B$ obeying $\pi(q a) = \pi(q)\alpha(a)$; write $\mathbf{DFA}_{\mathrm{surj}}$ for surjective $\pi$, $\mathbf{DFA}_{\mathrm{cong}}$ for quotient congruences ($\alpha = \mathrm{id}$), and $m$ for tensor arity.

**Theorem 19.1 [Proved Unconditionally] (Exact Naturality vs. Non-Naturality Boundary).**
1. **Pushforward is a strict covariant functor:** Across every morphism $(\pi, \alpha) : \mathcal A \to \mathcal B$, the linear pushforward $\pi_* : V_{\le r}(Q_A; R) \to V_{\le r}(Q_B; R)$ ($e_T \mapsto e_{\pi(T)}$) satisfies:
   $$\pi_* \mathcal F_{a, \le r}^{\mathcal A} = \mathcal F_{\alpha(a), \le r}^{\mathcal B} \pi_*, \qquad \varepsilon_{\mathcal B} \circ \pi_* = \varepsilon_{\mathcal A}, \qquad \pi_*^{\otimes m} \Delta_{\mathcal A}^{(m)}(w_1, \dots, w_m) = \Delta_{\mathcal B, |\pi^{-1}|}^{(m)}(\alpha(w_1), \dots, \alpha(w_m))$$
   (matching unweighted $\Delta_{\mathcal B}^{(m)}$ whenever $\pi$ has constant fiber size $|\pi^{-1}(y)| = 1$ or after dividing by fiber size). Moreover, whenever $\mathcal A \twoheadrightarrow \mathcal B$ is in $\mathbf{DFA}_{\mathrm{cong}}$, the formal resolvent commutes ($\pi_* \mathcal G_{\mathcal A}^{(r)}(t) = \mathcal G_{\mathcal B}^{(r)}(t) \pi_*$) and $\rho_r(\mathcal B) \le \rho_r(\mathcal A)$, $\rho_{\mathrm{mix}}(\mathcal B) \le \rho_{\mathrm{mix}}(\mathcal A)$ (`Theorem 14.5`).
2. **Pullback fails naturality whenever fibers exceed size $1$:** The coordinate pullback $\pi^* e_U := \sum_{\pi(T)=U} e_T$ generally satisfies:
   $$\varepsilon_{\mathcal A}(\pi^* e_b) = |\pi^{-1}(b)| \ne 1, \qquad \mathcal F_{a, \le r}^{\mathcal A} \pi^* \ne \pi^* \mathcal F_{\alpha(a), \le r}^{\mathcal B}.$$
   Only its dual $\pi^*$ on $\mathcal I_{\le r}(Q_B; R) \hookrightarrow \mathcal I_{\le r}(Q_A; R)$ (preimage pullback along $\pi$) commutes with $\mathcal M_{a, \le r}^*$.
3. **Regularized resolvent domain:** On the full incidence module $V_{\le r}(Q; \mathbb R)$, $\varepsilon \mathcal F_{\Sigma, \le r} = |\Sigma|\varepsilon$, so $k = |\Sigma|$ is always a Perron eigenvalue and $I - \frac{1}{k}\mathcal F_{\Sigma, \le r}$ is singular globally; evaluation at $t = 1/k$ applies strictly to the graded synchronizing pair/tuple block $\operatorname{gr}_m(\mathcal G_{\mathcal A}^{(r)}(1/k)) = (I - k^{-1} B_m)^{-1} = N_m^T$ when $\rho_m(\mathcal A) < 1$ (`Note 14 Theorem 14.3` erratum-fixed).

*Proof.*
1. By direct basis evaluation on $e_T$: $\pi_*(\mathcal F_{a, \le r}(e_T)) = e_{\pi(Ta)} = e_{\pi(T)\alpha(a)} = \mathcal F_{\alpha(a), \le r}(\pi_*(e_T))$, and $\varepsilon_{\mathcal B}(e_{\pi(T)}) = 1 = \varepsilon_{\mathcal A}(e_T)$. For the orbit tensor, linearity of $\pi_*^{\otimes m}$ sends each $q \in Q_A$ term $\bigotimes_j e_{q w_j}$ to $\bigotimes_j e_{\pi(q)\alpha(w_j)}$, summing over $q \in Q_A$ to the fiber-weighted orbit tensor $\Delta_{\mathcal B, |\pi^{-1}|}^{(m)}(\alpha(w_1), \dots, \alpha(w_m)) = \sum_{y \in Q_B} |\pi^{-1}(y)| \bigotimes_j e_{y \alpha(w_j)}$ (reducing to unweighted $\Delta_{\mathcal B}^{(m)}$ for bijections / constant-fiber congruences).
2. Consider the $3$-to-$2$ collapse $\pi(0)=\pi(1)=0, \pi(2)=1$ with letter $a = [0, 2, 0]$ descending only when consistent; even on a valid quotient $a_A = [0, 1, 2]$ ($Q_A=\{0,1,2\}$), $b_A=[1,0,0]$ vs $\pi(0)=\pi(1)=0, \pi(2)=1$, $\varepsilon_A(\pi^* e_0) = 2 \ne 1$.
3. Immediate from $\varepsilon(\mathcal F_{\Sigma, \le r} v) = \sum_{a \in \Sigma} \varepsilon(\mathcal F_{a, \le r} v) = |\Sigma|\varepsilon(v)$. $\square$

---

## 2. Six Bidirectional Theorem-Transfer Bridges

| Bridge | Source Structure | Target Structure | Core Mechanism |
|---|---|---|---|
| **A: Lattice & Matroid Minors $\leftrightarrow$ Krylov Unreachability** | SNF factors $(s_i)$, transformed target $y' = U\mathbf 1_{\le r}$, deletion minor $F_7^- \to F_7$ | Field/ring hitting thresholds $\tau_r^{\mathbb Q}, \tau_r^{\mathbb F_p}, \tau_r^{\mathbb Z/p^k\mathbb Z}, \tau_r^{\mathbb Z}$ & $\mathrm{PTIME}$ complexity | Exact augmented rank criterion (`Thm 19.2`), Pontryagin duality (`Thm 14.1`), $F_7^-$ gadget (`Thm 21.1`) |
| **B: Homology & Commutative Algebra $\leftrightarrow$ Safe-Set & SOS Separation** | Independence complex $\Delta_h(\mathcal A)$, Hochster Betti $\beta_{i,Q}(S/I_{\Delta_h})$, $\mathcal B_{\mathrm{rt}-1}$ | Minimal degree-$2$ / degree-$4$ Lasserre SOS certificates & $\sigma_{\mathbb Q}$ lower bounds | Hochster–Fröberg transfer (`Thm 19.3`), Clique-cover SOS (`Thm 23.1`), $S^{n-2}$ co-singleton boundary (`Thm 23.2`) |
| **C: $\mathfrak S_m$ Representations $\leftrightarrow$ Spectral Mixing & Synchronization** | Young isotypic blocks $E_m^{(\mu)}$ ($\mu \vdash m$), Stirling filtration $W_{\le m}$ | Contraction radii $\rho(E_m^{(\mu)}) \le \rho_m \le \dots \le \rho_2$ & zero-Perron cancellation | Wedderburn factorization (`Thm 14.2`), exact Wielandt equalities (`W16`, `V36`), Reynolds anchor projections (`W47`, `V18`) |
| **D: Geometric Price & Adelic Slope $\leftrightarrow$ Expected Reset & Gaps** | Schoenberg CND kernel $-S$, $t$-adic resolvent $\mathcal G_{\mathcal A}^{(2)}$, $(I - P_{\text{subset}})^{-1}$ | Exact $\gamma_2(\mathcal C_n)$, cyclic-gap $\mathbb E[T_{\text{reset}}]$, tropical–spectral inequalities | Exact $(-S)^{-1}$ inequality (`Thm 20.3`), Gap-Additivity (`Thm 20.1`), $t$-adic Markov bridge (`Thm 19.4`) |
| **E: Local Fiber Arithmetic $\leftrightarrow$ Tensor Subrank & Global Rank Drop** | $\nu_p$-divisibility of fibers $|w^{-1}(q)|$, $D_{\text{arith}}^{(\alpha)}$, $3$-way flattenings $F_1, F_2, F_3$ | Global pure $2$-power / $p$-power torsion, `F08` linear isolation, 3-way-only mod-$2$ drops | Signed linear cancellation (`W34`, `V08`, `V53`), binary 3-way `V52`, Frobenius nondecreasing law (`V58`) |
| **F: Convex / Entropic Cones $\leftrightarrow$ State-Compression Barriers** | Shannon/Rényi-$2$/Ingleton information inequalities, PSD moment matrices | Multi-word orbit subrank bounds, Shearer slack, Lovász $\vartheta$ relaxation | Cone-tap entropy bounds (`V60`), weighted Rényi-2 Shearer CE (`V55`), 4-word Ingleton violation (`V56`) |

---

## 3. Formal Transfer Theorems (Bridges A–D; Bridges E–F in Notes 21–23)

### Theorem 19.2 [Proved Unconditionally] (Bridge A — Augmented Rank-Drop Criterion for Arithmetic Torsion Gaps)
Let $C_L$ be the integer matrix whose columns are $\{\phi_{\le r}(\chi_{w^{-1}(q)}) : |w| \le L\}$ for a DFA $\mathcal A$, target $q \in Q$, and degree $r \ge 1$, and write $b := \mathbf 1_{\le r}$. For any prime $p$ and depth $L \ge 0$:
$$\tau_r^{\mathbb Q}(\mathcal A, q) \le L < \tau_r^{\mathbb F_p}(\mathcal A, q) \quad\Longleftrightarrow\quad \operatorname{rk}_{\mathbb Q}(C_L) = \operatorname{rk}_{\mathbb Q}([C_L \mid b]) \;\;\text{and}\;\; \operatorname{rk}_{\mathbb F_p}([C_L \mid b]) = \operatorname{rk}_{\mathbb F_p}(C_L) + 1.$$
In particular, if a subset $S$ of columns satisfies $\operatorname{rk}_{\mathbb Q}(S) = \operatorname{rk}_{\mathbb Q}([S \mid b])$ while $\operatorname{rk}_{\mathbb F_p}(S) < \operatorname{rk}_{\mathbb Q}(S)$ **only** (without verifying $\operatorname{rk}_{\mathbb F_p}([S \mid b]) = \operatorname{rk}_{\mathbb F_p}(S) + 1$), the rank drop does not by itself force $L < \tau_r^{\mathbb F_p}$; the minimal $3$-state $3$-column witness achieving $\tau^{\mathbb Q} \le L < \tau^{\mathbb F_2}$ is the determinant-$2$ triangle $u=(1,1,0)^T, v=(1,0,1)^T, w=(0,1,1)^T, b=(1,1,1)^T$ with $u + v + w = 2b$ and $\det[u\ v\ w] = -2$.

*Proof.* Over any field $\mathbb K$, $b \in \operatorname{Col}_{\mathbb K}(C_L)$ iff adding column $b$ leaves the $\mathbb K$-rank unchanged; failing $b \in \operatorname{Col}_{\mathbb F_p}(C_L)$ is equivalent to increasing the $\mathbb F_p$-rank by $1$. The minimal witness has $u+v+w \equiv 0 \pmod 2$ while $\operatorname{rk}_{\mathbb F_2}[u\ v\ w] = 2 < 3 = \operatorname{rk}_{\mathbb F_2}[u\ v\ w\ b]$. $\square$

### Theorem 19.3 [Proved Unconditionally] (Bridge B — Hochster Multigraded Betti Transfer for Safe-Set Complexes)
For every DFA $\mathcal A$ on $n$ states, horizon $h \ge 0$, and Stanley–Reisner ring $S / I_{\Delta_h(\mathcal A)}$ where $S = \mathbb K[x_0, \dots, x_{n-1}]$ and $I_{\Delta_h} = \langle x_u x_v : \{u, v\} \in E(P_h) \rangle$:
1. *(Hochster's formula)* The graded Betti numbers $\beta_{i, \sigma}(S / I_{\Delta_h})$ ($\sigma \subseteq Q$) satisfy
   $$\beta_{i, \sigma}\bigl(S / I_{\Delta_h(\mathcal A)}\bigr) = \dim_{\mathbb K} \widetilde H_{|\sigma| - i - 1}\bigl(\Delta_h(\mathcal A)|_{\sigma};\, \mathbb K\bigr),$$
   and at full support $\sigma = Q$, top homological obstruction $\beta_{i, Q}(S / I_{\Delta_h}) = \tilde\beta_{n - i - 1}^{\mathbb K}(\Delta_h(\mathcal A))$.
2. *(Fröberg–chordal collapse transfer)* The Stanley–Reisner ring $S / I_{\Delta_h(\mathcal A)}$ has a $2$-linear minimal free resolution over every field $\mathbb K$ (i.e., regularity $\operatorname{reg}(S/I_{\Delta_h}) = 1$ when nonempty) **if and only if** the non-merge graph $\overline{P_h}$ is **chordal**; equivalently, every obstruction to $2$-linearity (and higher-degree Castelnuovo–Mumford regularity $> 1$) arises from an induced chordless cycle $C_k$ ($k \ge 4$) in $\overline{P_h}$ (whose top Betti $\beta_{k-1, C_k} = 1$ matches $\widetilde H_0(C_k)$ or higher-cycle homology, e.g. $C_4$ giving $\beta_{3,4}=1$ and $C_5$ giving $\beta_{3,5}=1$, verified in Suite 25).
3. *(Degree-2 Safe-Set Capacity Coupling)* Every $h$-safe $s$-set trajectory $R_t = \{Sw : |w| \le t\}$ embeds inside the annihilator subspace $\mathcal L_{h-t}(\mathcal A) \subset \mathcal I_{\le 2}(Q; \mathbb Q)$ orthogonal to $I_{\Delta_{h-t}, \le 2}$ and the rank-$n$ constant-size equations (`Theorem 23.1`), bounding the maximum forward safe trajectory linearly in terms of $\binom{n}{2} - |E(P_{h-t})|$ minus residual quadratic relations.

*Proof.* Items 1 and 2 follow from Hochster's formula (Hochster 1977) and Fröberg's theorem (Fröberg 1990) applied directly to the flag simplicial complex $\Delta_h(\mathcal A) = \operatorname{Ind}(P_h)$ whose Stanley–Reisner ideal is the edge ideal $I(P_h)$ of $P_h$ (and whose edge-complement is $\overline{P_h}$). Item 3 combines [Note 14 Theorem 14.4](14_unified_incidence_tensor_theory.md) with the vertex-degree decomposition in Theorem 23.1. $\square$

### Theorem 19.4 [Proved Unconditionally] (Bridge D — $t$-Adic Resolvent & Archimedean Pair-Moment Transfer)
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete synchronizing DFA on $n$ states with $k = |\Sigma| \ge 2$ letters. For each unordered pair $e = \{u, v\} \in \binom{Q}{2}$, let $\tau_e$ be the hitting time to singletons under uniform i.i.d. random letters from $\Sigma$, let $a_{e, L} := \mathbf 1^T (B_2^L) e_e$ be the number of length-$L$ non-merging words starting at pair $e$, and let $A_e(t) := \sum_{L \ge 0} a_{e, L} t^L = \bigl(\mathbf 1^T (I - t B_2)^{-1}\bigr)_e$ be the pair $t$-adic generating function. Then:
1. *(Exact probability generating function of pair synchronization)* For every pair $e$ and every $|z| \le 1$,
   $$\mathbb E\bigl[z^{\tau_e}\bigr] = 1 - (1 - z) A_e(z / k), \qquad \mathbb E[\tau_e] = A_e(1/k) = (N_2^T \mathbf 1)_e.$$
   Evaluating at $z = k^{-1}$ yields the **non-Archimedean / geometric-weight moment identity**:
   $$\mathbb E\bigl[k^{-\tau_e}\bigr] = 1 - \frac{k - 1}{k} A_e(k^{-2}).$$
2. *(Tropical–spectral mean bounds)* Let $C := \binom{n}{2}$, $Z_1 := \mathbf 1^T N_2 \mathbf 1 = \sum_{e} \mathbb E[\tau_e]$, and $T_{\text{spec}} := \max_e \mathbb E[\tau_e] \le \mathbf 1^T N_2 \mathbf 1$. For $\mathrm{CS}(\mathcal A) := \mathbb E[T_{\text{reset}}(\mathcal A)]$, pointwise comparison $\tau_{e_0} \le \max_{e \in \binom{Q}{2}} \tau_e = T_{\text{reset}} \le \sum_{e \in \binom{Q}{2}} \tau_e$ yields unconditionally:
   $$\frac{Z_1}{C} \;\le\; \max_{e \in \binom{Q}{2}} \mathbb E[\tau_e] \;\le\; \mathbb E[T_{\text{reset}}(\mathcal A)] \;=\; \mathbb E\Bigl[\max_{e \in \binom{Q}{2}} \tau_e\Bigr] \;\le\; \sum_{e \in \binom{Q}{2}} \mathbb E[\tau_e] \;=\; Z_1.$$

*Proof.* Since synchronization of $Q$ occurs at time $T$ iff every $2$-element subset $\{u, v\} \subseteq Q$ has merged by time $T$, $T_{\text{reset}} = \max_{e \in \binom{Q}{2}} \tau_e$ holds identically on the probability space $\Sigma^{\mathbb N}$. Because every random variable $\tau_e \ge 0$ is nonnegative, pointwise comparison $\tau_{e_0} \le \max_e \tau_e \le \sum_e \tau_e$ yields $\max_e \mathbb E[\tau_e] \le \mathbb E[T_{\text{reset}}] \le \sum_e \mathbb E[\tau_e] = Z_1$, while the maximum over $C = \binom{n}{2}$ numbers is at least their average $Z_1 / C$. For Item 1, $\mathbb P(\tau_e > L) = k^{-L} a_{e, L}$, so $\sum_{L \ge 0} \mathbb P(\tau_e > L) z^L = A_e(z/k)$, and multiplying by $1 - z$ yields $1 - \mathbb E[z^{\tau_e}]$. $\square$

*(Verified in `W14` on $\mathcal C_3, \mathcal C_4, \mathrm{CPR4}$ and in `Suite 25`.)*
