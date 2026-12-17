# Arithmetic Tensor Geometry of Synchronizing Automata

A mathematical research platform investigating **Arithmetic Tensor Geometry (ATG)**, **Euclidean Tensor Geometry (ETG)**, the **Tensor-Krylov Hierarchy**, and their cross-disciplinary connections to algebraic topology, tropical/algebraic geometry, conic optimization, representation theory, spectral Markov dynamics, and the **Černý conjecture**:

> Every synchronizing complete deterministic finite automaton on $n$ states admits a reset word of length at most $(n-1)^2$.

## Epistemic Discipline

Every mathematical claim in this repository is explicitly tagged:
- **[Classical Literature]**: Known theorem or construction in the published literature.
- **[Proved Unconditionally]**: Self-contained proof in standard mathematics, independent of unverified external preprints.
- **[Proved Conditionally on OpenAI ETG/ATG]**: Relies on theorem statements from the OpenAI November–December 2026 ETG/ATG preprints.
- **[Computational Evidence]**: Exact or high-precision numerical output reproducible via `src/` and `experiments/`.
- **[Conjecture / Open Problem]**: Unproved statement or open direction.
- **[Refuted / Failure Log]**: Disproved hypothesis or structurally obstructed route preserved in [`failure_logs/`](failure_logs/README.md).

---

## Repository Map

