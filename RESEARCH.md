# Research Programme

## Target

Establish an interconnected, multi-disciplinary mathematical research infrastructure uniting **Arithmetic & Euclidean Tensor Geometry (ATG/ETG)**, **Tensor-Krylov algebraic invariants**, **algebraic topology**, **tropical/algebraic geometry**, **convex/conic optimization**, **representation theory**, **spectral pair dynamics**, and **classical Černý / Avoid-or-Compress theory**, with the **Černý conjecture** and **Open Problem 4** as long-term targets.

---

## Round 1 Status & Milestones (Audited & Corrected in Round 2)

1. **Mathematical Bridge & Literature Audit (`notes/01_atg_literature_audit.md`)**: Audited the four OpenAI 2026 ETG/ATG preprints, proved the sharpened integer-matrix adelic inequality (Proposition 1.1), and constructed the automaton-to-placed-tensor dictionary.
2. **Obstruction Analysis & Failure Preservation (`notes/02_obstructions_and_polarity.md`, `failure_logs/F01`–`F04`)**: Diagnosed polarity barriers (`F01`), Černý lattice saturation $L_{\mathbb Q} = L_{\mathbb Z} = 2n - 3$ (`F02`), $2$-adic $\operatorname{SNF}(A_1^L) = \operatorname{diag}(1,\dots,1,2^L)$, and the border-vs-exact rank dichotomy of $R_{r, L}$ (`F03`).
3. **Tensor-Krylov Hierarchy & Exterior-Square Positivity (`notes/03_tensor_krylov_hierarchy.md`, `notes/04_exterior_square_and_spectral_geometry.md`)**: Proved truncated subset-incidence descent $\mathcal I_{\le r}(Q)$, Graph/Simplicial-Euler obstructions, exact Černý spectrum ($\sigma = 3$), separation of `CPR4`/`Kari6`, prime torsion gaps, $\mathbb Z/p^e\mathbb Z$ modular extension bounds, sign-free $B_r$, Elementary Symmetric Fiber Norm Identity, and adelic slope gap $\gamma_2(\mathcal A)$.
4. **Round 1 Audit Fixes (Completed in Round 2)**: Corrected Theorem 3.4 Step 5's preimage classification, Theorem 3.5's sink-SCC & divisibility conditions (with explicit non-SC counterexample), and Theorem 4.3's $\rho_2 > 0$ & Jordan-block spectral bounds (plus Theorem 2.2/2.5(3) clarifications).

---

## Round 2 Status & Milestones — **Completed**

### 1. Breadth-First Cross-Theory Expansion (`notes/06`–`12`)
- **Algebraic Topology (`notes/06_algebraic_topology_and_simplicial_complexes.md`)**: Defined $\Delta_h(\mathcal A) = \operatorname{Ind}(P_h)$ and $\mathcal B_L(\mathcal A, q)$; proved Stanley–Reisner duality, combinatorial Alexander duality with Problem 4 vertex covers, and Černý sphere homology transitions ($S^1 \to S^{n-2} \to 0$); discovered contractible $\mathcal B_{\operatorname{rt}-1}$ counterexamples (`F06`).
- **Algebraic & Tropical Geometry (`notes/07_algebraic_and_tropical_geometry.md`)**: Proved Boolean coordinate-ring hypersurface characterization of $\tau_r^{\mathbb K}$, Plücker-line Grassmannian proof of `JMAP`, and tropical Bellman fixed-point vs Perron–Frobenius dichotomy.
- **Convex & Conic Geometry (`notes/08_convex_conic_and_sos_geometry.md`)**: Proved LP polar duality with clique polytopes $\mathcal K_t \subseteq \mathcal P_h$, Lagrange size-spectrum escape bounds $D_r(n) - 1$, and exact Černý $\ell_2$-margin $\frac{n - k}{\sqrt{n}}$ ($2 \le k \le n - 1$).
- **Representation Theory & Semigroups (`notes/09_representation_theory_and_semigroups.md`)**: Proved $\mathfrak S_2$-isotypic factorization $\chi_{A_2} = \chi_{A_1}\chi_{B_2}\chi_{E_2^{\text{signed}}}$, Wielandt sign-cancellation inequality, Reynolds anchor realization, and split-injection congruence functoriality $\tau_r^R(\mathcal A/\sigma, C) = \tau_r^R(\mathcal A, C)$.
- **Spectral Pair Dynamics (`notes/10_spectral_markov_and_pair_dynamics.md`)**: **Resolved Round 1 Conjecture 5.2** via exact Chebyshev secular equation and two-term asymptotics $\rho_2(\mathcal C_n) = 1 - \frac{\pi^2}{8(n-1/2)^3} - \frac{\pi^4}{192(n-1/2)^5} + O(n^{-6})$; proved Coupling Spectral-Gap Domination $\rho_{\text{mix}} \le \rho_2$ and $N_2$ merge-time bounds.
- **Arithmetic Lattices & $p$-Adic Torsion (`notes/11_arithmetic_lattices_and_padic_torsion.md`)**: Proved SNF minimal-denominator and pure prime-power criteria; **resolved Round 1 Open Problem 3(1)** via infinite degree-1 prime torsion family $\mathcal T_p$; established the $n = 5$ Hadamard/SNF $\{0,1\}$-matrix threshold for pure prime-power torsion (`F07`).
- **Information Theory & Placed Tensors (`notes/12_information_theory_and_placed_tensors.md`)**: Proved exact Rényi-2 fiber-entropy identity and Jensen $B_2^L$ bound, mapped `ENT1–CP1` Shearer contraction to ETG/ATG cone taps, and diagnosed 3-site state-compressed tensor polarity (`F05`).

