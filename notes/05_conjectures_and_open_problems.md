# 05. Conjectures, Open Problems, and Research Roadmap

This note maintains the live ledger of conjectures and open problems across Rounds 1–4, recording resolved items, updated computational evidence, and new unified open problems emerging from Notes 14–24.

---

## Problem 1: Classification of Extremal Automata by Tensor-Synchronization Order $\sigma_{\mathbb Q}(\mathcal A)$

In Note 03 (Theorem 3.4) and `experiments/results/extremal_automata.json` + `extremal_cross_theory_atlas.json`:
- $\sigma_{\mathbb Q}(\mathcal C_n) = 3$ for all $n \ge 3$ (**[Proved Unconditionally]**).
- `CPR4` ($n = 4, \operatorname{rt} = 9$) has $\sigma_{\mathbb Q}(\text{CPR4}) = 4 = n$; `Roman5` ($n = 5, k = 3, \operatorname{rt} = 16$) has $\sigma_{\mathbb Q} = 5$; `Kari6` ($n = 6, \operatorname{rt} = 25$) has $\sigma_{\mathbb Q}(\text{Kari6}) = 6 = n$.
- Exhaustively on $n = 3$ ($51$ classes), `Cerny_3` and `CernyPartner_3` both have $\sigma_{\mathbb Q} = 3$ (showing $n \ge 4$ is required below).
- **Round 4 Update ([Computational Evidence] + Note 23 Theorem 23.2):** Exhaustive slow-DFA checks (`n=4` `rt >= 7`; `n=5` `rt >= 11`; `n=6` `6-cycle, rank-5, rt >= 20`) plus `~10,700` random/hill-climbing DFAs (`n = 4, 5, 6`) find **$0$ counterexamples** to $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ throughout, and verify `Prop 18.1` Hypothesis `(H)` (`V23`) and `FullCycleSharp(7,2,1)` ($\tau_2^{\mathbb Q}(2) = 19 \le 21$). `Problem 1` (`Conjecture 5.1`) remains **Open** in general.

**Conjecture 5.1 [Conjecture / Open Problem].**
For every $n \ge 4$ and every synchronizing binary DFA $\mathcal A$ on $n$ states:
1. Does $\sigma_{\mathbb Q}(\mathcal A) = 3$ together with $\operatorname{rt}(\mathcal A) = (n - 1)^2$ force $\mathcal A$ to be isomorphic to $\mathcal C_n$ (or to have a cyclic-interval backward preimage lattice)?
2. Conversely, do all non-Černý maximal-threshold automata ($\operatorname{rt}(\mathcal A) = (n - 1)^2$, e.g. Trahtman's $3$-, $4$-, $5$-, $6$-state slow families and Roman's families) satisfy $\sigma_{\mathbb Q}(\mathcal A) > 3$ (or even $\sigma_{\mathbb Q}(\mathcal A) = n$)?
3. Is $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ (or $O(n^2)$ with constant $\le 1/2$) true for ALL synchronizing automata, or can $\tau_2^{\mathbb Q}(\mathcal A)$ approach the full Krylov bound $\binom{n+1}{2} - 1$?

---

## Problem 2: Conic / SOS Tensor-Krylov Relaxations and Dual Clique Polytopes

In Note 08 (Theorem 8.1), we proved $\tau_2^+(\mathcal A, q) = \operatorname{rt}_q(\mathcal A)$ universally and linked the dual cone to the two-sided clique polytopes $\mathcal K_t \subseteq \mathcal P_h$ of `cerny-direct-attack`. Moreover, Theorem 8.2–8.3 gave a universal Lagrange size-spectrum escape bound $D_r(n) - 1$ over $\mathbb Q$.

**Open Questions:**
1. Can degree-$4$ Sum-of-Squares (SOS / Lasserre) certificates over the Boolean coordinate ring $\mathbb R[Q]$ (Note 07 §1, Note 08 §3) yield subcubic or $O(m^2)$ subset-compression bounds without hitting the scalar/clique-cover obstruction of `cerny-direct-attack` (`#problem4-scalar-obstruction`)?
2. On $\mathcal C_n$, Theorem 8.4 proves $\operatorname{dist}_2(\mathbf 1, \Pi_{(k-1)n}(\mathcal C_n, 0)) = \frac{n - k}{\sqrt{n}}$ ($2 \le k \le n - 1$). Does a universal lower bound on the $\ell_2$-margin decrement per step hold across broader synchronizing classes (e.g. one-cluster or $\mathcal E_2$)?

---