| Path | Contents |
| --- | --- |
| [`THEORY_INDEX.md`](THEORY_INDEX.md) | Master dependency table, Mermaid theorem DAG, Round 1 errata audit, and literature provenance matrix. |
| [`notes/00_symbols_and_objects.md`](notes/00_symbols_and_objects.md) | Unified master glossary, cross-repo convention reconciliation, and representation conversion table. |
| [`notes/foundations.md`](notes/foundations.md) | Baseline rank, exterior-power, and shared-word transfer identities. |
| [`notes/01_atg_literature_audit.md`](notes/01_atg_literature_audit.md) | Audit of OpenAI ETG/ATG preprints, sharpened matrix adelic inequality, and automaton-tensor dictionary. |
| [`notes/02_obstructions_and_polarity.md`](notes/02_obstructions_and_polarity.md) | Polarity obstruction, Černý lattice saturation $L_{\mathbb Z}(\mathcal C_n)=2n-3$, $2$-adic $\operatorname{SNF}(A_1^L)$, and $R_{r,L}$ border dichotomy. |
| [`notes/03_tensor_krylov_hierarchy.md`](notes/03_tensor_krylov_hierarchy.md) | Subset-incidence descent $\mathcal I_{\le r}(Q)$, Tensor-Krylov hitting times $\tau_r^R$, Graph/Simplicial-Euler obstructions, $\mathcal C_n$ spectrum, torsion gaps, and $\mathbb Z/p^e\mathbb Z$ extension bounds. |
| [`notes/04_exterior_square_and_spectral_geometry.md`](notes/04_exterior_square_and_spectral_geometry.md) | Sign-free exterior-square transfer $B_r$, Elementary Symmetric Fiber Norm Identity, and adelic slope gap $\gamma_2(\mathcal A)$. |
| [`notes/05_conjectures_and_open_problems.md`](notes/05_conjectures_and_open_problems.md) | Live conjecture and open-problem ledger (tracking Round 1 resolutions and Round 2 directions). |
| [`notes/06_algebraic_topology_and_simplicial_complexes.md`](notes/06_algebraic_topology_and_simplicial_complexes.md) | Flag complex $\Delta_h(\mathcal A) = \operatorname{Ind}(P_h)$, Stanley–Reisner & Alexander duality, and $\mathcal B_L(\mathcal C_n, 0)$ sphere transitions. |
| [`notes/07_algebraic_and_tropical_geometry.md`](notes/07_algebraic_and_tropical_geometry.md) | Boolean coordinate ring $\mathbb K[Q]_{\le r}^0$, Plücker Grassmannian proof of `JMAP`, and tropical Bellman vs Perron–Frobenius dichotomy. |
| [`notes/08_convex_conic_and_sos_geometry.md`](notes/08_convex_conic_and_sos_geometry.md) | Conic obstruction $\tau_2^+ = \operatorname{rt}_q$, LP clique duality, Lagrange size-spectrum escape, and exact Černý $\ell_2$-margin $\frac{n-k}{\sqrt{n}}$. |
| [`notes/09_representation_theory_and_semigroups.md`](notes/09_representation_theory_and_semigroups.md) | $\mathfrak S_2$-isotypic factorization $\chi_{A_2} = \chi_{A_1}\chi_{B_2}\chi_{E_2^{\text{signed}}}$, Wielandt gap, augmentation radical $T$, Reynolds anchor realization, and congruence functoriality. |
| [`notes/10_spectral_markov_and_pair_dynamics.md`](notes/10_spectral_markov_and_pair_dynamics.md) | Exact Chebyshev secular equation & two-term asymptotics for $\rho_2(\mathcal C_n)$, Coupling Domination $\rho_{\text{mix}} \le \rho_2$, and $N_2$ merge-time bounds. |
| [`notes/11_arithmetic_lattices_and_padic_torsion.md`](notes/11_arithmetic_lattices_and_padic_torsion.md) | SNF minimal-denominator criterion, infinite degree-1 prime torsion family $\mathcal T_p$, and $n = 5$ Hadamard threshold for pure prime-power torsion. |
| [`notes/12_information_theory_and_placed_tensors.md`](notes/12_information_theory_and_placed_tensors.md) | Rényi-2 fiber-entropy identity, Jensen $B_2^L$ bound, Shearer/`ENT1–CP1` vs ETG/ATG cone-taps, and state-compressed 3-site tensors. |
| [`notes/13_bridge_to_prior_cerny_research.md`](notes/13_bridge_to_prior_cerny_research.md) | Rigorous cross-repository bridge to `cerny-direct-attack` (`Problem 4`, `RV26`, `Multiscale Merge Graphs`, `Anchors`, `Figure 3`). |
| [`notes/14_unified_incidence_tensor_theory.md`](notes/14_unified_incidence_tensor_theory.md) | **Round 3 Unified Theory**: Filtered Incidence-Transfer System $\mathcal V(\mathcal A; R)$, Pontryagin $\mathbb Q/\mathbb Z$ duality, $\mathfrak S_r$-Stirling decomposition, $t$-adic resolvent $\mathcal G_{\mathcal A}^{(r)}(t)$, & Stanley–Reisner safe-set linearity. |
| [`notes/15_automaton_arithmetic_tensor_geometry.md`](notes/15_automaton_arithmetic_tensor_geometry.md) | Automaton-native ATG: multi-word orbit tensors $\Delta_{\mathcal A}^{(r)}$, Diagonal Adelic–Rényi-2 Fiber-Entropy Chain, coupled $M_u M_v^T$ rank drops, & Shearer cone taps. |
| [`notes/16_padic_depth_hierarchy_and_torsion_gaps.md`](notes/16_padic_depth_hierarchy_and_torsion_gaps.md) | **Resolves Open Problem 3**: Exact $n = 6$ pure prime-power threshold (`PurePP_n6`), arbitrary $p$-adic depth $\mathcal P_{p, k}$, $d$-fold phase subdivision $\mathcal T_p^{[d]}$, & support-reduction bound. |
| [`notes/17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md`](notes/17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md) | **Resolves Open Problems 6(1) & 8**: Exact $C(n, k)$ sphere-wedge homotopy classification, $\rho_{\text{mix}}(\mathcal C_n)$ two-term asymptotics ($4n$ ratio), nilpotent mixing, & exact $\gamma_2(\mathcal C_n)$. |
| [`notes/18_extremal_classification_and_cerny_fusion.md`](notes/18_extremal_classification_and_cerny_fusion.md) | Extended Round 3 extremal atlas, cyclic-letter degree-2 Krylov bounds, & `TwoBlock`/`FullCycleSharp` degree-2 safe-set rank separation breaking `Paid-Flag`'s degree-1 barrier. |
| [`notes/19_unified_theorem_transfer_theory.md`](notes/19_unified_theorem_transfer_theory.md) | **Round 4 Theorem-Transfer Architecture**: Categorical naturality boundaries, 6 cross-branch bridges, augmented rank-drop criterion, Hochster–Fröberg Betti transfer, & $t$-adic pair moments. |
| [`notes/20_exact_reset_dynamics_spectral_tower_and_control.md`](notes/20_exact_reset_dynamics_spectral_tower_and_control.md) | **Resolves Problem 9(1)–(2) & `Thm 17.3(2)`**: Universal cyclic-gap $\mathbb E[T_{\text{reset}}(\mathcal C_n)]$, `AGV_W_n` duality, all-$n$ Schoenberg $-\Delta_*\|_V \succ 0$, `W11` binary SC $\Omega(2^{n/2})$ gap, $M_n$ instantaneous mixing, & Dirichlet spectral tower $L_r$. |
| [`notes/21_arithmetic_torsion_theory_2_0.md`](notes/21_arithmetic_torsion_theory_2_0.md) | **Arithmetic Torsion 2.0**: Global $\mathcal G_p$ & $\mathcal A_7$, $F_7^-\to F_7$ minor, exhaustive $n=4,r=2$ no-go, minimal $n=5,r=2$ & binary `b7`/`b8` pure $2$-power DFAs, $\tau_1^{\mathbb F} \le n-1$, Artinian CE, & Fano forward torsion. |
| [`notes/22_automaton_native_multi_site_atg_2_0.md`](notes/22_automaton_native_multi_site_atg_2_0.md) | **Multi-Site ATG 2.0**: Frobenius monotonicity fix, 3 `F08` linear bypasses, binary SC 3-way mod-2 drop (`V52`), Rényi-2 Shearer CE, & 4-word Ingleton violation (`V56`). |
| [`notes/23_cerny_fusion_extremal_and_complexity.md`](notes/23_cerny_fusion_extremal_and_complexity.md) | **Deep Černý Fusion & Complexity**: Rank-$n$ constant-size reduction in $\operatorname{Ann}_{\le 2}(R_t)$, Lasserre SOS / Lovász $\vartheta$, repaired `Prop 18.1`, & fixed-$r$ $\mathrm{PTIME}$ classification. |
| [`notes/24_lean4_formalization_blueprints_and_round4_audit.md`](notes/24_lean4_formalization_blueprints_and_round4_audit.md) | Lean 4 / Mathlib formalization blueprints & master Round 4 errata / 128-worker catch-and-refute registry. |
| [`failure_logs/`](failure_logs/README.md) | Structured index and 6-part postmortems (`F01`–`F08`) of invalidated routes and structural obstructions. |
| [`src/`](src/) | Reusable Python modules (incl. `theorem_transfer.py` & 45-DFA `extremal_database.py`) and **36-suite** exact verifier (`verify_theorems.py`). |
| [`tools/step5_orchestrator.py`](tools/step5_orchestrator.py) | Asynchronous adaptive-concurrency multi-agent Step 5 research & audit orchestrator (supporting quota guard & truncation fallback). |
| [`experiments/`](experiments/results/SUMMARY_ROUND4.md) | Reproducible experiment runners (`run_all_experiments.py` through `run_round4_experiments.py`) and JSON/Markdown datasets. |
| [`RESEARCH.md`](RESEARCH.md) | Research programme status across Rounds 1–4 and Round 5 priorities. |

