# 00. Unified Glossary of Symbols, Conventions, and Mathematical Objects

This master reference establishes the canonical definitions, notation, and convention-conversion bridges across all frameworks in this repository and reconciles them with our prior Černý conjecture repository (`cerny-direct-attack`).

---

## 1. Epistemic Classification Standard

Every mathematical claim in this repository carries an explicit status tag:
- **[Classical Literature]**: Known theorem or construction in the published literature (with citation).
- **[Proved Unconditionally]**: Self-contained proof in standard mathematics, verified without unproved external conjectures or unverified preprints.
- **[Proved Conditionally on OpenAI ETG/ATG]**: Proof relies on theorem statements from the OpenAI November–December 2026 ETG/ATG preprints.
- **[Computational Evidence]**: Exact symbolic/integer or high-precision numerical output reproducible from `src/` and `experiments/`.
- **[Conjecture / Open Problem]**: Unproved statement, quantitative target, or open direction.
- **[Refuted / Failure Log]**: Disproved hypothesis or structurally obstructed route documented in `failure_logs/`.

---

## 2. Automaton & Matrix Conventions (Cross-Repository Reconciliation)

Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete deterministic finite automaton (DFA) on $n = |Q| \ge 2$ states $Q = \{0, 1, \dots, n - 1\}$ with nonempty finite alphabet $\Sigma$ of size $k = |\Sigma| \ge 1$.

