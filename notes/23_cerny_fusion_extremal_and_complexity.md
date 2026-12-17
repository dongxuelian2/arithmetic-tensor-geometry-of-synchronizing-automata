# 23. Deep Černý Fusion, Problem 4 Degree-2 Algebra, Conjecture 5.1 & Complexity

This note deepens the bidirectional fusion between Arithmetic Tensor Geometry and the Černý research program (`Problem 4`, `Conjecture 5.1`, `Open Problem 6(2)`, and computational complexity of all core invariants).

---

## 1. Exact Degree-2 Annihilator Decomposition for Safe-Set Trajectories (Problem 4)

In `cerny-direct-attack` (`PROOF.md#problem4-paid-flag`), degree-$1$ linear independence of the forward trajectory $R_t = \{Sw : |w| \le t\}$ of an $h$-safe $s$-set $S$ ($s = n - m$) stalls once $\operatorname{rk}_1(R_t) = n$ (or $n - 1$). Round 4 proves an exact structural decomposition in degree $2$ ($\mathcal I_{\le 2}(Q; \mathbb Q)$).

**Theorem 23.1 [Proved Unconditionally] (Exact Decomposition of $\operatorname{Ann}_{\le 2}(R_t)$ & Lasserre Equivalence — `V13`, `V16`, `W41`, `W43`, `W44`).**
Let $S \subseteq Q$ be $h$-safe of size $s \ge 2$ and $R_t = \{Sw : |w| \le t\}$ for $0 \le t \le h$. Then:
1. *(Rank-$n$ constant-size vertex equations reduce effective capacity to pairs)* Every $T \in R_t$ has $|T| = s \ge 2$ and thus satisfies **both** the $|E(P_{h-t})|$ Stanley–Reisner edge equations $v_e = 0$ ($e \in E(P_{h-t})$) **and** the $n$ constant-size vertex-incidence equations:
   $$\ell_i(v) := \sum_{j \ne i} v_{\{i, j\}} - (s - 1) v_i = 0 \qquad (i \in Q).$$
   Because restricting $\ell_0, \dots, \ell_{n-1}$ to the $n$ singleton coordinates yields $-(s - 1) I_n$ (with $s - 1 \ne 0$), $\{\ell_i\}_{i \in Q}$ is **always** linearly independent of the pure pair equations $\{v_e = 0 : e \in E(P_{h-t})\}$! Consequently,
   $$\dim \mathcal L_{h-t}^{\text{size}}(\mathcal A) := \dim \bigl(\mathcal L_{h-t}(\mathcal A) \cap \bigcap_{i \in Q} \ker \ell_i\bigr) = \binom{n}{2} - |E(P_{h-t})|.$$
2. *(Exact residual quadratic deficit law — `V16` & Phase 2)* Writing $a_t := \binom{n}{2} - |E(P_{h-t})|$ (effective safe-pair capacity inside $\mathcal L_{h-t}^{\text{size}}$), $k_t := \operatorname{rk}_2(R_t) - \operatorname{rk}_1(R_t)$ (genuine degree-$2$ pair gain beyond degree-$1$ rank, satisfying $k_t \le \binom{\operatorname{rk}_1(R_t)}{2}$ and $a_t \ge k_t$), $g_t$ for the remaining unused quadratic capacity, and $r_t$ (`resid`) for the residual genuine quadratic annihilators beyond `SR + Size + Deg1Lifts`, the linear conservation law
   $$\kappa_t := a_t - k_t = g_t + r_t$$
   governs the safe-set trajectory (`V16`). On `TwoBlock(4, 2, 1)` ($n=9, s=6, h=7$) and `TwoBlock(5, 2, 1)` ($n=10, s=7, h=7$), both have **identical** trajectories $|R_t| = [1, 2, 3, 4, 6, 9, 13, 20]$, $\operatorname{rk}_1 = [1..8]$, $\operatorname{rk}_2 = [1, 2, 3, 4, 6, 9, 13, 19]$, and `resid = [0, 0, 0, 0, 1, 4, 7, 9]`—independent of the passive $p$-block—whereas `TwoBlock(5, 3, 1)` ($h=10$) develops $\operatorname{rk}_2 = [1, 2, 3, 4, 5, 7, 11, 16, 22, 30, 41]$ (`resid = [..., 3, 6, 9, 12, 14, 14]`), jumping sharply at the exit step $t = \operatorname{ac}$ (`19 -> 28` and `41 -> 55`).
