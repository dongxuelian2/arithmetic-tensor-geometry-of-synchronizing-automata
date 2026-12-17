# Theory Index, Dependency Graph & Literature Provenance

This master index catalogs all theorems, propositions, definitions, failure logs, and computational artifacts across Rounds 1–3, maps their logical dependencies, documents the Round 1–3 errata audits, and strictly classifies every claim by provenance.

---

## 1. Theorem & Result Dependency Registry

| ID | Result | Epistemic Status | Provenance | Depends On | Source |
| --- | --- | --- | --- | --- | --- |
| `Prop F.1` | $\operatorname{rank}_K(M_w) = |Qw|$, $\bigwedge^2 M_w = 0 \iff$ reset | **[Proved Unconditionally]** | Classical | — | [Foundations](notes/foundations.md) |
| `Prop 1.1` | Sharpened Matrix Adelic Inequality ($-\frac{\lambda}{2}\log q$) | **[Proved Unconditionally]** | New Result (sharpening OAI eq. 1.1) | SNF, Hadamard, Jensen | [Note 01 §2](notes/01_atg_literature_audit.md) |
| `Thm 2.1` | Monotonicity Polarity Obstruction for $\mathcal T_{\mathcal A}^{(L)}$ | **[Proved Conditionally on OpenAI ETG/ATG]** | New Result | OpenAI Thm 1.1 / A.3 | [Note 02 §1](notes/02_obstructions_and_polarity.md) |
| `Thm 2.2` | Exact Černý Lattice Saturation $L_{\mathbb Q} = L_{\mathbb Z} = 2n - 3$ | **[Proved Unconditionally]** | New Result | Matrix units, cyclic diff | [Note 02 §2](notes/02_obstructions_and_polarity.md) |
| `Cor 2.3` | Early saturation of $\mathcal T_{\mathcal C_n}^{(\le L)}$ | **[Proved Conditionally on OpenAI ETG/ATG]** | Natural Corollary | `Thm 2.2` | [Note 02 §2](notes/02_obstructions_and_polarity.md) |
| `Thm 2.4` | $\chi_{A_1(\mathcal C_n)}(\lambda) = \lambda(\lambda-1)^{n-1}-2$ & $\operatorname{SNF}(A_1^L)$ | **[Proved Unconditionally]** | New Result | Matrix det lemma, $\mathbb F_2$ rank | [Note 02 §3](notes/02_obstructions_and_polarity.md) |
| `Thm 2.5` | Border vs exact rank dichotomy for $R_{r, L}$ / $C_{2, L}$ | **[Proved Unconditionally]** + **[Conditional]** | New Result | `Thm 4.1`, `Thm 10.2` | [Note 02 §4](notes/02_obstructions_and_polarity.md) |
| `Thm 3.1` | Truncated subset-incidence descent $\mathcal I_{\le r}(Q)$ | **[Proved Unconditionally]** | New Result | Multilinearity on $\{0,1\}^n$ | [Note 03 §1](notes/03_tensor_krylov_hierarchy.md) |
| `Thm 3.2` | Krylov monotonicity, local-global ($\mathbb Z_p$), $D_r(n)-1$ | **[Proved Unconditionally]** | New Result (generalizing Krylov) | `Thm 3.1`, SNF | [Note 03 §2](notes/03_tensor_krylov_hierarchy.md) |
| `Thm 3.3` | Graph-Euler & Simplicial-Euler Tensor Obstructions | **[Proved Unconditionally]** | New Result | `Thm 3.1` | [Note 03 §3](notes/03_tensor_krylov_hierarchy.md) |
| `Thm 3.4` | Exact Tensor-Krylov Spectrum of $\mathcal C_n$ ($\sigma = 3$) | **[Proved Unconditionally]** | New Result | `Thm 3.2`, `Thm 3.3` | [Note 03 §4](notes/03_tensor_krylov_hierarchy.md) |
| `Thm 3.5` | $\mathbb Z/p^e\mathbb Z$ modular extension $e(D_r(n)-2)+1$ (sink-SCC guarded) | **[Proved Unconditionally]** | New Result (generalizing Frankl–Pin/Kari) | `Thm 3.1`, Jordan–Hölder | [Note 03 §6](notes/03_tensor_krylov_hierarchy.md) |
| `Thm 4.1` | Sign-free exterior transfer $B_r$ & $\rho_2(\mathcal A) < 1 \iff$ sync | **[Proved Unconditionally]** | New Result | `Prop F.1`, Perron–Frobenius | [Note 04 §1](notes/04_exterior_square_and_spectral_geometry.md) |
| `Thm 4.2` | Elementary Symmetric Fiber Norm Identity | **[Proved Unconditionally]** | New Result | `Thm 4.1` | [Note 04 §2](notes/04_exterior_square_and_spectral_geometry.md) |
| `Thm 4.3` | Adelic Slope Gap $\gamma_2(\mathcal A) \ge \frac{n-1}{n}\log(1/\rho_2)$ | **[Proved Unconditionally]** | New Result | `Thm 4.1`, Weyl, Jordan form | [Note 04 §3](notes/04_exterior_square_and_spectral_geometry.md) |
| `Thm 6.1` | Flag-complex & Stanley–Reisner duality for $\Delta_h(\mathcal A)$ | **[Proved Unconditionally]** | Natural Synthesis | `Thm 3.1`, $P_h$ | [Note 06 §1](notes/06_algebraic_topology_and_simplicial_complexes.md) |
| `Thm 6.2` | Euler–Möbius poset & combinatorial Alexander duality | **[Proved Unconditionally]** | Classical + Corollary | `Thm 3.3`, `Thm 6.1` | [Note 06 §2](notes/06_algebraic_topology_and_simplicial_complexes.md) |
| `Thm 6.3` | Homology phase transitions of $\mathcal B_L(\mathcal C_n, 0)$ ($S^1 \to S^{n-2} \to 0$) | **[Proved Unconditionally]** | New Result | `Thm 3.4` Step 1 | [Note 06 §3](notes/06_algebraic_topology_and_simplicial_complexes.md) |
| `Thm 7.1` | Boolean ring $\mathbb K[Q]_{\le r}^0$ separating hypersurface degree | **[Proved Unconditionally]** | Natural Corollary | `Thm 3.1`, `Def 3.1` | [Note 07 §1](notes/07_algebraic_and_tropical_geometry.md) |
| `Thm 7.2` | Plücker-line criterion on $\operatorname{Gr}(s, n)$ & proof of `JMAP` | **[Proved Unconditionally]** | Classical + New Proof of `JMAP` | Exterior algebra, Plücker | [Note 07 §2](notes/07_algebraic_and_tropical_geometry.md) |
| `Thm 7.3` | Tropical Bellman fixed point $d^*$ & tropical vs PF dichotomy | **[Proved Unconditionally]** | Classical + Synthesis | `Thm 10.1` | [Note 07 §3](notes/07_algebraic_and_tropical_geometry.md) |
| `Thm 8.1` | Universal conic obstruction $\tau_2^+ = \operatorname{rt}_q$ & LP clique duality | **[Proved Unconditionally]** | New Result + Classical LP | `Thm 3.5(3)` | [Note 08 §1](notes/08_convex_conic_and_sos_geometry.md) |
| `Thm 8.2–8.3` | Lagrange size-spectrum escape polynomials & $D_r(n)-1$ bound | **[Proved Unconditionally]** | New Result | `Thm 3.1`, Stirling numbers | [Note 08 §2](notes/08_convex_conic_and_sos_geometry.md) |
| `Thm 8.4` | Exact $\ell_2$-margin $\operatorname{dist}_2(\mathbf 1, \Pi_{(k-1)n}(\mathcal C_n, 0)) = \frac{n-k}{\sqrt{n}}$ | **[Proved Unconditionally]** | New Result | `Thm 3.4` Step 1, Cauchy–Schwarz | [Note 08 §3](notes/08_convex_conic_and_sos_geometry.md) |
| `Thm 9.1` | $\mathfrak S_2$-isotypic factorization $\chi_{A_2} = \chi_{A_1}\chi_{B_2}\chi_{E_2^{\text{signed}}}$ | **[Proved Unconditionally]** | New Result | `Thm 4.1`, $\mathfrak S_2$ rep | [Note 09 §1](notes/09_representation_theory_and_semigroups.md) |
| `Thm 9.2` | Wielandt sign-cancellation inequality $\rho(E_2^{\text{signed}}) \le \rho(B_2)$ | **[Proved Unconditionally]** | Natural Corollary | `Thm 9.1`, Wielandt | [Note 09 §1](notes/09_representation_theory_and_semigroups.md) |
| `Thm 9.3` | Radical/cut duality in $\mathcal I_{\le 1}$ & Reynolds anchor realization | **[Proved Unconditionally]** | Classical (RV26) + New Realization | Maschke, $\mathcal I_{\le r}$ | [Note 09 §2](notes/09_representation_theory_and_semigroups.md) |
| `Thm 9.4` | Split-injection congruence functoriality $\tau_r^R(\mathcal A/\sigma, C) = \tau_r^R(\mathcal A, C)$ | **[Proved Unconditionally]** | New Result | `Thm 3.1`, `Thm 3.2` | [Note 09 §3](notes/09_representation_theory_and_semigroups.md) |
| `Thm 10.1` | Exact secular equation & 2-term asymptotics of $\rho_2(\mathcal C_n)$ | **[Proved Unconditionally]** | New Result (solves Conj. 5.2) | `Thm 4.1`, Chebyshev recurrence | [Note 10 §1](notes/10_spectral_markov_and_pair_dynamics.md) |
| `Thm 10.2` | Coupling spectral-gap domination $\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A)$ | **[Proved Unconditionally]** | New Result | `Thm 4.1`, TV coupling | [Note 10 §2](notes/10_spectral_markov_and_pair_dynamics.md) |
| `Thm 10.3` | Fundamental matrix $N_2$ bound $\max\mathbb E[T_{\text{merge}}] \ge (1-\rho_2)^{-1}$ | **[Proved Unconditionally]** | Natural Corollary | `Thm 4.1`, Perron–Frobenius | [Note 10 §3](notes/10_spectral_markov_and_pair_dynamics.md) |
| `Thm 11.1` | SNF minimal denominator & pure prime-power criterion | **[Proved Unconditionally]** | New Result (via SNF) | `Thm 3.2(2)` | [Note 11 §1](notes/11_arithmetic_lattices_and_padic_torsion.md) |
| `Thm 11.2` | Infinite degree-1 prime torsion family $\mathcal T_p$ ($\tau_1^{\mathbb F_p} > \tau_1^{\mathbb Q}$) | **[Proved Unconditionally]** | New Result (solves Prob. 3(1)) | `Def 3.1` | [Note 11 §2](notes/11_arithmetic_lattices_and_padic_torsion.md) |
| `Prop 11.3` | Hadamard/SNF $n=5$ threshold for pure prime-power $\{0,1\}$-matrices | **[Proved Unconditionally]** | Classical + Explicit Witness | `Thm 11.1`, Hadamard | [Note 11 §3](notes/11_arithmetic_lattices_and_padic_torsion.md) |
| `Thm 12.1` | Exact Rényi-2 fiber-entropy identity & Jensen $B_2^L$ bound | **[Proved Unconditionally]** | New Result | `Thm 4.2`, Jensen | [Note 12 §1](notes/12_information_theory_and_placed_tensors.md) |
| `Thm 14.1` | Filtered Incidence-Transfer adjunction & Pontryagin $\mathbb Q/\mathbb Z$ duality | **[Proved Unconditionally]** | New Unified Result | `Thm 3.1`, `Thm 11.1` | [Note 14 §1](notes/14_unified_incidence_tensor_theory.md) |
| `Thm 14.2` | $\operatorname{gr}_r(\mathcal F_\Sigma)=B_r$, $\mathfrak S_r$-Stirling decomposition of $A_r$, & spectral tower | **[Proved Unconditionally]** | New Unified Result | `Thm 4.1`, `Thm 9.1` | [Note 14 §2](notes/14_unified_incidence_tensor_theory.md) |
| `Thm 14.3` | Non-Archimedean $t$-adic resolvent $\mathcal G_{\mathcal A}^{(r)}(t)$, decay rate $\rho_2$, & reset sandwich | **[Proved Unconditionally]** | New Unified Result | `Thm 4.2`, `Thm 10.3` | [Note 14 §3](notes/14_unified_incidence_tensor_theory.md) |
| `Thm 14.4` | Safe-set forward linearity & Stanley–Reisner subspace $\mathcal L_{h-t}(\mathcal A)$ | **[Proved Unconditionally]** | New Result | `Thm 6.1`, `Thm 14.1` | [Note 14 §4](notes/14_unified_incidence_tensor_theory.md) |
| `Thm 14.5` | Double morphism functoriality & spectral congruence domination $\rho_r(\mathcal A/\sigma)\le\rho_r(\mathcal A)$ | **[Proved Unconditionally]** | New Result | `Thm 9.4`, `Thm 14.1` | [Note 14 §5](notes/14_unified_incidence_tensor_theory.md) |
| `Thm 15.1` | Right-Cayley monotonicity & polarity reversal on $\Delta_S^{(3)}(w_1,w_2,w_3)$ | **[Proved Unconditionally]** + **[Conditional]** | New Result | OpenAI ETG/ATG | [Note 15 §1](notes/15_automaton_arithmetic_tensor_geometry.md) |
| `Thm 15.2` | Diagonal Adelic–Rényi-2 Fiber-Entropy Chain $\mathcal D_{\text{arith}}^{(\alpha)}(w)$ | **[Proved Unconditionally]** + **[Conditional]** | New Result | `Thm 12.1`, SNF | [Note 15 §2](notes/15_automaton_arithmetic_tensor_geometry.md) |
| `Thm 15.3` | Bipartite fiber-intersection $M_u M_v^T$ adelic bound & coupled modular rank drop | **[Proved Unconditionally]** | New Result | `Prop 1.1`, SNF | [Note 15 §3](notes/15_automaton_arithmetic_tensor_geometry.md) |
| `Thm 15.4` | Multi-word Shearer half-perimeter & `ENT1–CP1` entropic cone-tap inequalities | **[Proved Unconditionally]** | Synthesis + New Realization | `Note 12 §2` | [Note 15 §4](notes/15_automaton_arithmetic_tensor_geometry.md) |
| `Thm 16.1` | Exact $n=6$ threshold for degree-1 pure prime-power torsion (`PurePP_n6`) | **[Proved Unconditionally]** | New Result (solves Prob 3(2)) | `Prop 11.3`, Hadamard | [Note 16 §1](notes/16_padic_depth_hierarchy_and_torsion_gaps.md) |
| `Lem 16.2` & `Thm 16.2` | Arbitrary $p$-adic depth separation hierarchy $\mathcal P_{p,k}$ ($D_{\min}=p^k$) | **[Proved Unconditionally]** | New Result | `Thm 11.1`, `Thm 16.1` | [Note 16 §2](notes/16_padic_depth_hierarchy_and_torsion_gaps.md) |
| `Thm 16.3` | $d$-Fold phase subdivision $\mathcal T_p^{[d]}$ (unbounded gap $d$) & `BinaryTorsion_n7` | **[Proved Unconditionally]** | New Result (solves Prob 3(3)) | `Thm 11.2`, `Thm 16.2` | [Note 16 §3](notes/16_padic_depth_hierarchy_and_torsion_gaps.md) |
| `Thm 16.4` | Unconditional support-reduction upper bound $\tau_1^{\mathbb F_p} \le \lfloor n/2 \rfloor \tau_1^{\mathbb Q}$ | **[Proved Unconditionally]** | New Result | `Thm 14.1(2)` | [Note 16 §3](notes/16_padic_depth_hierarchy_and_torsion_gaps.md) |
| `Lem 17.1` & `Thm 17.1` | Exact homotopy classification of $I_m(P_N)$ and $\mathcal B_{(k-1)n}(\mathcal C_n, 0) = C(n,k)$ | **[Proved Unconditionally]** + Literature | New Proof + Adamaszek/Kozlov (solves Prob 6(1)) | `Thm 6.2`, `Thm 6.3` | [Note 17 §1](notes/17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md) |
| `Thm 17.2` | Exact two-term asymptotics of $\rho_{\text{mix}}(\mathcal C_n)$ & $4n$ gap ratio | **[Proved Unconditionally]** | New Result (solves Prob 8(1)) | `Thm 2.4`, `Thm 10.1` | [Note 17 §2](notes/17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md) |
| `Thm 17.3` | Nilpotent mixing ($\rho_{\text{mix}}=0 \iff P_1|_V$ nilp.) & exact $\gamma_2(\mathcal C_n) \sim \frac{\pi^2}{8n^3}$ | **[Proved Unconditionally]** | New Result (solves Prob 8(1)–(2)) | `Thm 4.3`, `Thm 10.1` | [Note 17 §3](notes/17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md) |
| `Prop 18.1` | Cyclic-orbit degree-2 Krylov bound & `TwoBlock` degree-2 safe-set rank separation | **[Proved Unconditionally]** + **[Computational]** | New Result + Bridge | `Thm 3.4`, `Thm 14.4` | [Note 18 §2–3](notes/18_extremal_classification_and_cerny_fusion.md) |
| `Thm 19.1–19.4` | **Round 4**: Six Theorem-Transfer Bridges, Categorical Naturality, Hochster Betti & $t$-Adic Moments | **[Proved Unconditionally]** | New Unified Result | `Thm 6.1`, `Thm 14.1–14.5` | [Note 19](notes/19_unified_theorem_transfer_theory.md) |
| `Thm 20.1–20.4` | Universal Cyclic-Gap $\mathbb E[T_{\text{reset}}(\mathcal C_n)]$, `AGV_W_n` Duality, Schoenberg $-\Delta_*\|_V \succ 0$, `W11` Exp Gap, & $M_n$ Mixing | **[Proved Unconditionally]** | New Results (solves Prob 9(1)–(2) & `Thm 17.3(2)`) | `Thm 10.1`, `Thm 17.3` | [Note 20](notes/20_exact_reset_dynamics_spectral_tower_and_control.md) |
| `Thm 21.1–21.4` | Global $\mathcal G_p$ & $\mathcal A_7$, $n=4,r=2$ No-Go, $n=5,r=2$ & Binary `b7`/`b8` Pure $2$-Power, $\tau_1^{\mathbb F} \le n-1$, Artinian CE | **[Proved Unconditionally]** | New Results (solves Prob 3 global & binary $r=1$) | `Thm 14.1`, `Thm 16.1–16.4` | [Note 21](notes/21_arithmetic_torsion_theory_2_0.md) |
| `Thm 22.1–22.4` | Frobenius/Adelic Deficit, 3 Verified `F08` Bypasses, Binary 3-Way Drop (`V52`), Rényi-2 CE & Ingleton (`V56`) | **[Proved Unconditionally]** | New Results | `Note 15`, `F08` | [Note 22](notes/22_automaton_native_multi_site_atg_2_0.md) |
| `Thm 23.1–23.3` | Problem 4 $\operatorname{Ann}_{\le 2}(R_t)$ Rank-$n$ Capacity, Lasserre/Lovász $\vartheta$, `Prop 18.1` Repair & Fixed-$r$ $\mathrm{PTIME}$ | **[Proved Unconditionally]** + **[Computational]** | New Results (`V80`, `V13`, `W43`) | `Thm 14.4`, `Note 18` | [Note 23](notes/23_cerny_fusion_extremal_and_complexity.md) |
| `Blueprints 1–4` | Lean 4 / Mathlib Formalization Blueprints & Master Round 4 Audit / Refutation Registry | **[Proved Unconditionally]** + Audit | Round 4 Infrastructure | `Thm 20.1–21.4` | [Note 24](notes/24_lean4_formalization_blueprints_and_round4_audit.md) |