| Concept | Notation here (`arithmetic-tensor-geometry`) | Notation in `cerny-direct-attack` | Exact Conversion |
| --- | --- | --- | --- |
| Transition action | Right action $q \cdot a = \delta(q, a)$, $q \cdot (uv) = (q \cdot u) \cdot v$ | Right action $q a = \delta(q, a)$, $q (uv) = (qu)v$ | Identical |
| Transition matrix of letter $a$ | **Column-stochastic** $M_a e_i = e_{\delta(i, a)}$, $(M_a)_{j, i} = \mathbf 1_{\delta(i, a) = j}$ | **Row-stochastic** $D_a(x, y) = \mathbf 1_{x a = y}$ | $M_a = D_a^T$ |
| Word matrix composition | $M_{uv} = M_v M_u$ ($M_w e_i = e_{\delta(i, w)}$) | $D_{uv} = D_u D_v$ | $M_w = D_w^T$ |
| Characteristic vector of subset $S$ | Column vector $\chi_S \in \{0, 1\}^n$ | Row vector $\chi_S$ (or $\mathbf 1_S$) | $\chi_S^{\text{col}} = (\chi_S^{\text{row}})^T$ |
| Backward preimage pull | $M_w^T e_q = \chi_{w^{-1}(\{q\})}$ | $\chi_{w^{-1}(q)}$ (column of $D_w$) | $(M_w^T e_q)_i = (D_w)_{i, q}$ |
| Forward image push | $\chi_S \mapsto \operatorname{supp}(M_w \chi_S) = Sw$ | $\chi_S D_w$ has support $Sw$ | $M_w \chi_S = (\chi_S^{\text{row}} D_w)^T$ |
| Reset threshold | $\operatorname{rt}(\mathcal A) = \min\{|w| : |Qw| = 1\}$; $\operatorname{rt}_q(\mathcal A) = \min\{|w| : Qw = \{q\}\}$ | $\operatorname{rt}(A)$ | Identical |
| Pure compression & Avoid-or-compress | $c(S) = \min\{|w| : |Sw| < |S|\}$; $\operatorname{ac}(S, A) = \min\{|w| : |Sw| < |S| \text{ or } A \not\subseteq Sw\}$ | $c(S), \operatorname{ac}(S, A)$ | Identical |
| Defect / Codimension | $m = n - |S|$; protected $q = n - |A|$ | $m = n - s$, $q = n - r$ | Identical |
| Pair-merge graph (horizon $h$) | $P_h = (Q, \{\{u, v\} : d_{\text{pair}}(u, v) \le h\})$ | $P_h$ (Ch. 1–5) / $E_t$ (Ch. 6–10, PR #31–#34) | $P_h = E_h$ |
| Corank profile | $D(L) = \max_{|w| \le L}(n - |Qw|)$ | $D(L)$ / $D_n(L)$ | Identical |
| Compress-with-another | $\mu(q) = \min_{r \ne q} d_{\text{pair}}(q, r)$ | $\mu(q)$ (`papers/figure3/main.tex`) | Identical |

> **Warning on Matrix Multiplication Order.** Because we act on **column** state vectors $e_i$ on the left by $M_w$ ($M_w e_i = e_{i \cdot w}$), word concatenation $w = u v$ corresponds to **reversed** matrix multiplication $M_{uv} = M_v M_u$, whereas backward preimage operators $M_w^T$ compose covariantly in word order: $M_{uv}^T = M_u^T M_v^T$.

---

## 3. Core Mathematical Objects Across Theories

### 3.1 Tensor-Krylov & Linear/Lattice Invariants (Notes 02, 03, 11)
- **Transition lattice**: $\mathcal L_{\le L}(\mathcal A) := \mathbb Z\text{-span}\{M_w : |w| \le L\} \subseteq M_n^{\text{col}=c}(\mathbb Z)$; saturation lengths $L_{\mathbb Q}(\mathcal A), L_{\mathbb Z}(\mathcal A)$.
- **Truncated subset-incidence module**: $\mathcal I_{\le r}(Q; R) := \bigoplus_{k=1}^r R^{\binom{Q}{k}}$ of rank $D_r(n) = \sum_{k=1}^r \binom{n}{k}$, with embedding $\phi_{\le r}(\chi_A)_T = \mathbf 1_{T \subseteq A}$ ($1 \le |T| \le r$), all-ones target $\mathbf 1_{\le r}$, and descended backward operator $\mathcal M_{a, \le r}^*$.
- **Tensor-Krylov module & hitting times**: $K_L^{(r)}(\mathcal A, q; R) = R\text{-span}\{\chi_{w^{-1}(q)}^{\otimes r} : |w| \le L\}$; hitting time $\tau_r^R(\mathcal A, q) = \inf\{L : \mathbf 1^{\otimes r} \in K_L^{(r)}(\mathcal A, q; R)\}$; global $\tau_r^R(\mathcal A) = \min_q \tau_r^R(\mathcal A, q)$; tensor-synchronization order $\sigma_R(\mathcal A) = \min\{r : \tau_r^R(\mathcal A) = \operatorname{rt}(\mathcal A)\}$.
- **Minimal denominator & Smith Normal Form**: $D(\mathcal A, q, r; L) := \min\{d \in \mathbb Z_{\ge 1} : d\,\mathbf 1_{\le r} \in K_L^{(r)}(\mathcal A, q; \mathbb Z)\}$ (when $\tau_r^{\mathbb Q} \le L$), determined by invariant factors $S = U A V$ via $D = \operatorname{lcm}_i (s_i / \gcd(s_i, (U\mathbf 1_{\le r})_i))$.

### 3.2 Exterior-Power, Spectral, and Adelic Objects (Notes 01, 04, 09, 10, 12)
- **Shared-word tensor transfer**: $A_r := \sum_{a \in \Sigma} M_a^{\otimes r}$, $A_r^L = \sum_{w \in \Sigma^L} M_w^{\otimes r}$.
- **Signed & unsigned exterior transfer**: $\mathcal E_r = \sum_a (\bigwedge^r M_a)^{\otimes 2}$, diagonal restriction $B_r = \mathcal E_r|_{\mathcal D_r} \in \mathbb Z_{\ge 0}^{\binom{n}{r} \times \binom{n}{r}}$, signed sum $E_2^{\text{signed}} = \sum_a \bigwedge^2 M_a$.
- **Spectral radii**: $\rho_2(\mathcal A) := \rho(B_2) / k$ (pair-contraction spectral radius); $\rho_{\text{mix}}(\mathcal A) := \max\{|\lambda| : \lambda \in \operatorname{Spec}(k^{-1} A_1) \setminus \{1\}\}$ (subdominant Markov mixing radius).
- **Co-synchronization matrix & adelic slope gap**: $C_{2, L} = \sum_{w \in \Sigma^L} M_w^T M_w$, $\gamma_2(\mathcal A) = \liminf_{L \to \infty} \frac{1}{L}(\log\|C_{2, L}\|_F - \frac{1}{n}\log|\det C_{2, L}|)$.
- **Fiber sizes & Rényi-2 entropy**: $f_q(w) = |w^{-1}(\{q\})|$; $H_\alpha(w) = \frac{1}{1-\alpha}\log \sum_q (f_q(w)/n)^\alpha$ ($\alpha \to 1$ Shannon, $\alpha = 2$ Rényi-2).

### 3.3 Topological, Algebraic-Geometric, Convex, and Representation Objects (Notes 06–09)
- **Merge-independence flag complex**: $\Delta_h(\mathcal A) := \operatorname{Ind}(P_h)$ (faces = $P_h$-independent subsets; Alexander dual $\Delta_h(\mathcal A)^\vee$ = complements of non-independent sets / covers).
- **Backward preimage complex**: $\mathcal B_L(\mathcal A, q) := \downarrow\{w^{-1}(\{q\}) : |w| \le L\}$ (order ideal / simplicial complex generated by depth-$\le L$ preimages).
- **Boolean coordinate ring**: $\mathbb K[Q] := \mathbb K[x_0, \dots, x_{n-1}] / (x_i^2 - x_i)$, filtered by degree $\mathbb K[Q]_{\le r} \cong \mathcal I_{\le r}(Q; \mathbb K)^*$.
- **Tropical Bellman operator**: $(T^{\text{trop}} d)_{\{u, v\}} = 1 + \min_{a \in \Sigma} d_{\{ua, va\}}$ over $(\mathbb R \cup \{+\infty\}, \min, +)$.
- **Preimage polytope & conic hull**: $\Pi_L(\mathcal A, q) := \operatorname{conv}\{\chi_{w^{-1}(q)} : |w| \le L\} \subset [0, 1]^n$; $K_L^{(r), +}(\mathcal A, q) = \operatorname{cone}\{\chi_{w^{-1}(q)}^{\otimes r} : |w| \le L\}$.
- **Augmentation & radical modules**: $V = \operatorname{Aug}_{\mathbb K}(Q) = \{v \in \mathbb K^n : \mathbf 1^T v = 0\}$ ($\dim V = n - 1$); transition algebra $R(\mathcal A) \subseteq \operatorname{End}(V)$; Jacobson radical $J = \operatorname{Jac}(R(\mathcal A))$; radical module $T = V J$ ($h = \dim T$); head $H = V / T$ ($d = n - 1 - h$).

---

## 4. Representation Conversion Map

| Source Framework | Target Framework | Exact Mathematical Map / Functor | Location |
| --- | --- | --- | --- |
| Subset preimage $A = w^{-1}(q)$ | Degree-$r$ Tensor-Krylov $\mathcal I_{\le r}(Q; R)$ | $\phi_{\le r}(\chi_A)_T = \prod_{i \in T}\chi_A(i)$ | [Note 03 §1](03_tensor_krylov_hierarchy.md) |
| $\mathcal I_{\le r}(Q; \mathbb K)^*$ | Boolean polynomial ring $\mathbb K[Q]_{\le r}$ | $e_T^* \leftrightarrow \prod_{i \in T} x_i$ (interpolating hypersurface degree) | [Note 07 §1](07_algebraic_and_tropical_geometry.md) |
| Simplicial subcomplex $K \subset 2^Q$ | Degree-$(d+2)$ Euler functional | $\Omega_{K, v}(\phi_{\le d+2}(\chi_A)) = \chi_A(v)\tilde\chi(K[A])$ | [Note 03 §3](03_tensor_krylov_hierarchy.md), [Note 06 §2](06_algebraic_topology_and_simplicial_complexes.md) |
| Short-pair graph $P_h$ | Independence complex $\Delta_h(\mathcal A)$ & Stanley–Reisner ideal $I_{\Delta_h}$ | $P_h$-independent $S \iff S \in \Delta_h \iff Q \setminus S$ covers $P_h$ | [Note 06 §1](06_algebraic_topology_and_simplicial_complexes.md) |
| Two-sided polytopes $\mathcal K_t \subseteq \mathcal P_h$ | Conic / LP dual of $K_L^{(2), +}$ | Clique-cover inequalities $\leftrightarrow$ polar dual of safe-set cone | [Note 08 §1](08_convex_conic_and_sos_geometry.md), [Note 13 §2](13_bridge_to_prior_cerny_research.md) |
| $A_2 = \sum_a M_a^{\otimes 2}$ | $\mathfrak S_2$-isotypic blocks | $A_2 \cong A_1 \oplus B_2 \oplus (\sum_a \bigwedge^2 M_a)$ | [Note 09 §1](09_representation_theory_and_semigroups.md) |
| Quotient DFA $\mathcal A / \sigma$ | $\mathcal I_{\le r}(Q; R)$ | Contravariant split injection $\pi^* : \mathcal I_{\le r}(Q/\sigma; R) \hookrightarrow \mathcal I_{\le r}(Q; R)$ | [Note 09 §4](09_representation_theory_and_semigroups.md) |
| Fiber vector $(f_0(w), \dots, f_{n-1}(w))$ | Exterior norm & Rényi-2 entropy | $e_2(f) = \|\bigwedge^2 M_w\|_F^2 = \frac{n^2}{2}(1 - e^{-H_2(w)})$ | [Note 04 §2](04_exterior_square_and_spectral_geometry.md), [Note 12 §1](12_information_theory_and_placed_tensors.md) |

### 3.4 Round 3 Unified Objects (Notes 14–18)
- **Filtered incidence-transfer system**: $\mathcal V(\mathcal A; R) = (V_{\le r}(Q; R), \mathcal F_{\Sigma, \le r}, \varepsilon)$, where $\mathcal F_{a, \le r}(e_T) = e_{Ta}$ satisfies $\mathcal F_{a, \le r}^T = \mathcal M_{a, \le r}^*$, $\operatorname{gr}_r(\mathcal F_\Sigma) = B_r$, and $\varepsilon(\mathcal F_w \omega) = \varepsilon(\omega)$ ([Note 14 §1–2](14_unified_incidence_tensor_theory.md)).
- **$\mathfrak S_m$-isotypic Young transfer blocks**: $E_m^{(\mu)}$ ($\mu \vdash m$) appearing with multiplicity $\left\{\begin{matrix} r \\ m \end{matrix}\right\} \dim V_\mu$ in $\chi_{A_r}(\lambda)$, obeying $\rho(E_m^{(\mu)}) \le \rho(B_m)$ ([Note 14 §2](14_unified_incidence_tensor_theory.md)).
- **$t$-Adic incidence resolvent**: $\mathcal G_{\mathcal A}^{(r)}(t) = (I - t\mathcal F_{\Sigma, \le r})^{-1} \in M_{D_r(n)}(\mathbb Z[[t]])$ whose $t$-adic valuations $\operatorname{ord}_t$ recover $d_{\text{pair}}, c(S), \operatorname{ac}(S, A), \operatorname{rt}_q$ while $\operatorname{gr}_2(\mathcal G(1/k)) = N_2^T$ ([Note 14 §3](14_unified_incidence_tensor_theory.md)).
- **Stanley–Reisner safe-set subspace**: $\mathcal L_t(\mathcal A) = \{v \in \mathcal I_{\le 2}(Q; \mathbb Q) : v_e = 0\ \forall e \in E(P_t)\}$ ([Note 14 §4](14_unified_incidence_tensor_theory.md)).
- **Multi-word orbit tensor**: $\Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r) = \sum_{x \in Q} \bigotimes_{j=1}^r e_{x w_j}$, specializing at $r = 2$ to $M_u M_v^T$ and at equal words to $\mathcal D_{\text{arith}}^{(\alpha)}(w)$ ([Note 15](15_automaton_arithmetic_tensor_geometry.md)).
- **$p$-Adic depth & phase-subdivision families**: $\mathcal P_{2^2}$ ($n = 6$), $\mathcal P_{p, k}$ ($n = 2p^k + 3$, $D_{\min} = p^k$), $\mathcal T_p^{[d]}$ ($d$-fold phase subdivision, gap $d$), and `BinaryTorsion_n7` ([Note 16](16_padic_depth_hierarchy_and_torsion_gaps.md)).
- **Cyclic $m$-gap complex**: $I_m(C_n) = C(n, n - m)^\vee$ and linear $I_m(P_N)$ governing homotopy of $\mathcal B_{(k-1)n}(\mathcal C_n, 0)$ ([Note 17 §1](17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md)).