## Problem 3: Arithmetic Torsion Gaps ($\tau_r^{\mathbb F_p}$ and $\tau_r^{\mathbb Z}$ vs. $\tau_r^{\mathbb Q}$) — **[RESOLVED in Degrees $r = 1, 2$]**

- **Part 1 — Degree-1 Prime Torsion & Global $\mathbb F_p$-vs-$\mathbb Q$: [RESOLVED in Note 11 Thm 11.2, Note 16 Thm 16.3(2), & Note 21 Thm 21.1].**
  - $\mathcal T_p$ (`torsion_deg1_prime(p)`) gives $\tau_1^{\mathbb Q}(\mathcal T_p, 0) = 2 < 3 = \tau_1^{\mathbb F_p}(\mathcal T_p, 0) = \tau_1^{\mathbb Z}(\mathcal T_p, 0)$ for every prime $p \ge 2$; binary `BinaryTorsion_n7` gives $\tau_1^{\mathbb Q}(0) = 4 < 6 = \tau_1^{\mathbb F_2}(0) = \tau_1^{\mathbb Z}(0)$.
  - **Global sub-question RESOLVED (`Note 21 Thm 21.1`):** $\mathcal G_p$ ($n = p + 2$, all primes $p \ge 2$) achieves global $\tau_1^{\mathbb Q} = \sup_{\ell \ne p} \tau_1^{\mathbb F_\ell} = 1 < 2 = \tau_1^{\mathbb F_p} = \tau_1^{\mathbb Z}$ across all $q \in Q$, and $\mathcal A_7$ ($n = 7 < 9 = |\mathcal G_7|$) attains global $\tau_1^{\mathbb Q} = 1 < 2 = \tau_1^{\mathbb F_7}$, refuting $n_{\min}(p) = p + 2$ (`V49`).

- **Part 2 — Pure Prime-Power ($\mathbb Z_p$ vs. $\mathbb F_p$) Torsion Gaps & Binary Thresholds: [RESOLVED in Note 16 & Note 21 Thm 21.2].**
  - **Exact sharp threshold $n = 6$ at $r = 1$ (`PurePP_n6`), arbitrary $p$-adic depth ($\mathcal P_{p, k}$), and sharp $n = 5$ at $r = 2$ (`deg2_pure_pp_n5`):** Phase 3 exhaustively proved $n = 4, r = 2$ is impossible (`8,192` matrices, `0` hits), while `deg2_pure_pp_n5` ($n=5, k=13$, SC) attains global $\tau_2^{\mathbb Q} = \sup_p \tau_2^{\mathbb F_p} = 1 < 2 = \tau_2^{\mathbb Z_2} = \tau_2^{\mathbb Z}$.
  - **Binary $r = 1$ sub-question RESOLVED (`Note 21 Thm 21.2(6)`):** `binary_pure_pp_n7` ($n = 7, \operatorname{rt} = 5$) and SC `binary_pure_pp_n8` ($n = 8, \operatorname{rt} = 4$) realize pure $2$-power torsion ($\tau_1^{\mathbb Q} = \sup_p \tau_1^{\mathbb F_p} = 3 < 4 = \tau_1^{\mathbb Z_2} = \tau_1^{\mathbb Z}$) over a binary alphabet.
  - *Remaining open sub-question:* Minimal binary $n$ for $r = 1$ ($\le 7$, $\le 8$ if SC), and existence of a **binary** DFA with pure prime-power torsion in degree $r = 2$ ($n \ge 5$).

- **Part 3 — Maximum Torsion Gap Scaling: [RESOLVED in Note 16 Thms 16.3–16.4 & Note 21 Thm 21.3].**
  - **Exact scaling $\Delta_1(n) = \Theta(n)$:** $\mathcal T_p^{[d]}$ attains gap $d = N/(p + 2) = \Omega(N)$, while Theorem 21.3 (`W27`) proves unconditionally $\tau_1^{\mathbb F}(\mathcal A, q) \le n - 1$ for **every** field $\mathbb F$ whenever $\tau_1^{\mathbb F}(\mathcal A, q) < \infty$.

---

## Problem 4: Genuinely Multi-Site ($r \ge 3$) Placed Tensors & Half-Perimeter Excess

Failure Logs `F01`, `F03`, `F04`, and `F05` map out the exact obstacles to 3-site ETG/ATG bounds:
- Word-indexed summation over $\Sigma^L$ hits the $L\log|\Sigma| = \Theta(n^2)$ entropy barrier (`F04`).
- State-compressed independent-triple tensors $T_h^{(3)}$ invert rank polarity because independent $s$-cliques give rank-1 $\mathbf 1_S^{\otimes 3}$ (`F05`).
- Meanwhile, `cerny-direct-attack`'s `ENT1–CP1` achieves a genuine $K_{p, p}$ **Shearer / Loomis–Whitney** entropy contraction over $\mathbb F_p$ (Note 12 §2).