### 2. Bridge to Prior Černý Research (`notes/13_bridge_to_prior_cerny_research.md`)
- Established explicit dictionary, cross-theory extremal atlas (`extremal_cross_theory_atlas.json`), and unified failure-route audit connecting `cerny-direct-attack` (`Problem 4`, `RV26`, `Multiscale Merge Graphs`, `Stable-Image Barriers`, `Anchors`, `Figure 3`) with ATG/Tensor-Krylov.

### 3. Reusable Mathematical Platform (`src/`, `THEORY_INDEX.md`, `notes/00_symbols_and_objects.md`)
- Added `src/extremal_database.py`, `src/simplicial_topology.py`, `src/representation_tropical.py`, `src/conic_and_torsion.py`, extended `src/automata.py`, expanded `src/verify_theorems.py` to 16 exact verification suites, and added `experiments/run_round2_experiments.py`.

---

## Round 3 Status & Milestones — **Completed**

### 1. Unified Filtered Incidence-Transfer Theory (`notes/14_unified_incidence_tensor_theory.md`)
- Established the master system $\mathcal V(\mathcal A; R) = (V_{\le r}(Q; R), \mathcal F_{\Sigma, \le r}, \varepsilon)$ and $t$-adic resolvent $\mathcal G_{\mathcal A}^{(r)}(t) = (I - t\mathcal F_{\Sigma, \le r})^{-1}$, proving exact forward–backward adjunction, Pontryagin $\mathbb Q/\mathbb Z$ torsion duality (`Thm 14.1`), full $\mathfrak S_r$-isotypic Stirling–Wedderburn factorization of $\chi_{A_r}(\lambda)$ & monotone spectral tower (`Thm 14.2`), $t$-adic valuation recovery & expected reset sandwich $\operatorname{rt} \le \mathbb E[T_{\text{reset}}] \le \mathbf 1^T N_2 \mathbf 1$ (`Thm 14.3`), safe-set forward linearity in $\mathcal L_{h-t}(\mathcal A)$ (`Thm 14.4`), and spectral congruence domination $\rho_r(\mathcal A/\sigma) \le \rho_r(\mathcal A)$ (`Thm 14.5`).

### 2. Automaton-Native ATG, $p$-Adic Depth Hierarchy, and Homotopy/Mixing Resolutions (`notes/15`–`17`)
- **Automaton ATG (`Note 15`)**: Multi-word orbit tensors $\Delta_{\mathcal A}^{(r)}$, Diagonal Adelic–Rényi-2 Fiber-Entropy Chain (`Thm 15.2`), coupled bipartite $M_u M_v^T$ modular rank drop (`Thm 15.3`), multi-word Shearer bounds (`Thm 15.4`), and fiber-alignment boundary (`F08`).
- **Complete Resolution of Open Problem 3 (`Note 16`)**: Sharp $n = 6$ threshold for degree-1 pure prime-power torsion (`PurePP_n6`, `Thm 16.1`), infinite arbitrary $p$-adic depth family $\mathcal P_{p, k}$ (`Thm 16.2`), $d$-fold phase subdivision $\mathcal T_p^{[d]}$ achieving linear unbounded torsion gap $d = N/(p+2)$ & binary gap-2 witness `BinaryTorsion_n7` (`Thm 16.3`), and support-reduction upper bound $\tau_1^{\mathbb F_p} \le \lfloor n/2 \rfloor \tau_1^{\mathbb Q}$ (`Thm 16.4`).
- **Complete Resolution of Open Problems 6(1) & 8 (`Note 17`)**: Exact sphere-wedge homotopy classification of $C(n, k)$ (`Lem 17.1`, `Thm 17.1`), two-term asymptotics of $\rho_{\text{mix}}(\mathcal C_n)$ and $4n$ gap ratio (`Thm 17.2`), nilpotent mixing characterization & exact $\gamma_2(\mathcal C_n) \sim \frac{\pi^2}{8n^3}$ (`Thm 17.3`).

### 3. Bidirectional Černý Fusion, Infrastructure & Verification (`notes/18`, `src/`, `experiments/`)
- Extended `src/` with `unified_incidence.py`, `automaton_atg.py`, and new constructors in `extremal_database.py` (31-automaton atlas); expanded `src/verify_theorems.py` to **24 exact verification suites**; added `experiments/run_round3_experiments.py`; audited all Round 1–3 proofs for publication quality; and demonstrated degree-2 safe-set rank separation (`rank_deg1 = 8` vs `rank_deg2 = 19`) on `TwoBlock(4, 2, 1)`.