---

## Round 4 Highlights (Theorem Transfer & Verified Multi-Agent Synthesis)

- **Resolved Problem 9 & Upgraded `Thm 17.3(2)` Unconditionally** ([Note 20](notes/20_exact_reset_dynamics_spectral_tower_and_control.md)): Proved $\mathbb E[T_{\text{reset}}(\mathcal C_n)] = \frac{2}{3}(n-1)(n+1)(2n-3)$ via cyclic-gap additivity, $\mathbb E[T_{\text{reset}}^{\mathrm{AGV}\_W_n}(S)] = \frac{1}{2}\mathbb E[T_{\text{reset}}^{\mathcal C_n}(S)] + 1 \in \mathbb Z$, Schoenberg positive-definiteness $-\Delta_*|_V \succ 0$ on $\mathcal C_n$ for **all** $n \ge 3$, binary SC exponential gap $(1-\rho_2)^{-1} \ge 2^{\lfloor(n-1)/2\rfloor}$ (`ExpGapBin`), and instantaneous mixing $M_n$ ($\rho_{\mathrm{mix}} = \rho_2 = 0$).
- **Arithmetic Torsion 2.0 & Multi-Site Breakthroughs** ([Notes 21–22](notes/21_arithmetic_torsion_theory_2_0.md)): Constructed global $\mathcal G_p$ & $7$-state $\mathcal A_7$, sharp $n=5,r=2$ global pure $2$-power DFA (`Deg2PurePP_n5`) and first binary pure $2$-power DFAs (`BinaryPurePP_n7`/`n8`), proved $\tau_1^{\mathbb F} \le n-1$, discovered binary SC pure 3-way mod-2 drop (`Binary3WayDrop_n6`) and 4-word Ingleton violation (`IngletonViolator_n4`), and bypassed `F08` cleanly.
- **Scale & Quality Discipline**: `128` parallel Step 5 research/audit workers independently verified in Python/SymPy (`30` hallucinations rejected, `12` tracked notes audited & repaired), backed by **36 passing verification suites** and a **45-automaton** atlas.

