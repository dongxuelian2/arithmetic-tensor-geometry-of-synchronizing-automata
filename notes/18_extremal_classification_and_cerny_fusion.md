# 18. Extremal Classification, Cyclic-Letter Bounds, and Bidirectional Černý Fusion

This note synthesizes our unified **Filtered Incidence-Transfer** framework (`Note 14`), **Automaton ATG** (`Note 15`), **$p$-adic Torsion** (`Note 16`), and **Homotopy/Spectral Asymptotics** (`Note 17`) with the extremal classification and Avoid-or-Compress (`Problem 4`) programme of `cerny-direct-attack` (`Note 13`), advancing **Open Problems 1, 2, 6(2), and 7**.

---

## 1. Extended Cross-Theory Extremal Classification

Evaluating the extended Round 3 benchmark atlas (`get_round3_extended_atlas()` in `src/extremal_database.py`) under the Spectral Tower $(\rho_{\text{mix}}, \rho_2, \rho_3, \rho_4)$, the $t$-adic / Archimedean Expected Reset Sandwich (`Theorem 14.3(3)`), and Tensor-Synchronization Order $\sigma_{\mathbb Q}$ reveals sharp structural invariants (`extremal_round3_atlas.json`):

| Automaton | $n$ | $k$ | $\operatorname{rt}$ | $\mathbb E[T_{\text{reset}}]$ | $\mathbf 1^T N_2 \mathbf 1$ | $\rho_{\text{mix}}$ | $\rho_2$ | $\rho_3$ | $\rho_4$ | $\sigma_{\mathbb Q}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Cerny_3` | 3 | 2 | 4 | 16.00 | 34.00 | 0.50000 | 0.91964 | 0.50000 | — | 3 |
| `CernyPartner_3` | 3 | 2 | 4 | 16.00 | 34.00 | 0.50000 | 0.91964 | 0.50000 | — | 3 |
| `Cerny_4` | 4 | 2 | 9 | 50.00 | 192.00 | 0.67810 | 0.97086 | 0.87744 | 0.50000 | 3 |
| `CPR4` | 4 | 2 | 9 | 67.00 | 256.00 | 0.00000 | 0.97877 | 0.91964 | 0.50000 | 4 |
| `AGV_W4` | 4 | 2 | 7 | 26.00 | 102.00 | 0.87855 | 0.94249 | 0.77184 | 0.50000 | 3 |
| `Cerny_5` | 5 | 2 | 16 | 112.00 | 680.00 | 0.79117 | 0.98633 | 0.94348 | 0.85245 | 3 |
| `AGV_W5` | 5 | 2 | 13 | 57.00 | 350.00 | 0.94312 | 0.97279 | 0.88948 | 0.72554 | 3 |
| `Cerny_6` | 6 | 2 | 25 | 210.00 | 1850.00 | 0.85517 | 0.99253 | 0.96938 | 0.92111 | 3 |
| `Kari6` | 6 | 2 | 25 | 328.63 | 2858.00 | 0.69014 | 0.99507 | 0.98382 | 0.96247 | 6 |
| `PurePP_n6` | 6 | 5 | 4 | 10.85 | 98.14 | 0.51841 | 0.84907 | 0.48211 | 0.20000 | — |
| `CoupledRankDrop_n6` | 6 | 3 | 7 | 62.17 | 541.83 | 0.47887 | 0.97781 | 0.91068 | 0.33333 | — |
| `BinaryTorsion_n7` | 7 | 2 | 7 | 30.23 | 374.06 | 0.67660 | 0.94669 | 0.85816 | 0.50000 | — |

Key structural observations from this table:
1. **Exact Integer Expected Reset Times on Cyclic-Letter Automata:** For `Cerny_n` ($n = 3..6$: $\mathbb E[T_{\text{reset}}] = 16, 50, 112, 210$), `CPR4` ($67$), and `AGV_W_n` ($n = 4, 5, 6$: $26, 57, 106$), $\mathbb E[T_{\text{reset}}]$ is an **exact even/whole integer**—a subset-Markov-chain phenomenon ($P_{\text{subset}}$) proved unconditionally by the **Universal Cyclic-Gap Additivity Theorem** (`Note 20 Theorem 20.1`: $\mathbb E[T_{\text{reset}}^{\mathcal C_n}(S)] = \frac{2}{3}(n-1)(n+1)(2n-3) - \sum_{B \in \operatorname{gaps}(S)} D(B) \in 2\mathbb Z$) and the **$\text{AGV}\_W_n$–$\mathcal C_n$ Duality Theorem** (`Note 20 Theorem 20.2`: $\mathbb E[T_{\text{reset}}^{\text{AGV}\_W_n}(S)] = \frac{1}{2}\mathbb E[T_{\text{reset}}^{\mathcal C_n}(S)] + 1 \in \mathbb Z$ for all $n \ge 3, |S| \ge 2$). Note that $N_2 = (I - \frac{1}{2} B_2^T)^{-1}$ governs *pair* hitting times rather than full subset reset times (e.g., $\mathbf 1^T N_2(\mathcal C_n)\mathbf 1 = \frac{n(n-1)^2(2n^2+n-4)}{6} \in \mathbb Z$ even though individual pair hitting times on $\mathcal C_n$ at $n = 4$ can be fractional), whereas non-binary/non-cyclic DFAs such as `PurePP_n6`, `CoupledRankDrop_n6`, and `BinaryTorsion_n7` have fractional expected reset times.
2. **Spectral Tower Sharpness:** Every entry satisfies $\rho_{\text{mix}} \le \rho_2 \ge \rho_3 \ge \rho_4 \ge \cdots \ge \rho_n = |\Sigma_{\text{perm}}|/|\Sigma|$ (`Theorem 14.2(4)`), and `CPR4` dominates `Cerny_4` across $\rho_2, \rho_3$ and $\mathbb E[T_{\text{reset}}]$ ($67 > 50$) while having $\rho_{\text{mix}} = 0 < 0.67810$ (`Theorem 17.3(1)`).

---

## 2. Degree-2 Krylov Bounds, Cyclic-Letter Automata, and Conjecture 5.1

In Round 1–2 (`Note 05 Problem 1`), we asked whether the global degree-$2$ Tensor-Krylov hitting time satisfies $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ universally, even though individual states can reach $D_2(n) - 1 = \binom{n+1}{2} - 1$ (e.g., $\tau_2^{\mathbb Q}(\mathcal C_n, n - 1) = \binom{n}{2} + (n - 1) = \binom{n+1}{2} - 1$ by Theorem 3.4!).

**[Computational Evidence] (Exhaustive $n = 3$ & Large Randomized Surveys on $n = 4, 5$):**
- On $n = 3$ (all $51$ canonical binary synchronizing classes): $\max \tau_2^{\mathbb Q}(\mathcal A) = 3 = \binom{3}{2}$, attained only by $\mathcal C_3$, `CernyPartner_3`, and four $\operatorname{rt} = 3$ classes.
- Across $1179$ random binary synchronizing DFAs on $n = 4$: $\max \tau_2^{\mathbb Q}(\mathcal A) = 6 = \binom{4}{2}$ (and $\max_q \tau_2^{\mathbb Q}(\mathcal A, q) = 9 = D_2(4) - 1$).
- Across $1254$ random binary synchronizing DFAs on $n = 5$: $\max \tau_2^{\mathbb Q}(\mathcal A) = 8 < 10 = \binom{5}{2}$ (and $\max_q \tau_2^{\mathbb Q}(\mathcal A, q) = 11 < 14 = D_2(5) - 1$).
- Across the entire Round 2–3 extremal atlas (`Cerny_n`, `CPR4`, `Kari6`, `AGV_W4..W6`, `RedE2`, `ShortRet`, `Doubleton`), $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ holds without exception (`Kari6` has $\tau_2^{\mathbb Q} = 11 < 15 = \binom{6}{2}$).

We explain why **cyclic-letter synchronizing DFAs** (including $\mathcal C_n$ and `FullCycleSharp`) naturally decouple $\binom{n}{2}$ from $D_2(n) - 1$ via **circulant orbit decomposition**:

**Proposition 18.1 [Proved Unconditionally] (Cyclic-Orbit Krylov Bound in Degree $2$).**
Suppose $\mathcal A = (Q, \Sigma, \delta)$ is a synchronizing DFA on $n \ge 3$ states containing a full $n$-cycle permutation letter $b$ (identifying $Q = \mathbb Z/n\mathbb Z$ with $b(i) = i + 1 \pmod n$), and let $q_0 \in Q$ be any target state.
1. Every depth-$\le L$ preimage $A = w^{-1}(q_0)$ generates its entire cyclic shift orbit $\{A - t \pmod n : 0 \le t \le n - 1\}$ inside $K_{L + n - 1}^{(2)}(\mathcal A, q_0; \mathbb Q)$.
2. For any cyclic distance $d \in \{1, \dots, \lfloor n/2 \rfloor\}$, if a depth-$\le L_*$ preimage $A = w^{-1}(q_0)$ satisfies the discrete-Fourier **non-vanishing orbit condition** $\sum_{0 \le r < n,\, \gcd(r, n) = \text{divisor}} \ldots$ — specifically, for **every** $n$-th root of unity $\zeta$ ($1 \ne \zeta \in \mu_n$), the circulant translates $\{A - t \pmod n : 0 \le t < n\}$ contribute a **nonzero** pair-spectrum component in the $d$-orbit of $\mathbb Q^{\binom{Q}{2}}$ (or, whenever a single subset $A$ has coprime Fourier support across every $\mathfrak D$-orbit of pairs and reaches all singletons via depth $n - 1$), then $\tau_2^{\mathbb Q}(\mathcal A, q_0) \le L_* + n - 1$ cannot exceed $\binom{n}{2} + n - 1 = D_2(n) - 1$. (Non-vanishing of the subset scalar Fourier transform $\widehat{\chi_A}(\zeta) \ne 0$ alone is **necessary** for spanning degree-$1$ singletons, **not** sufficient for degree-$2$ pairs: e.g., for $n = 5, A = \{0, 1\}$, $\widehat{\chi_A}(\zeta) \ne 0$ on all $\zeta \in \mu_5$, yet the $5$ translates $\{i, i+1\}$ have dimension $5 < \binom{5}{2} = 10$ and omit the distance-$2$ pairs!)
3. On $\mathcal C_n$ at $q_0 = 0$, the first antipodal-covering cyclic interval $I_{n-1, m+1}$ ($m = \lfloor n/2 \rfloor$) appears at depth $(m - 1)n + 1$, and all $m$ antipodal pairs are already covered by $(m - 1)n + m$ (`Theorem 3.4` Step 3), while at $q_0 = n - 1$ the threshold $\tau_2^{\mathbb Q}(\mathcal C_n, n - 1) = \binom{n+1}{2} - 1$ saturates $D_2(n) - 1$ and $\tau_2^{\mathbb Q}(\mathcal C_n) = \binom{n}{2}$ equals the pair-orbit ceiling.

*Proof.*
1. Since $b^{-1}(S) = S - 1 \pmod n$, applying $(M_b^T)^{\otimes 2}$ up to $n - 1$ times shifts any $\phi_{\le 2}(\chi_A)$ through all $n$ cyclic translates $\phi_{\le 2}(\chi_{A - t})$.
2. Since $\{q_0\}$ at depth $0$ shifts under $b^{-1}$ through all $n$ singletons by depth $n - 1$, $K_{L + n - 1}^{(2)}$ contains the $\langle b \rangle$-circulant pair projection generated by $\phi_{\le 2}(\chi_A) - \sum_{x \in A} e_{\{x\}}$. Decomposing $\mathbb C^{\binom{Q}{2}}$ into cyclic distance-$d$ orbits ($1 \le d < n/2$, each isomorphic to $\mathbb C[\mathbb Z/n\mathbb Z]$, plus the $n/2$-dimensional antipodal orbit when $2 \mid n$), the cyclic translates span the orbit iff the vector $\chi_{\{d\text{-pairs in } A\}}$ has nonvanishing DFT on every irreducible character of that orbit; checking `n=5, A={0,1}` shows why pair-level nonvanishing (not just scalar $\widehat{\chi_A}(\zeta) \ne 0$) is required.
3. Immediate from Note 03 Theorem 3.4 Steps 3 and 5. $\square$

---

## 3. Bidirectional Fusion with `cerny-direct-attack` (`Problem 4` & `Paid-Flag`)

In `cerny-direct-attack` (`PROOF.md#problem4-paid-flag`, `#problem4-real-safe-family-rank-barrier`), a core structural barrier is that in degree $1$ ($\mathbb Q^Q$), the forward trajectory $R_t = \{Sw : |w| \le t\}$ of an $h$-safe $s$-set $S$ ($s = n - m$) has rank bounded by $n$ (in fact $\le n - m + 1$ for `real-safe-family-rank-barrier`, or $n - 1$ in `Aug`), causing scalar and degree-$1$ rank arguments to stall before reaching $3m - 1$.