3. *(Degree-$4$ Lasserre SOS matches clique-cover LP — `V13`, `W43`, `W44`)* On `TwoBlock(4, 2, 1)` ($\alpha(P_7) = 6 \to \alpha(P_8) = 4$) and `FullCycleSharp(9, 2, 1)` ($\alpha(P_4) = 7 \to \alpha(P_5) = 6$), degree-$4$ Lasserre sum-of-squares certificates coincide identically with clique-cover bounds $s - |C|$ via the identity $\sum_{C} (1 - \sum_{i \in C} x_i)^2 + (s - |C|) = s - \sum_i x_i + \sum_i (x_i^2 - x_i) + 2\sum_{C}\sum_{i < j \in C} x_i x_j$. On $C_5 \sqcup C_5$ (`W43`/`V04`), SDP moment matrices tighten the fractional bound from $5$ to Lovász $\vartheta(C_5 \sqcup C_5) = 2\sqrt{5} < 5$. Meanwhile, Plücker quadrics separate pairs of signed $2$-trades (such as the $8$-block Pasch trade on $Q = \{0, \dots, 8\}$, which satisfies $630$ Plücker relations, `W44`).

*Proof.* Linear independence of $\{\ell_i\}$ against $\{v_e : e \in E(P_{h-t})\}$ holds because each $v_e = 0$ is supported solely on $\binom{Q}{2}$ whereas the restriction of $(\ell_i)$ to $Q$ is $-(s-1)I_n$ ($\det = (-(s-1))^n \ne 0$). All polynomial SOS identities and `TwoBlock`/`FullCycleSharp` trajectories are verified in `Suite 32` (`src/verify_theorems.py`). $\square$

