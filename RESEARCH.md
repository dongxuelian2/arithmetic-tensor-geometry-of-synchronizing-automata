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

## Round 3 / Future Priorities

See [`notes/05_conjectures_and_open_problems.md`](notes/05_conjectures_and_open_problems.md) for updated status:
1. **Reverse-engineer a $n \ge 5$ DFA realization of Proposition 11.3's pure prime-power torsion matrix** (or $r = 2, n \ge 4$) to resolve Open Problem 3(2).
2. **Test $\sigma_{\mathbb Q}(\mathcal A)$ on Trahtman and Roman maximal-threshold families** and investigate whether $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ holds universally (Problem 1).
3. **Complement/diagonal-filtered 3-site or $(p+2)$-site ATG tensors** reversing `F05`'s polarity (Problem 4) and degree-4 SOS / Plücker–Grassmannian bounds for $m = 6$ Avoid-or-Compress (Problems 2 & 7).
4. **Full homotopy classification of $\mathcal B_L(\mathcal C_n, 0)$** and relative homology $H_*(\Delta^{n-1}, \mathcal B_{\operatorname{rt}-1})$ for $\operatorname{rt} = (n - 1)^2$ extremals (Problem 6).