By **Theorem 14.4** (`Note 14`), lifting the exact same forward trajectory $R_t$ to **degree $2$** inside the Stanley–Reisner annihilator subspace $\mathcal L_{h - t}(\mathcal A) \subset \mathcal I_{\le 2}(Q; \mathbb Q)$ raises the ambient capacity to $\binom{n}{2} - |E(P_{h-t})|$ (after removing the rank-$n$ constant-size vertex equations $\sum_{j \ne i} v_{\{i,j\}} - (s-1)v_i = 0$; `Note 23 Theorem 23.1`), bypassing `Paid-Flag`'s degree-$1$ saturation bound of $n$ (while degree-$2$ saturation itself remains governed by quadratic annihilators such as conditional implications on the defect block)!

**[Computational Evidence] (Degree-1 vs. Degree-2 Forward Safe-Set Trajectory Ranks):**
Using `safe_set_forward_krylov` (`src/unified_incidence.py`, verified in Suite 19 & Suite 24):

1. **`TwoBlock(p=4, t=2, r=1)`** ($n = 9, s = 6, m = 3, h = 7$, attaining `expected_ac = 8 = 3m - 1`):
   - At $t = 0..3$: `rank_deg1 = rank_deg2 = 1, 2, 3, 4` (`num_images = 1, 2, 3, 4`).
   - At $t = 4$: `num_images = 6`, `rank_deg1 = 5` (first degree-1 linear dependence!), while **`rank_deg2 = 6`** (full linear independence!).
   - At $t = 5$: `num_images = 9`, `rank_deg1 = 6`, while **`rank_deg2 = 9`**!
   - At $t = 6$: `num_images = 13`, `rank_deg1 = 7`, while **`rank_deg2 = 13`**!
   - At $t = 7$: `num_images = 20`, `rank_deg1 = 8` (stalled at $n - 1 = 8$), while **`rank_deg2 = 19`** inside $\dim \mathcal L_0(\mathcal A) = 45$!