---

## 2. Theory Dependency Graph

```mermaid
flowchart TD
    F["Foundations (M_w, Lambda^r M_w, A_r)"] --> T22["Thm 2.2: C_n Lattice Saturation"]
    F --> T24["Thm 2.4: A_1(C_n) 2-adic SNF"]
    F --> T31["Thm 3.1: Subset-Incidence Descent I_{<=r}"]
    F --> T41["Thm 4.1: Sign-Free B_r & rho_2 < 1"]
    F --> T72["Thm 7.2: Plucker Grassmannian JMAP"]

    OAI["OpenAI 2026 ETG/ATG Preprints"] --> P11["Prop 1.1: Sharpened Matrix Adelic"]
    OAI --> T21["Thm 2.1: Polarity Obstruction (F01)"]
    T22 --> C23["Cor 2.3: T_{C_n} Saturation (F02)"]

    T31 --> T32["Thm 3.2: Krylov Bounds & Local-Global"]
    T31 --> T33["Thm 3.3: Graph & Simplicial Euler"]
    T31 --> T35["Thm 3.5: Z/p^e Z Modular Extension"]
    T31 --> T61["Thm 6.1: Flag Complex & Stanley-Reisner"]
    T31 --> T71["Thm 7.1: Boolean Ring Hypersurfaces"]
    T31 --> T82["Thm 8.2-8.3: Lagrange Size-Escape"]
    T31 --> T94["Thm 9.4: Congruence Split Injection"]

    T32 --> T34["Thm 3.4: Exact C_n Spectrum (sigma=3)"]
    T33 --> T34
    T34 --> T63["Thm 6.3: C_n Sphere Homology (F06)"]
    T34 --> T84["Thm 8.4: C_n l2-Margin"]

    T32 --> T111["Thm 11.1: SNF Minimal Denom & p^e"]
    T111 --> P113["Prop 11.3: Hadamard n=5 Threshold (F07)"]
    T32 --> T112["Thm 11.2: Degree-1 Torsion Family T_p"]

    T35 --> T81["Thm 8.1: Conic Obstruction & LP Dual"]
    T61 --> T62["Thm 6.2: Alexander Duality"]

    T41 --> T42["Thm 4.2: Fiber Norm Identity"]
    T41 --> T43["Thm 4.3: Adelic Slope Gap gamma_2"]
    T41 --> T91["Thm 9.1-9.2: S_2 Isotypic & Wielandt"]
    T41 --> T101["Thm 10.1: Exact rho_2(C_n) Asymptotics"]
    T41 --> T102["Thm 10.2: Mixing Domination rho_mix <= rho_2"]
    T102 --> T25["Thm 2.5: Border vs Exact R_{r,L} (F03)"]
    T42 --> T121["Thm 12.1: Renyi-2 Entropy & Jensen"]
    T101 --> T73["Thm 7.3: Tropical vs PF Dichotomy"]

    T31 --> U1["Thm 14.1: Filtered Incidence & Pontryagin Duality"]
    T41 --> U2["Thm 14.2: S_r Stirling & Spectral Tower"]
    T91 --> U2
    T103 --> U3["Thm 14.3: t-Adic Resolvent & Reset Sandwich"]
    T61 --> U4["Thm 14.4: Safe-Set Linearity in L_{h-t}"]
    T94 --> U5["Thm 14.5: Spectral Congruence Domination"]

    T121 --> A15["Thm 15.1-15.4: Orbit Tensors & Adelic Fiber Chain"]
    P11 --> A15

    T112 --> P16["Thm 16.1-16.4: n=6 Threshold, P_{p,k}, T_p^[d]"]
    P113 --> P16
    U1 --> P16

    T62 --> H17["Thm 17.1: C(n,k) Homotopy Classification"]
    T63 --> H17
    T24 --> M17["Thm 17.2-17.3: rho_mix(C_n) & Exact gamma_2"]
    T43 --> M17
    T101 --> M17
    U4 --> E18["Prop 18.1 & TwoBlock Degree-2 Fusion"]

    U1 --> T19["Thm 19.1-19.4: Theorem-Transfer Bridges & Hochster"]
    M17 --> T20["Thm 20.1-20.4: Cyclic-Gap Reset, AGV, Schoenberg, W11"]
    P16 --> T21["Thm 21.1-21.4: Global G_p/A_7, Binary b7/b8, tau<=n-1"]
    A15 --> T22["Thm 22.1-22.4: F08 Bypasses, V52 Binary 3-Way, Ingleton"]
    E18 --> T23["Thm 23.1-23.3: Ann_{<=2}(R_t) Size, Lasserre, PTIME"]
    T20 --> B24["Note 24: Lean 4 Blueprints & 128-Worker Step 5 Audit"]
    T21 --> B24
```