**Round 3–4 Update ([Note 15](15_automaton_arithmetic_tensor_geometry.md), [Note 22](22_automaton_native_multi_site_atg_2_0.md), & [Failure Log F08](../failure_logs/F08_non_fiber_aligned_orbit_subrank.md)):**
The multi-word orbit tensor $\Delta_{\mathcal A}^{(r)}(w_1, \dots, w_r)$ reverses `F05`'s polarity intrinsically on $h$-safe sets ($\Delta_S^{(3)} \cong D_3(s)$ of price $\frac{3}{2}\log s$, `Thm 15.1`), yields the unconditional Diagonal Adelic–Rényi-2 Fiber-Entropy Chain (`Thm 15.2`), and exhibits genuine binary pure $3$-way mod-$2$ rank drops without pairwise drops (`binary_3way_rankdrop_n6`, `Note 22 Thm 22.3`). Three verified linear/contrasting bypasses (`Note 22 Thm 22.2`) overcome `F08`'s non-fiber-alignment constraint, while `Note 22 Thm 22.4` proves $4$-word orbit distributions violate the Ingleton inequality and Rényi-$2$ breaks Shearer submodularity.

---

## Problem 5: Exact Continuum Limit of $n^3(1 - \rho_2(\mathcal C_n))$ — **[RESOLVED in Note 10 Theorem 10.1]**

Resolved unconditionally by deriving the exact Chebyshev/trigonometric secular equation $\tan((n - \frac{1}{2})\theta) = \frac{\sqrt{\alpha}-1}{\sqrt{\alpha}+1}\tan(\frac{\theta}{2})$ and proving:
$$\rho_2(\mathcal C_n) = 1 - \frac{\pi^2}{8(n - 1/2)^3} - \frac{\pi^4}{192(n - 1/2)^5} + O(n^{-6}), \qquad \lim_{n \to \infty} n^3\bigl(1 - \rho_2(\mathcal C_n)\bigr) = \frac{\pi^2}{8}.$$

---

## Problem 6: Intermediate Homology of Cyclic-Interval Complexes & Relative $\operatorname{rt}$-Homology

- **Part 1 — Exact Homotopy Classification of $\mathcal B_{(k-1)n}(\mathcal C_n, 0) = C(n, k)$: [RESOLVED in Note 17 Lemma 17.1 & Theorem 17.1].**
  For all $n \ge 3$ and $2 \le k \le n - 1$, writing $m = n - k$ and $n = q(m + 1) + r$ ($0 \le r \le m$), $C(n, k) \simeq \bigvee_{j=1}^m S^{2q - 2}$ if $r = 0$ and $S^{2q - 1}$ if $r \ge 1$.
- **Part 2 (Still Open):** Does every binary DFA attaining the Černý maximum $\operatorname{rt}(\mathcal A) = (n - 1)^2$ satisfy $\mathcal B_{\operatorname{rt}-1}(\mathcal A, q_{\min}) = \partial\Delta^{n-1} \simeq S^{n-2}$ (equivalently, every $(n - 1)$-subset appears as a preimage before $\operatorname{rt}$)?

---

## Problem 7 (Round 2–3): Plücker–Grassmannian & Stanley–Reisner Degree-2 Formulation of Avoid-or-Compress

Note 07 Theorem 7.2 reinterpreted `JMAP` via projective lines inside $\operatorname{Gr}(s, n) \subset \mathbb P(\bigwedge^s K^n)$. In Round 3, Note 14 Theorem 14.4 and Note 18 §3 proved that forward images $R_t = \{Sw : |w| \le t\}$ of any $h$-safe $s$-set embed linearly into the **degree-2 Stanley–Reisner annihilator subspace** $\mathcal L_{h - t}(\mathcal A) \subset \mathcal I_{\le 2}(Q; \mathbb Q)$, breaking the degree-$1$ rank saturation barrier on `TwoBlock(4, 2, 1)` (`rank_deg1 = 8` vs `rank_deg2 = 19` at $t = 7$).

**Open Direction:**
Can tracking $\dim \mathcal L_{h - t}(\mathcal A) - \operatorname{rank}_{\mathbb Q}\phi_{\le 2}(R_t)$ (together with Plücker lines in $\operatorname{Gr}(s, n)$) prove sub-quadratic or linear $O(m)$ compression bounds for $m \ge 6$ (`C(21, 6) <= 17`)?