---

## Round 3 Highlights (Unified Theory & Resolved Problems)

### Key Round 3 Proved Results
- **Unified Filtered Incidence-Transfer System & $t$-Adic Resolvent** ([Note 14 Thms 14.1–14.5](notes/14_unified_incidence_tensor_theory.md)): Unifies forward/backward Tensor-Krylov via $\mathcal F_{a,\le r}^T = \mathcal M_{a,\le r}^*$ and Pontryagin $\mathbb Q/\mathbb Z$ duality, generalizes $\mathfrak S_2$ factorization to the full $\mathfrak S_r$-Stirling-Wedderburn decomposition of $\chi_{A_r}(\lambda)$ and monotone spectral tower $\rho_2 \ge \rho_3 \ge \cdots \ge \rho_n$, embeds tropical distances (`ord_t`) and Markov reset times ($\operatorname{rt} \le \mathbb E[T_{\text{reset}}] \le \mathbf 1^T N_2 \mathbf 1$) inside $\mathcal G_{\mathcal A}^{(r)}(t) = (I - t\mathcal F_{\Sigma, \le r})^{-1}$, embeds safe-set trajectories inside the Stanley–Reisner subspace $\mathcal L_{h-t}(\mathcal A)$, and proves spectral congruence domination $\rho_r(\mathcal A/\sigma) \le \rho_r(\mathcal A)$.
- **Automaton-Native ATG & Diagonal Adelic–Rényi-2 Chain** ([Note 15 Thms 15.1–15.4](notes/15_automaton_arithmetic_tensor_geometry.md)): Reverses `F05`'s polarity on $h$-safe sets via $\Delta_S^{(3)}(w_1,w_2,w_3) \cong D_3(s)$ (with fiber-alignment boundary logged in `F08`), establishes the unconditional chain $\mathcal D_{\text{arith}}^{(\alpha)}(w) \le \alpha\log(n/|Qw|) \le \alpha(\log n - \frac{1}{2}H_2(w) - \frac{1}{2}\log|Qw|)$, and constructs genuine coupled rank drops $\operatorname{rank}_{\mathbb F_2}(M_0 M_1^T) = 2 < 3 = \operatorname{rank}_{\mathbb Q}$ (`CoupledRankDrop_n6`).
- **Complete Resolution of Open Problem 3 (All 3 Parts)** ([Note 16 Thms 16.1–16.4](notes/16_padic_depth_hierarchy_and_torsion_gaps.md)): Proves $n = 6$ is the exact sharp threshold for degree-1 pure prime-power torsion (`PurePP_n6`), builds $\mathcal P_{p,k}$ separating $\mathbb Z/p^k\mathbb Z$ from $\mathbb Z/p^{k+1}\mathbb Z$ globally, constructs unbounded linear prime torsion gaps $\tau_1^{\mathbb F_p} - \tau_1^{\mathbb Q} = d \to \infty$ via $d$-fold phase subdivision $\mathcal T_p^{[d]}$ (plus binary witness `BinaryTorsion_n7`), and proves the support-reduction upper bound $\tau_1^{\mathbb F_p} \le \lfloor n/2 \rfloor \tau_1^{\mathbb Q}$.
- **Complete Resolution of Open Problems 6(1) & 8** ([Note 17 Thms 17.1–17.3](notes/17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md)): Classifies all milestone Černý complexes $C(n,k) \simeq \bigvee^m S^{2q-2}$ ($r=0$) or $S^{2q-1}$ ($r \ge 1$), proves $1 - \rho_{\text{mix}}(\mathcal C_n) = \frac{\pi^2}{2(n-1/2)^2} - \frac{\pi^2}{4(n-1/2)^3} + O(n^{-4})$ (ratio $4n$ to $1-\rho_2(\mathcal C_n)$), characterizes $\rho_{\text{mix}} = 0 \iff P_1|_V$ nilpotent, and proves $\gamma_2(\mathcal C_n) = \frac{n-1}{n}\log(1/\rho_2(\mathcal C_n)) \sim \frac{\pi^2}{8n^3}$.
- **Bidirectional `TwoBlock` Degree-2 Fusion** ([Note 18 §3](notes/18_extremal_classification_and_cerny_fusion.md)): Lifting `Paid-Flag` to degree $2$ inside $\mathcal L_{h-t}(\mathcal A)$ breaks degree-$1$ rank saturation on `TwoBlock(4, 2, 1)` (`rank_deg1 = 8` vs `rank_deg2 = 19`) and `FullCycleSharp(9, 2, 1)` (`5` vs `6`).

