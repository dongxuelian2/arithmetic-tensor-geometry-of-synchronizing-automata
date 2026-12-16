# 05. Conjectures, Open Problems, and Research Roadmap

This note maintains the live ledger of conjectures and open problems across Rounds 1 and 2, recording resolved items, updated computational evidence, and new cross-theory open problems emerging from Notes 06–13.

---

## Problem 1: Classification of Extremal Automata by Tensor-Synchronization Order $\sigma_{\mathbb Q}(\mathcal A)$

In Note 03 (Theorem 3.4) and `experiments/results/extremal_automata.json` + `extremal_cross_theory_atlas.json`:
- $\sigma_{\mathbb Q}(\mathcal C_n) = 3$ for all $n \ge 3$ (**[Proved Unconditionally]**).
- `CPR4` ($n = 4, \operatorname{rt} = 9$) has $\sigma_{\mathbb Q}(\text{CPR4}) = 4 = n$; `Kari6` ($n = 6, \operatorname{rt} = 25$) has $\sigma_{\mathbb Q}(\text{Kari6}) = 6 = n$.
- Exhaustively on $n = 3$ ($51$ classes), `Cerny_3` and `CernyPartner_3` both have $\sigma_{\mathbb Q} = 3$ (showing $n \ge 4$ is required below).
- **Round 2 Update ([Computational Evidence]):** All tested sub-maximal slow families from `cerny-direct-attack` (`AGV_W4..W6`, `RedE2_Ternary5..6`, `RedE2_Binary6`, `Rystsov_h1_6`, `ShortRet_Irred6`, `Doubleton_4..6`) satisfy $\sigma_{\mathbb Q} = 3$ AND $\tau_2^{\mathbb Q} \le \binom{n}{2}$.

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

## Problem 3: Arithmetic Torsion Gaps ($\tau_r^{\mathbb F_p}$ and $\tau_r^{\mathbb Z}$ vs. $\tau_r^{\mathbb Q}$)

- **Part 1 — Degree-1 Prime Torsion: [RESOLVED in Note 11 Theorem 11.2].**
  Our infinite strongly connected family $\mathcal T_p$ (`torsion_deg1_prime(p)`) on $n = p + 2$ states attains $\tau_1^{\mathbb Q}(\mathcal T_p, 0) = 2 < 3 = \tau_1^{\mathbb F_p}(\mathcal T_p, 0) = \tau_1^{\mathbb Z}(\mathcal T_p, 0)$ for every prime $p \ge 2$!
  *Remaining sub-questions:* Can a **binary** synchronizing DFA exhibit $\tau_1^{\mathbb F_p}(\mathcal A, q) > \tau_1^{\mathbb Q}(\mathcal A, q)$, or can a DFA achieve a **global** gap $\tau_1^{\mathbb F_p}(\mathcal A) > \tau_1^{\mathbb Q}(\mathcal A)$ (across *all* $q \in Q$ simultaneously)?

- **Part 2 — Pure Prime-Power ($\mathbb Z_p$ vs. $\mathbb F_p$) Torsion Gaps: [Open for $n \ge 5$; Obstructed at $n \le 4, r = 1$].**
  In Note 11 Proposition 11.3, Hadamard's $\{0, 1\}$-determinant bound proves pure prime-power torsion is **impossible** for $n \le 4$ in degree $r = 1$, while at $n = 5$ an explicit $\{0, 1\}$-matrix realizes $\operatorname{SNF} = \operatorname{diag}(1, 1, 1, 1, 4)$ and $D_{\min} = 2$ ($\mathbf 1 \in \mathbb Q\text{-span} \cap \bigcap_p \mathbb F_p\text{-span} \setminus \mathbb Z_2\text{-span}$). However, $1320+$ random DFA trials yielded $0$ DFA realizations ([Failure Log F07](../failure_logs/F07_small_n_pure_prime_power_torsion.md)).
  *Open Problem:* Does there exist a synchronizing DFA (at $n \ge 5, r = 1$ or $n \ge 4, r \ge 2$) realizing $\tau_r^{\mathbb Z}(\mathcal A, q) > \max\bigl(\tau_r^{\mathbb Q}(\mathcal A, q), \sup_p \tau_r^{\mathbb F_p}(\mathcal A, q)\bigr)$?

- **Part 3 — Maximum Torsion Gap Scaling:**
  How large can $\tau_r^{\mathbb Z}(\mathcal A, q) - \tau_r^{\mathbb Q}(\mathcal A, q)$ grow as a function of $n$ and $r$?

---

## Problem 4: Genuinely Multi-Site ($r \ge 3$) Placed Tensors & Half-Perimeter Excess

Failure Logs `F01`, `F03`, `F04`, and `F05` map out the exact obstacles to 3-site ETG/ATG bounds:
- Word-indexed summation over $\Sigma^L$ hits the $L\log|\Sigma| = \Theta(n^2)$ entropy barrier (`F04`).
- State-compressed independent-triple tensors $T_h^{(3)}$ invert rank polarity because independent $s$-cliques give rank-1 $\mathbf 1_S^{\otimes 3}$ (`F05`).
- Meanwhile, `cerny-direct-attack`'s `ENT1–CP1` achieves a genuine $K_{p, p}$ **Shearer / Loomis–Whitney** entropy contraction over $\mathbb F_p$ (Note 12 §2).