---

## Problem 8: Coupling Gap $\rho_2(\mathcal A) - \rho_{\text{mix}}(\mathcal A)$ & Adelic Slope Ratio — **[RESOLVED in Note 17]**

- **Part 1 — Exact $\rho_{\text{mix}}(\mathcal C_n)$ & $\gamma_2(\mathcal C_n)$ Asymptotics: [RESOLVED in Note 17 Theorems 17.2 & 17.3(2)].**
  $$1 - \rho_{\text{mix}}(\mathcal C_n) = \frac{\pi^2}{2(n - 1/2)^2} - \frac{\pi^2}{4(n - 1/2)^3} + O(n^{-4}), \qquad \lim_{n \to \infty}\frac{1 - \rho_{\text{mix}}(\mathcal C_n)}{n(1 - \rho_2(\mathcal C_n))} = 4.$$
  Moreover, because $-\Delta_*|_V$ is nonsingular, $\gamma_2(\mathcal C_n) = \frac{n - 1}{n}\log(1/\rho_2(\mathcal C_n)) = \frac{\pi^2}{8 n^3} + O(n^{-4})$ (refuting the earlier $O(n^{-2})$ heuristic).
- **Part 2 — Instantaneous Mixing ($\rho_{\text{mix}} = 0$): [RESOLVED in Note 17 Theorem 17.3(1)].**
  $\rho_{\text{mix}}(\mathcal A) = 0 \iff P_1|_V$ is nilpotent $\iff P_1^{n-1} = \pi \mathbf 1^T$.

---

## Problem 9 (Round 3–4): Spectral Tower Tightness & Expected Reset Sandwich — **[RESOLVED in Note 20]**

Theorem 14.3(3) proves $\operatorname{rt}(\mathcal A) \le \mathbb E[T_{\text{reset}}(\mathcal A)] \le \mathbf 1^T N_2 \mathbf 1$ and $(1 - \rho_2(\mathcal A))^{-1} \le \mathbb E[T_{\text{reset}}(\mathcal A)]$, while `Cerny_n` ($n = 3..6$) has exact integer expected reset times $16, 50, 112, 210$.
1. **Part 1 — Exact $\mathbb E[T_{\text{reset}}(\mathcal C_n)]$: [RESOLVED UNCONDITIONALLY in Note 20 Theorem 20.1].**
   Proved via Universal Cyclic-Gap Additivity $F(S) = E(n) - \sum_{B \in \operatorname{gaps}(S)} D(B) \in 2\mathbb Z$: $\mathbb E[T_{\text{reset}}(\mathcal C_n)] = \frac{2}{3}(n - 1)(n + 1)(2n - 3)$ ($\forall n \ge 2$), with exact $\mathrm{AGV}\_W_n$ duality $\mathbb E[T_{\text{reset}}^{\mathrm{AGV}\_W_n}(S)] = \frac{1}{2}\mathbb E[T_{\text{reset}}^{\mathcal C_n}(S)] + 1 \in \mathbb Z$ (`Theorem 20.2`), exact variance polynomial verified for $n = 2..9$, and instantaneous mixing $\rho_{\mathrm{mix}} = \rho_2 = 0$ binary SC family $M_n$ (`Theorem 20.4(3)`).
2. **Part 2 — Exponential Contraction Gap Upper/Lower Bounds: [RESOLVED UNCONDITIONALLY in Note 20 Theorem 20.4(1)–(2)].**
   Even for **binary strongly connected** synchronizing DFAs with linear reset threshold $\operatorname{rt} \le \lfloor (n - 1)/2 \rfloor + 1$, $(1 - \rho_2(\mathcal A))^{-1} \ge 2^{\lfloor (n - 1)/2 \rfloor}$ (`W11` family $\widehat{A}_m$), while `Doubleton(m)` ($n = 2m$) attains $(1 - \rho_2)^{-1} \ge 2^{n/2}$. Thus $(1 - \rho_2)^{-1}$ can grow exponentially ($\Omega(2^{n/2})$) rather than being bounded by $O(n^3)$.
3. **Open Spectral Direction:** Prove the observed Higher Spectral Tower amplitude law $1 - \rho_r(\mathcal C_n) \sim \binom{r + 1}{3}\frac{\pi^2}{8 n^3}$ for $r \ge 4$ from the anisotropic Dirichlet operator $L_r = -\sum_{k=1}^r (\partial_{k-1} - \partial_k)^2$ on $\Delta_{r-1}$ (`Note 20 §4`).