---

## Round 4 Status & Milestones — **Completed**

### 1. Parallel Step 5 Research Architecture & Tracked Errata Repair
- Built [`tools/step5_orchestrator.py`](tools/step5_orchestrator.py) with adaptive concurrency and effort control; executed `128` parallel Step 5 research/audit workers (`48` Wave 1 + `80` Wave 2, `153.3976 / 1000.00 CNY` quota used), independently verified every output via Python/SymPy scripts (catching and discarding `30` hallucinations before promotion), and applied surgical errata fixes across `notes/02, 03, 06–09, 14–18` and `failure_logs/F08`.

### 2. Unified Theorem-Transfer Architecture & Unconditional Breakthroughs (`notes/19`–`24`)
- **Six Bidirectional Theorem-Transfer Bridges (`Note 19`)**: Augmented rank-drop criterion (`Thm 19.2`), Hochster–Fröberg multigraded Betti transfer (`Thm 19.3`), $t$-adic pair-moment bounds (`Thm 19.4`), and exact pushforward/pullback categorical boundaries (`Thm 19.1`).
- **Exact Reset Dynamics, Spectral Tower & Control (`Note 20`)**: Resolved **Open Problem 9(1)** unconditionally ($\mathbb E[T_{\text{reset}}(\mathcal C_n)] = \frac{2}{3}(n-1)(n+1)(2n-3)$ via cyclic-gap additivity), proved $\mathrm{AGV}\_W_n$–$\mathcal C_n$ reset duality ($\frac{1}{2}\mathbb E[T^{\mathcal C_n}(S)] + 1 \in \mathbb Z$), upgraded `Thm 17.3(2)` ($-\Delta_*|_V \succ 0$ & exact $\gamma_2(\mathcal C_n)$) to all $n \ge 3$ via Schoenberg CND, resolved **Open Problem 9(2)** via binary SC family $\widehat A_m$ (`(1-rho_2)^{-1} >= 2^{floor((n-1)/2)}`), constructed instantaneous-mixing binary SC family $M_n$ ($\rho_{\mathrm{mix}} = \rho_2 = 0$), and derived the anisotropic Dirichlet PDE $L_r \phi = 16 c_r \phi$ for $\rho_r(\mathcal C_n)$.
- **Arithmetic Torsion Theory 2.0 (`Note 21`)**: Built global torsion family $\mathcal G_p$ ($n=p+2$), refuted $n_{\min}(p)=p+2$ via $\mathcal A_7$ ($n=7$), realized the $F_7^- \to F_7$ matroid deletion minor, proved $n=4, r=2$ exhaustive impossibility (`8,192` matrices, `0` hits), constructed minimal $n=5, r=2$ global pure $2$-power DFA `deg2_pure_pp_n5` and first binary pure $2$-power DFAs `binary_pure_pp_n7` & SC `binary_pure_pp_n8`, proved $\tau_1^{\mathbb F}(\mathcal A, q) \le n - 1$, and constructed Artinian $\mathbb Q \times \mathbb F_2$ & forward safe-set torsion (`SNF = [1^6, 2]`) examples.
- **Automaton-Native Multi-Site ATG 2.0 (`Note 22`)**: Proved Frobenius collision monotonicity, three verified linear/difference bypasses of `F08`, first binary SC pure 3-way mod-2 drop `binary_3way_rankdrop_n6`, Rényi-2 Shearer counterexamples, and 4-word Ingleton violation `ingleton_violator_n4`.
- **Deep Černý Fusion, Complexity & Lean 4 Blueprints (`Notes 23–24`)**: Rank-$n$ constant-size reduction in $\operatorname{Ann}_{\le 2}(R_t)$, Lasserre SOS / Lovász $\vartheta$ separation, fixed-$r$ $\mathrm{PTIME}$ classification, Lean 4 blueprints, `src/theorem_transfer.py`, 45-DFA Round 4 atlas, and **36-suite** exact verifier (`src/verify_theorems.py`).

---

## Round 5 / Next Priorities

1. **Wave 3 Adversarial Audit of Notes 19–24**: Dispatch the planned 24-worker adversarial Step 5 audit over `notes/19`–`24` and patched Round 1–3 notes.
2. **Formal Compilation & High-Speed Search**: Compile Lean 4 Blueprints 1–4 against Mathlib; add fast C++/SAT/SMT search engines for `Problem 4` ($m \ge 6$), `Problem 1` / `Conjecture 5.1`, and minimal binary degree-2 pure prime-power DFAs.
3. **Analytic Higher Spectral Tower Law**: Prove $c_r = \binom{r+1}{3}\frac{\pi^2}{8}$ from the Dirichlet operator $L_r$ on $\Delta_{r-1}$ for $r \ge 4$, and close the exact subset variance polynomial $\operatorname{Var}(T_{\text{reset}}(\mathcal C_n))$ for all $n \ge 10$.