### 3.5 Round 4 Unified Theorem-Transfer Objects (Notes 19–24)
- **DFA Categories**: $\mathbf{DFA}_{\mathrm{surj}}$ and $\mathbf{DFA}_{\mathrm{cong}}$ (pushforward-naturality categories vs. non-natural pullback $\pi^*$; [Note 19 §1](19_unified_theorem_transfer_theory.md)).
- **Hochster–Fröberg Betti Transfer**: $\beta_{i, \sigma}(S/I_{\Delta_h(\mathcal A)}) = \tilde\beta_{|\sigma|-i-1}(\Delta_h(\mathcal A)|_\sigma)$ ([Note 19 §3](19_unified_theorem_transfer_theory.md)).
- **Universal Cyclic-Gap Deficit**: $D_{\text{int}}(L) = 8\binom{L+2}{3}$, $D_{\text{bnd}}(L, r) = E(L+1) + 2r$ for exact $\mathcal C_n$ and $\mathrm{AGV}\_W_n$ reset times ([Note 20 §1–2](20_exact_reset_dynamics_spectral_tower_and_control.md)).
- **Higher Secular PDE & Control**: Anisotropic Dirichlet operator $L_r = -\sum_{k=1}^r (\partial_{k-1} - \partial_k)^2$ on $\Delta_{r-1}$ and optimal biased spectral rate $\rho_2^*(\mathcal C_n; p_a^*)$ ([Note 20 §4](20_exact_reset_dynamics_spectral_tower_and_control.md)).
- **Global & Binary 2-Power Torsion Witnesses**: $\mathcal G_p$ ($n=p+2$), $\mathcal A_7$ ($n=7, F_7$-torsion), $F_7^-$-minor DFA, `deg2_pure_pp_n5` ($n=5, r=2$), `binary_pure_pp_n7`, `binary_pure_pp_n8`, `binary_3way_rankdrop_n6`, `ingleton_violator_n4`, `instant_mix_binary_Mn` ([Notes 21–22](21_arithmetic_torsion_theory_2_0.md)).
- **Constant-Size Safe-Pair Subspace**: $\mathcal L_{h-t}^{\text{size}}(\mathcal A) = \mathcal L_{h-t}(\mathcal A) \cap \bigcap_{i \in Q} \ker \ell_i$ of dimension $\binom{n}{2} - |E(P_{h-t})|$ ([Note 23 §1](23_cerny_fusion_extremal_and_complexity.md)).