## Round 1 & Round 2 Highlights

### Key Proved Results
- **Exact Secular Asymptotics of $\rho_2(\mathcal C_n)$ — Resolves Round 1 Conjecture 5.2** ([Note 10 Thm 10.1](notes/10_spectral_markov_and_pair_dynamics.md)):
  $$\rho_2(\mathcal C_n) = 1 - \frac{\pi^2}{8(n - 1/2)^3} - \frac{\pi^4}{192(n - 1/2)^5} + O(n^{-6}), \qquad \lim_{n \to \infty} n^3\bigl(1 - \rho_2(\mathcal C_n)\bigr) = \frac{\pi^2}{8}.$$
- **Coupling Spectral-Gap Domination** ([Note 10 Thm 10.2](notes/10_spectral_markov_and_pair_dynamics.md)): $\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A)$ unconditionally for every synchronizing DFA on $n \ge 2$ states.
- **Infinite Degree-1 Prime Torsion Family — Resolves Round 1 Open Problem 3(1)** ([Note 11 Thm 11.2](notes/11_arithmetic_lattices_and_padic_torsion.md)): Strongly connected $(p+2)$-state family $\mathcal T_p$ with $\tau_1^{\mathbb Q}(\mathcal T_p, 0) = 2 < 3 = \tau_1^{\mathbb F_p}(\mathcal T_p, 0) = \tau_1^{\mathbb Z}(\mathcal T_p, 0)$ for every prime $p$.
- **$\mathfrak S_2$-Isotypic Factorization & Congruence Functoriality** ([Note 09 Thms 9.1, 9.4](notes/09_representation_theory_and_semigroups.md)): $\chi_{A_2}(\lambda) = \chi_{A_1}(\lambda)\chi_{B_2}(\lambda)\chi_{E_2^{\text{signed}}}(\lambda)$ and $\tau_r^R(\mathcal A/\sigma, C) = \tau_r^R(\mathcal A, C)$ over every commutative ring $R$.
- **Simplicial Homology & Alexander Duality** ([Note 06 Thms 6.1–6.3](notes/06_algebraic_topology_and_simplicial_complexes.md)): $\Delta_h(\mathcal A)^\vee$ dualizes Problem 4 vertex covers, while $\mathcal B_L(\mathcal C_n, 0)$ transitions through $S^1$ ($L = n$) and $\partial\Delta^{n-1} \simeq S^{n-2}$ ($L = (n - 1)^2 - 1$), yet `AGV_W4..W6` show $\mathcal B_{\operatorname{rt}-1}$ can be contractible (`F06`).
- **Plücker `JMAP`, Lagrange Escape, and Rényi-2 Entropy** ([Notes 07, 08, 12](THEORY_INDEX.md)): Unifies `cerny-direct-attack`'s `JMAP`, clique polytopes $\mathcal P_h$, and `ENT1–CP1` entropy contractions with Grassmannians, convex $\ell_2$-margins ($\frac{n - k}{\sqrt{n}}$), and $H_2(w) = -\log(1 - \frac{2}{n^2}\|\bigwedge^2 M_w\|_F^2)$.
- **Round 1 Core Theorems (Audited & Corrected)**: Sharpened matrix adelic inequality, Černý lattice saturation $L_{\mathbb Z} = 2n - 3$, $2$-adic $\operatorname{SNF}(A_1^L)$, Tensor-Krylov hierarchy ($\sigma(\mathcal C_n) = 3$), Graph/Simplicial-Euler obstructions, and sink-SCC-guarded $\mathbb Z/p^e\mathbb Z$ extension bounds $e(D_r(n)-2)+1$.