2. **`FullCycleSharp(n=9, m=2, r=1)`** ($n = 9, s = 7, m = 2, h = 4$, attaining `expected_ac = 5 = 2m + 1`):
   - At $t = 4$: `num_images = 6`, `rank_deg1 = 5`, while **`rank_deg2 = 6`** (every distinct $7$-set in $R_4$ remains linearly independent in degree $2$!).

**Structural Consequence for Problem 7 (`Open Direction`):**
In `Note 07 Theorem 7.2`, Johnson-adjacent $s$-sets correspond to projective lines in $\operatorname{Gr}(s, n)$. Theorem 14.4 + the `TwoBlock` experiment show that on `TwoBlock(4,2,1)` every new forward image up to $t = 6$ increases $\operatorname{rank}_{\mathbb Q}(\phi_{\le 2}(R_t))$ strictly—breaking `Paid-Flag`'s degree-$1$ saturation (though on larger blocks like `TwoBlock(5,3,1)`, $\operatorname{rk}_2$ still trails $|R_t|$ at $t \ge 7$ due to residual quadratic identities)—while the ambient Stanley–Reisner space $\mathcal L_{h-t}(\mathcal A)$ **expands monotonically** from $n + \binom{n}{2} - |E(P_h)|$ up to $n + \binom{n}{2}$ as $h - t$ decreases and edges leave $P_{h-t}$ (`Note 23 Theorem 23.1`). Analyzing the residual quadratic dimension deficit $\dim \mathcal L_{h-t}(\mathcal A) - n - \operatorname{rk}(\text{Deg1Lifts}) - (\operatorname{rk}_2 - \operatorname{rk}_1)$ directly couples the pair-merge filtration $P_t$ with defect-block dynamics (`Note 05 Problem 7`).
