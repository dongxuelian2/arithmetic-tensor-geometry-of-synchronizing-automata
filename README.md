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
| [`failure_logs/`](failure_logs/README.md) | Structured index and 6-part postmortems (`F01`–`F07`) of invalidated routes and structural obstructions. |
| [`src/`](src/) | Reusable Python modules (`automata.py`, `tensor_krylov.py`, `arithmetic_invariants.py`, `extremal_database.py`, `simplicial_topology.py`, `representation_tropical.py`, `conic_and_torsion.py`) and 16-suite verification (`verify_theorems.py`). |
| [`experiments/`](experiments/results/SUMMARY_ROUND2.md) | Reproducible experiment runners (`run_all_experiments.py`, `run_round2_experiments.py`) and JSON/Markdown datasets. |
| [`RESEARCH.md`](RESEARCH.md) | Research programme status across Rounds 1–2 and future priorities. |

---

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
# Run the 16-suite exact theorem & identity verification suite
py src/verify_theorems.py

# Regenerate Round 1 and Round 2 experimental datasets & summaries
py experiments/run_all_experiments.py
py experiments/run_round2_experiments.py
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