---

## Quick Start (Verification & Reproduction)

Requires Python 3.10+ with `numpy`, `scipy`, `sympy`, and `z3-solver` (`z3`).

```bash
# Run the 36-suite exact theorem & identity verification suite
py src/verify_theorems.py

# Regenerate Round 1 through Round 4 experimental datasets & summaries
py experiments/run_all_experiments.py
py experiments/run_round2_experiments.py
py experiments/run_round3_experiments.py
py experiments/run_round4_experiments.py
```

---

## References

- OpenAI, [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), November 24, 2026.
- OpenAI, [An exponential bound for sunflowers](https://github.com/openai/math/tree/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026), November 24, 2026.
- OpenAI, [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), December 11, 2026.
- OpenAI, [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026), December 11, 2026.
- OpenAI, [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026), December 14, 2026.
- M. V. Volkov, [Synchronization of finite automata](https://www.mathnet.ru/php/archive.phtml?jrnid=rm&option_lang=eng&paperid=10005&wshow=paper), Russian Mathematical Surveys **77** (2022), 819–891.
- B. Steinberg, *The averaging trick and the Černý conjecture*, Int. J. Found. Comput. Sci. **22** (2011), 1697–1706.
- D. S. Ananichev, V. V. Gusev, M. V. Volkov, *Primitive digraphs with large exponents and slowly synchronizing automata*, J. Math. Sci. **192** (2013), 263–278.
- Q. Wang, D. Dong, [`cerny-direct-attack`](https://github.com/dongxuelian2/cerny-direct-attack) (Avoid-or-Compress, RV26 / Open Problem 8.1, Multiscale Merge Graphs, Anchor Quotients, Figure 3).

## License

See [LICENSE](LICENSE).