---

## 3. Round 1–4 Audit & Errata Resolved

During Round 4, a 128-worker Step 5 parallel research/audit pipeline (`48` Wave 1 + `80` Wave 2, independently checked in Python/SymPy) audited every tracked note `01`–`18` and `failure_logs/F08`, catching and repairing Tier-1/Tier-2 mathematical gaps (`notes/02, 03, 06–09, 14–18`, `F08`)—notably `Thm 16.2`'s exact depth-2 intersection proof & length-4 reset word `a_{2m+1} a_m a_{2m+1} a_m`, `Thm 14.1(3)`'s full SNF torsion criterion, `Thm 17.3(2)`'s all-$n \ge 3$ Schoenberg proof, `Prop 18.1(2)`'s Hypothesis (H), and `Note 18 §1`'s subset-Markov reset explanation—while blocking all `30` Step 5 hallucinations from entering formal theory. *(See [Note 24 §2–3](notes/24_lean4_formalization_blueprints_and_round4_audit.md) for the complete item-by-item ledger.)*

Every Round 1 and Round 2 proof was re-audited during Rounds 2–3; the four Round 1 mathematical corrections were resolved in Round 2, and during Round 3:
- **Publication-Quality Proof Audit**: Cleaned all informal draft phrasing across Notes 06, 07, 09, 10, 11, 12 and Failure Log `F05`; stated Theorem 9.1's $0 \subset \operatorname{Diag} \subset \operatorname{Sym}^2$ upper-triangular filtration directly, tightened Theorem 10.1–10.2 and Theorem 11.2, and verified Proposition 11.3's exact rational solution $M_5^T x = \mathbf 1$ ($2\cdot \mathbf 1 = r_1 + r_2 + r_3 + r_4$).
- **Empirical Corrections in Round 3**:
  - Identified that `CPR4` has $\rho_{\text{mix}} = 0$ via a $3 \times 3$ nilpotent Jordan block $(P_1|_V)^3 = 0$ (not $P_1 = \frac{1}{2}J_4$), requiring the nilpotency-check guard in `mixing_spectral_radius()` (`src/representation_tropical.py`).
  - Proved $\gamma_2(\mathcal C_n) = \frac{n-1}{n}\log(1/\rho_2(\mathcal C_n)) \sim \frac{\pi^2}{8n^3}$ (`Theorem 17.3(2)`), refuting the heuristic $\Theta(n^{-2})$ guess in Round 2 Problem 8.