**Open Direction:**
Construct a **complement/diagonal-filtered** 3-site or $(p+2)$-site placed tensor encoding non-synchronizing state tuples (or $\mathbb F_p$-coupled core incidences) in which the target independent obstruction induces a **large shared diagonal** $D_S(s)$ rather than $\mathbf 1_S^{\otimes 3}$, so OpenAI ETG/ATG's half-perimeter excess bounds $\alpha(P_h)$ or $\operatorname{rt}(\mathcal A)$.

---

## Problem 5: Exact Continuum Limit of $n^3(1 - \rho_2(\mathcal C_n))$ — **[RESOLVED in Note 10 Theorem 10.1]**

Resolved unconditionally by deriving the exact Chebyshev/trigonometric secular equation $\tan((n - \frac{1}{2})\theta) = \frac{\sqrt{\alpha}-1}{\sqrt{\alpha}+1}\tan(\frac{\theta}{2})$ and proving:
$$\rho_2(\mathcal C_n) = 1 - \frac{\pi^2}{8(n - 1/2)^3} - \frac{\pi^4}{192(n - 1/2)^5} + O(n^{-6}), \qquad \lim_{n \to \infty} n^3\bigl(1 - \rho_2(\mathcal C_n)\bigr) = \frac{\pi^2}{8}.$$

---

## Problem 6 (New — Round 2): Intermediate Homology of Cyclic-Interval Complexes & Relative $\operatorname{rt}$-Homology

In Note 06 Theorem 6.3 and `cerny_topology_and_secular.json`, $\mathcal B_L(\mathcal C_n, 0)$ exhibits $S^1$ at $L = n$, $S^{n-2}$ at $L = (n - 1)^2 - 1$, and intermediate spheres including $\tilde\beta_2(\mathcal B_{18}(\mathcal C_6, 0)) = 2$ ($S^2 \vee S^2$). Meanwhile `AGV_W4..W6` show $\mathcal B_{\operatorname{rt}-1}$ can be contractible ([Failure Log F06](../failure_logs/F06_preimage_complex_homology_obstruction.md)).

**Open Questions:**
1. Determine the exact homotopy type (wedge of spheres) of the cyclic-interval simplicial complex $\mathcal B_L(\mathcal C_n, 0)$ for all $n$ and $0 \le L \le (n - 1)^2$.
2. Does every binary DFA attaining the Černý maximum $\operatorname{rt}(\mathcal A) = (n - 1)^2$ satisfy $\mathcal B_{\operatorname{rt}-1}(\mathcal A, q_{\min}) = \partial\Delta^{n-1} \simeq S^{n-2}$ (equivalently, every $(n - 1)$-subset appears as a preimage before $\operatorname{rt}$)?

---

## Problem 7 (New — Round 2): Plücker–Grassmannian Formulation of Avoid-or-Compress (`Problem 4`)

Note 07 Theorem 7.2 reinterpreted `JMAP` via projective lines inside $\operatorname{Gr}(s, n) \subset \mathbb P(\bigwedge^s K^n)$. In `cerny-direct-attack`, the Linear Conjecture ($F(n, n - m, r) = \min(q, 3m - 1)$ for $m \ge 4$) reduces at $m = 6$ to $C(21, 6) \le 17$ (or $C^\circ(17, 6) \le 17$).

**Open Direction:**
For an $h$-safe family $\mathcal F \subseteq \operatorname{Gr}(s, n)$ ($\Delta_h$-independent $s$-sets), every $S \in \mathcal F$ corresponds to a coordinate point $[e_S] \in \operatorname{Gr}(s, n)$ annihilating the quadratic Plücker/Stanley–Reisner ideal $I_{\Delta_h}$. Can projective-linear bounds on the dimension of subspaces in $\bigwedge^s \mathbb Q^n$ spanned by actual trajectories $\{R_d\}$ (analogous to `Paid-Flag` in degree $1$, lifted to $\bigwedge^s$ or $\bigwedge^m$ by Hodge duality!) prove sub-quadratic or linear $O(m)$ compression bounds for $m \ge 6$?

---

## Problem 8 (New — Round 2): Coupling Gap $\rho_2(\mathcal A) - \rho_{\text{mix}}(\mathcal A)$ & Adelic Slope Ratio

Theorem 10.2 proves $\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A)$ universally, and Theorem 4.3 proves $\gamma_2(\mathcal A) \ge \frac{n-1}{n}\log(1/\rho_2(\mathcal A))$. Notice on `Cerny_n`, $\rho_{\text{mix}}(\mathcal C_n) \to 1$ at scale $\Theta(n^{-2})$? Wait: for $\mathcal C_n$, `Cerny_6` has $\rho_{\text{mix}} = 0.85517$ vs $\rho_2 = 0.99253$ ($1 - \rho_{\text{mix}} = \Theta(n^{-2})$ while $1 - \rho_2 = \Theta(n^{-3})$!). By contrast, on `AGV_W6`, $\rho_{\text{mix}} = 0.96919$ is already very close to $\rho_2 = 0.98509$, while on `CPR4`, $\rho_{\text{mix}} = 0$.

**Open Questions:**
1. What is the exact asymptotic scaling of $1 - \rho_{\text{mix}}(\mathcal C_n)$ and of the adelic slope gap $\gamma_2(\mathcal C_n)$ as $n \to \infty$ (does $\gamma_2(\mathcal C_n) \sim c \cdot n^{-2}$)?
2. For strongly connected synchronizing DFAs, is there a structural characterization of $\rho_{\text{mix}}(\mathcal A) = 0$ (uniform stationary mixing in 1 step, like `CPR4`) vs slow single-state mixing $\rho_{\text{mix}} \approx \rho_2$ (like `AGV_W_n`)?