*(Also note `V11`'s arithmetic capacity check for critical parameter $(n, s, m, t) = (21, 15, 6, 17)$: $\binom{21}{2} = 210 < 211 = 1 + 20 + \binom{20}{2}$ leaves $190$ required independent pair relations before $t = 17$, explaining why `Paid-Flag` vs quadratic capacity couples `m = 6` to $|E(P_{h-t})|$.)*

---

## 2. Cyclic-Letter Degree-2 Bounds, Conjecture 5.1 & Problem 6(2)

**Theorem 23.2 [Proved Unconditionally + Survey] (Repaired `Prop 18.1`, Binary Full-Cycle Criterion, and `Problem 6(2)` Co-Singleton Characterization — `V02`, `V23`, `V24`, `V25`).**
1. *(Hypothesis (H) repair for Proposition 18.1(2) — `V23`)* In a cyclic-letter synchronizing DFA ($b(i) = i + 1 \pmod n$) with target $q_0$: if a depth-$\le L_*$ preimage $A = w^{-1}(q_0)$ satisfies discrete-Fourier non-vanishing on **every** $\langle b \rangle$-orbit of unordered pairs $\chi_{\{d\text{-pairs in } A\}}$ (rather than merely scalar $\widehat{\chi_A}(\zeta) \ne 0$), then $\tau_2^{\mathbb Q}(\mathcal A, q_0) \le L_* + n - 1$. On the single-pair full-cycle DFA `fcs(7, 0, 2)` ($a = [2, 1, 2, 3, 4, 5, 6], b = (i+1)\bmod 7$) at $q_0 = 2$, $\tau_2^{\mathbb Q}(2) = 19 \le \binom{7}{2} = 21$ (and `full_cycle_sharp(7, 2, 1)` satisfies $\tau_2^{\mathbb Q} = 10 \le 21$).
2. *(Binary full-cycle synchronizing characterization — `V24`)* Neither `CPR4` nor `Kari6` possesses a full $n$-cycle permutation letter; among binary DFAs *with* a full $n$-cycle attaining maximal $\operatorname{rt} = (n - 1)^2$ ($n = 3..6$), all conform to Černý's cyclic-interval trajectory.
3. *(Problem 6(2) `argmin` co-singleton equivalence — `V25`, `V02`)* Across extremal DFAs attaining $\operatorname{rt}(\mathcal A) = (n - 1)^2$ (`Cerny_n`, `CernyPartner_3`, `CPR4`, `Roman5`, `Kari6`) and maximal-threshold slow classes (`Slow5_rt15`, `Slow6_rt20/22`), there is a unique minimizing target $q_{\min} = \arg\min_q \operatorname{rt}_q(\mathcal A)$ with $\operatorname{rt}_{q_{\min}} = \operatorname{rt}$, every co-singleton $Q \setminus \{j\}$ appears by depth $\operatorname{rt} - 1$ ($\mathcal B_{\operatorname{rt}-1}(\mathcal A, q_{\min}) = \partial\Delta^{n-1} \simeq S^{n-2}$, top Betti $= 1$), and $\sigma_{\mathbb Q}(\mathcal A) \ge 3$. By contrast, `AGV_W4` (`rt = 7`, $q_{\min} = 1$: $\tau^{\mathbb Q}(1) = \{1:2, 2:5, 3:7\}$) has only $3/4$ co-singletons (contractible $\mathcal B_6$) yet still satisfies $\sigma_{\mathbb Q} = 3$ because the co-singleton boundary equivalence holds cleanly modulo **whether** $q_{\min}$ attains $\sigma_{\mathbb Q}$ before full preimage completeness!
4. *(Zero counterexamples to `Conjecture 5.1`)* Exhaustive checks at $n = 3$, all $n = 4$ (`perm, any`, `rt >= 7`), all $n = 5$ (`perm, any`, `rt >= 11`), all $n = 6$ (`6-cycle, rank-5`, `rt >= 20`), plus `~10,700` random/hill-climbing DFAs (`n = 4, 5, 6`) find **$0$ counterexamples** to $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ (`Conjecture 5.1(3)`) and confirm `Cerny_n` ($n \ge 4$) is the unique extremal family with $\sigma_{\mathbb Q} = 3$ at $\operatorname{rt} = (n - 1)^2$ (`Roman5` has $\sigma_{\mathbb Q} = 5$, `Kari6` has $\sigma_{\mathbb Q} = 6$, `CPR4` has $\sigma_{\mathbb Q} = 4$).

*Proof.* Items 1–3 verified directly in `Suite 33` (`src/verify_theorems.py`). $\square$

---

## 3. Computational Complexity Classification of ATG Invariants & `W48` Regimes

**Theorem 23.3 [Proved Unconditionally] (Polynomial-Time Decision Classification for Fixed $r$ — `V80`).**
Let $\mathcal A = (Q, \Sigma, \delta)$ ($n = |Q|, k = |\Sigma|$), $q \in Q$, and threshold $L \in \mathbb Z_{\ge 0}$ (encoded in either unary or binary).
1. For every **fixed constant $r \ge 1$** ($D = D_r(n) = O(n^r)$):
   - Deciding $\tau_r^{\mathbb Q}(\mathcal A, q) \le L$ and $\tau_r^{\mathbb F_p}(\mathcal A, q) \le L$ is in **$\mathrm{PTIME}$** (time $O(\min(L, D)\, k\, D^3)$ arithmetic operations with polynomial bit-length in $\log n, \log p$), because Krylov chains stabilize by depth $D$: $K_{D+1}^{(r)} = K_D^{(r)}$.
   - Deciding $\tau_r^{\mathbb Z}(\mathcal A, q) \le L$ is in **$\mathrm{PTIME}$** via bounded-width Hermite Normal Form (HNF) saturation along $K_0 \subseteq K_1 \subseteq \cdots \subseteq K_{\min(L, D_{\text{int}})}$ (controlling integer entry bit-lengths across $O(D)$ saturation steps).
   - For fixed $r \ge 1$, the binary-vs-unary encoding distinction for $L$ disappears identically by comparison with the polynomial saturation horizon (contrast **variable $r$**, where $D_r(n)$ is exponential).
2. *(Pair spectral invariants)* Testing $\rho_2(\mathcal A) < 1$ (synchronizability) and computing the exact rational scalar $\mathbf 1^T N_2(\mathcal A)\mathbf 1 = \mathbf 1^T (I - \frac{1}{k}B_2^T)^{-1}\mathbf 1$ are in **$\mathrm{PTIME}$**, whereas $\rho_2(\mathcal A)$ itself is generally algebraic (not rational) and $1^T N_2 1$ governs **pair** hitting expectations rather than the $2^n$-state subset expectation $\mathbb E[T_{\text{reset}}(\mathcal A)]$.

*Proof.* Saturation $K_{L+1} = K_L \implies K_m = K_L$ ($\forall m \ge L$) limits depth to $D_r(n) = O(n^r)$ over fields; over $\mathbb Z$, Hermite Normal Form maintains $D_r(n) \times D_r(n)$ triangular generators with polynomial bit-growth across $\le D_r(n)\log(\det) + D_r(n)$ lattice-index halvings (`V80`). $\square$

### Systematic Recovery Regimes Across `F01–F08` (`W48`) & Triangular Reducibles (`W46`)
1. **`W48` Four Structural Regimes:** (i) *Eulerian DFAs* preserve uniform state stationary law $\pi = \mathbf 1/n$ (NOT uniform pair law); (ii) *Permutation-letter DFAs* guarantee $\det C_{2,L} \ne 0$, $\rho_2 > 0$, and automatic `F08` fiber-alignment; (iii) *One-cluster DFAs* collapse degree-$1$ $\tau_1^{\mathbb Q}$ near cluster depth while retaining torsion once $n$ grows; (iv) *Circulant-pair DFAs* obey the pure prime-power no-go (`Thm 21.2(3)`).
2. **`W46` Binary Triangular Reducible:** `reducible_e2_binary(6)` attains $\operatorname{rt} = 11$ with upper-triangular $E_2$-quotient decomposition matching the reduced secular pair-block dynamics (`W46`).