*(Round 1 errata retained below for historical completeness:)*

1. **Theorem 3.4 Step 5 (`notes/03_tensor_krylov_hierarchy.md`)**: Corrected $a^{-1}(\{n-1\}) = \varnothing$ (previously stated $a^{-1}(\{q\}) = \{q\}$ for all $q \ge 1$) and replaced the erroneous preimage formula $\{b^{-q}(A) : A = w^{-1}(0)\}$ with the exact preimage decomposition: singletons $\{q - t\}$ ($0 \le t \le \min(q - 1, L)$) plus unshifted $\{u^{-1}(0) : |u| \le L - q\}$ (since $(u b^q)^{-1}(\{q\}) = u^{-1}(\{0\})$).
2. **Theorem 3.5 (`notes/03_tensor_krylov_hierarchy.md`)**: Added the missing sink-SCC intersection hypothesis when inferring $p^e \nmid |u^{-1}(S)|$ from synchronizability (backed by the explicit 3-state non-strongly-connected counterexample $a = [0, 0, 0], b = [0, 2, 1], S = \{1, 2\}$ where $\nu_2(|S|) = 1 > \nu_2(3)$ yet $2 \mid |w^{-1}(S)|$ for all $w$), and added explicit $p^e \mid \binom{|S|}{r}$ and $n \ge 2$ hypotheses in Parts (2)–(3).
3. **Theorem 4.3 (`notes/04_exterior_square_and_spectral_geometry.md`)**: Proved explicitly that nonsingularity of $C_{2, L}$ forces $\rho_2(\mathcal A) > 0$, and replaced the imprecise $O((k\rho_2)^L)$ estimate on $\mathbf 1^T B_2^L \mathbf 1$ and $\|\Delta_L\|_2$ with the exact Jordan-block bound $O(L^{m - 1}(k\rho_2)^L)$ ($m \le \binom{n}{2}$), showing $\frac{(n-1)(m-1)\log L}{n L} \to 0$ preserves $\gamma_2(\mathcal A) \ge \frac{n-1}{n}\log(1/\rho_2(\mathcal A))$.
4. **Theorem 2.2 & Theorem 2.5(3) (`notes/02_obstructions_and_polarity.md`)**: Clarified the $(n - 2, 0) \xrightarrow{ba} (0, 1)$ return to $d = 1$ in Theorem 2.2 Part 2 Subcase A2, and updated Theorem 2.5(3) to include Jordan-block polynomial prefactors $O(L^{m'-1}\rho_2^L)$ grounded in Theorem 10.2 ($\rho_{\text{mix}} \le \rho_2$).

---

## 4. Failure Logs & Dead-End Registry

| ID | Route | Status | Source |
| --- | --- | --- | --- |
| `F01` | Direct ETG/ATG pricing on $\mathcal T_{\mathcal A}^{(L)}$ | Invalidated (max-rank polarity) | [F01](failure_logs/F01_naive_word_tensor_polarity.md) |
| `F02` | Linear transition lattice $\mathcal L_{\le L}(\mathcal C_n)$ | Invalidated (saturates at $2n-3$, 0 torsion) | [F02](failure_logs/F02_linear_lattice_saturation.md) |
| `F03` | Exact vs. border rank of $R_{r, L}$ / $C_{2, L}$ | Invalidated for $H$; revived as $\gamma_2$ | [F03](failure_logs/F03_border_vs_exact_rank_R_L.md) |
| `F04` | Triangle / sunflower word filtering on $\Sigma^L$ | Blocked ($\Sigma^L$ entropy barrier) | [F04](failure_logs/F04_triangle_sunflower_filtering.md) |
| `F05` | State-compressed 3-site triple-merge tensor $T_h^{(3)}$ | Blocked (clique rank-1 polarity) | [F05](failure_logs/F05_state_compressed_3site_tensor.md) |
| `F06` | Simplicial homology of $\mathcal B_{\operatorname{rt}-1}(\mathcal A, q)$ | Invalidated (`AGV_W4..W6` contractible) | [F06](failure_logs/F06_preimage_complex_homology_obstruction.md) |
| `F07` | Small-$n$ random search for pure $\mathbb Z_p$ vs $\mathbb F_p$ torsion | Blocked at $n \le 4$ ($n \le 5$ DFAs); **resolved at $n = 6$** in Note 16 | [F07](failure_logs/F07_small_n_pure_prime_power_torsion.md) |
| `F08` | Single-site linear isolation of $\Delta_S^{(3)}$ from $\Delta_{\mathcal A}^{(3)}$ | Obstructed without $w_j$-fiber alignment of $S$; **3 bypasses in Note 22** | [F08](failure_logs/F08_non_fiber_aligned_orbit_subrank.md) |
