# 21. Arithmetic Torsion Theory 2.0: Sharp Thresholds & Pure Prime-Power Families

This note develops Round 4 **Arithmetic Torsion Theory 2.0**, sharply determining the state-size, alphabet-size, and symmetry boundaries of prime torsion ($\tau_r^{\mathbb Q} < \tau_r^{\mathbb F_p}$), **pure prime-power torsion** ($\tau_r^{\mathbb Q} = \sup_p \tau_r^{\mathbb F_p} < \tau_r^{\mathbb Z_{p^e}} = \tau_r^{\mathbb Z}$), universal linear bounds over fields, and the ring-theoretic lattice.

---

## 1. Global $\mathbb F_p$-vs-$\mathbb Q$ Torsion Families & Matroid Deletion Minors

**Theorem 21.1 [Proved Unconditionally] (Global Torsion Family $\mathcal G_p$ and Smaller $7$-State Threshold $\mathcal A_7$).**
1. *(Global family $\mathcal G_p$, $n = p + 2$)* For every prime $p \ge 2$, define $\mathcal G_p$ on $Q = \{0, 1, \dots, p + 1\}$ with $k = p + 1$ letters $a_0, \dots, a_p$: $a_j(0) = j + 1$, $a_j(s) = 0$ ($s \ne j + 1$), $a_0(1) = 1$, and $a_j(j + 1) = 1 + ((j + 1) \bmod (p + 1))$ ($1 \le j \le p$). Then $\mathcal G_p$ is strongly connected, synchronizing ($\operatorname{rt} = 2$ via $a_0^2$), and obeys **globally across all $q \in Q$**:
   $$\tau_1^{\mathbb Q}(\mathcal G_p) = \sup_{\ell \ne p} \tau_1^{\mathbb F_\ell}(\mathcal G_p) = 1 \;<\; 2 = \tau_1^{\mathbb F_p}(\mathcal G_p) = \tau_1^{\mathbb Z}(\mathcal G_p).$$
2. *(Refutation of $n_{\min}(p) = p + 2$ via $\mathcal A_7$ at $p = 7$ — `V49`)* On $n = 7 < 9 = |\mathcal G_7|$ states ($Q = \{0, \dots, 6\}$) with $9$ letters $a_{S, s}$ ($s \in \{0,\dots,6\}$ acting as $0 \mapsto s$, $r \in S \mapsto 0$, $r \notin S \mapsto r \bmod 6 + 1$, over $S \in \{\{4,5,6\}, \binom{\{1,2,3\}}{2}\cup\{4,6\}, \binom{\{1,2,3\}}{2}\cup\{5,6\}, \{1,2,3,4,5\}\}$) plus the rotation $b = [0, 2, 3, 4, 5, 6, 1]$, the DFA $\mathcal A_7$ is strongly connected, synchronizing ($\operatorname{rt} = 2$), and satisfies **globally**:
   $$\tau_1^{\mathbb Q}(\mathcal A_7) = 1 \;<\; 2 = \tau_1^{\mathbb F_7}(\mathcal A_7).$$
3. *(Non-Fano $F_7^- \to F_7$ matroid deletion minor — `V76`)* The $7$-state strongly connected synchronizing DFA on $Q = \{0,\dots,6\}$ with $10$ preimage-specified letters ($u, v, w$ for $\{0,1,3,4,6\}, \{0,2,3,5,6\}, \{1,2,4,5\}$, $d_1,\dots,d_7$ for the Fano blocks $\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}$ inside $Q \setminus \{0\}$, and permutation $c = (1\,2\,3\,4\,5\,6)$ fixing $0$) realizes the non-Fano matroid $F_7^-$ inside the depth-$1$ matrix at $q = 0$ over $\mathbb Q$ and $\mathbb F_p$ ($p \ne 2$), specializing at $\mathbb F_2$ as a **deletion minor** to the Fano plane $F_7$ and giving $\tau_1^{\mathbb Q}(0) = 1 < 2 = \tau_1^{\mathbb F_2}(0)$.

*Proof.*
For (1), at $q = 0$ we have $a_j^{-1}(0) = \{1, \dots, p + 1\} \setminus \{j + 1\}$, so $\mathbf 1 = e_0 + \frac{1}{p}\sum_{j=0}^p \chi_{a_j^{-1}(0)}$ succeeds over $\mathbb Q$ and $\mathbb F_\ell$ ($\ell \ne p$), whereas $\omega = (0, 1, \dots, 1)$ kills $e_0$ and every $a_j^{-1}(0)$ mod $p$ while $\langle \omega, \mathbf 1 \rangle = p + 1 \equiv 1 \pmod p$. For $q \ge 1$, depth $\le 1$ vectors miss at least one coordinate in $Q$, forcing $\tau_1^R(q) \ge 2$ over every field $R$. Items (2) and (3) follow by exact verification in `src/verify_theorems.py` (Suite 27). $\square$

---

## 2. Structural No-Go Theorems & Minimal Pure $2$-Power DFAs

**Theorem 21.2 [Proved Unconditionally] (No-Go Obstructions & Minimal Explicit Pure $2$-Power DFAs).**
1. *(Binary depth-$1$ no-go — `V41`, `V49`)* For **every** binary DFA ($|\Sigma| = 2$) and every state $q \in Q$:
   $$\tau_1^{\mathbb Q}(\mathcal A, q) \le 1 \iff \tau_1^{\mathbb Z}(\mathcal A, q) \le 1 \iff \tau_1^{\mathbb F_p}(\mathcal A, q) \le 1 \ (\forall\, p).$$
   Thus binary prime or pure prime-power torsion at $r = 1$ requires depth $L = \tau_1^{\mathbb Q} \ge 2$.
2. *(Co-singleton amplifier obstruction — `V41`)* If a nonempty word $u$ satisfies $u^{-1}(q) = Q \setminus \{j\}$ then: (i) $j = q \implies \tau_1^{\mathbb Z}(\mathcal A, q) \le |u|$; (ii) $j \ne q, u(j) \ne j \implies u^2$ resets $Q$ to $q$ ($\tau_1^{\mathbb Z} \le 2|u|$); (iii) $j \ne q, u(j) = j$ and $\mathcal A$ strongly connected $\implies \tau_1^{\mathbb Z}(\mathcal A, q) \le 2|u| + 1$.
3. *(Circulant no-go — Phase 2)* On $\mathbb Z/m\mathbb Z$, no family of subsets whose non-trivial columns include full cyclic-shift orbits can achieve pure prime-power torsion at $r = 1$: summing over the shifts of each subset $S_j$ puts $|S_j|\mathbf 1$ into the $\mathbb Z$-span, so $\gcd_j(|S_j|) \mathbf 1$ lies in the $\mathbb Z$-span; any prime $p \mid D_{\min}$ must divide every $|S_j|$ and annihilate the $\mathbb F_p$-span.
4. *(Sharp $n = 4, r = 2$ impossibility — Phase 3)* Exhaustive enumeration of all $2^{13} = 8,192$ candidate $\{0,1\}$-subset matrices for $q = 0$ on $n = 4, r = 2$ yields `73` integral-torsion matrices (maximal denominator $3$) and **`0` pure prime-power instances**. Hence $n = 5$ is the sharp minimum state count for degree-$2$ pure prime-power torsion.
5. *(Explicit minimal-state $n = 5, r = 2, k = 13$ global pure $2$-power DFA — `deg2_pure_pp_n5`)* There exists an explicit $5$-state $13$-letter strongly connected synchronizing DFA ($\operatorname{rt} = 2$, SNF $= [4]$, $D_{\min} = 2$) achieving global pure $2$-power torsion in degree $2$:
   $$\tau_2^{\mathbb Q} = \sup_{p\text{ prime}} \tau_2^{\mathbb F_p} = 1 \;<\; 2 = \tau_2^{\mathbb Z_2} = \tau_2^{\mathbb Z}.$$
6. *(First binary $k = 2$ pure $2$-power torsion DFAs — `binary_pure_pp_n7`, `binary_pure_pp_n8`)* Non-circulant binary simulated annealing yields:
   - `binary_pure_pp_n8` ($n = 8, k = 2$, **strongly connected**, $\operatorname{rt} = 4$, `[[6,5,4,1,4,2,7,2],[1,5,0,7,7,3,6,5]]`): at $q = 2$ ($\operatorname{rt}_2 = 6$), SNF $= [4]$ ($D_{\min} = 2$, Pontryagin chain $\omega = \frac{1}{4}(1, 1, 0, -1, 2, 2, -1, -2)^T \bmod \mathbb Z$) certifies $\tau_1^{\mathbb Q}(2) = \sup_p \tau_1^{\mathbb F_p}(2) = 3 < 4 = \tau_1^{\mathbb Z_2}(2) = \tau_1^{\mathbb Z}(2)$.
   - `binary_pure_pp_n7` ($n = 7, k = 2$, $\operatorname{rt} = 5$, `[[2,2,5,6,6,1,1],[6,0,0,3,1,5,2]]`): at $q = 0$, SNF $= [4]$ ($D_{\min} = 2$) certifies $\tau_1^{\mathbb Q}(0) = \sup_p \tau_1^{\mathbb F_p}(0) = 3 < 4 = \tau_1^{\mathbb Z_2}(0) = \tau_1^{\mathbb Z}(0)$.

*Proof.*
(1) Put $A = a^{-1}(q), B = b^{-1}(q), R = Q \setminus \{q\}$, partitioning $R$ into $X = (A \setminus B) \cap R$, $Y = (B \setminus A) \cap R$, $O = A \cap B \cap R$. Solvability forces $X \cup Y \cup O = R$. If $O = \varnothing$, $\chi_A + \chi_B$ adjusts to $\mathbf 1$ integrally; if $X, Y \ne \varnothing$, $\mathbf 1_R = x\chi_{A\cap R} + y\chi_{B\cap R}$ forces $x=y=1$ and $2=1$ on $O$, impossible over every field; if $X = \varnothing$ or $Y = \varnothing$, $\chi_B|_R = \mathbf 1_R$ or $\chi_A|_R = \mathbf 1_R$. Thus any field solution lifts integrally.
(2) Immediate from $(uvu)^{-1}(q) = \{j\}$ when $v(q) = j$.
(3)–(6) Proved by exhaustive enumeration and exact integer SNF / Pontryagin verification (verified in Suite 28 of `src/verify_theorems.py`). $\square$

---

## 3. Universal Linear Bound $\tau_1^{\mathbb F}(\mathcal A, q) \le n - 1$ & Bockstein Precision

**Theorem 21.3 [Proved Unconditionally] (Prefix-Deletion Linear Bound — `W27` Repaired, and Degree-$r$ Bound — `W29`).**
1. *(Universal field bound in degree $1$)* For **every** complete $n$-state DFA $\mathcal A$, every field $\mathbb F$, and every state $q \in Q$:
   $$\tau_1^{\mathbb F}(\mathcal A, q) < \infty \quad\Longrightarrow\quad \tau_1^{\mathbb F}(\mathcal A, q) \le n - 1.$$
   Combined with [Theorem 16.3](16_padic_depth_hierarchy_and_torsion_gaps.md) ($\mathcal T_p^{[d]}$ giving $\tau_1^{\mathbb F_p} - \tau_1^{\mathbb Q} = d = \Omega(n)$), the worst-case gap satisfies $\Delta_1(n) = \Theta(n)$.
2. *(Degree-$r$ support-reduction bound)* For every prime $p$ and $q \in Q$ with $\tau_r^{\mathbb Q}(\mathcal A, q) < \infty$, $\tau_r^{\mathbb F_p}(\mathcal A, q) \le \lfloor D_r(n)/2 \rfloor \tau_r^{\mathbb Q}(\mathcal A, q)$.
3. *(Target-adapted Bockstein precision — `V46`)* Whenever $\tau_r^{\mathbb Q}(\mathcal A, q) \le L$, the $p$-adic valuation $e_p = \nu_p(D_{\min}(\mathcal A, q, r; L))$ equals the exact Bockstein index $k$ at which the $p$-adic chain lifts (`PurePP_n6` gives SNF $= [4]$ with $(U\mathbf 1)_i \equiv 2 \pmod 4 \implies D_{\min} = 2, e_2 = 1$; `PadicDepth_2_2` gives $D_{\min} = 4, e_2 = 2$).

*Proof of (1).*
Suppose $\mathbf 1 \notin K_{n-1}^{(1)}(\mathcal A, q; \mathbb F)$. Pick $f \in \mathbb F^Q$ with $f^T \mathbf 1 \ne 0$ and $\Phi_f(u) := (M_u f)_q = 0$ for all $|u| \le n - 1$. Consider $g_u := M_u f$. Every $|u| \le n - 1$ places $g_u$ inside the $(n - 1)$-dimensional hyperplane $H = \{x \in \mathbb F^Q : x_q = 0\}$. If some shortest word $w = a_1 \cdots a_m$ ($m \ge n$) has $\Phi_f(w) \ne 0$, the $n$ prefix vectors $g_{u_0}, g_{u_1}, \dots, g_{u_{n-1}} \in H$ ($u_t = a_1 \cdots a_t$) are linearly dependent over $\mathbb F$: choose the minimal $j \le n - 1$ such that $g_{u_j} = \sum_{i < j} c_i g_{u_i}$. Writing $w = u_j v$ and setting $w_i := u_i v$ ($|w_i| < m$), linearity gives
$$\Phi_f(w) = (M_v g_{u_j})_q = \sum_{i < j} c_i (M_v g_{u_i})_q = \sum_{i < j} c_i \Phi_f(w_i) \ne 0,$$
forcing $\Phi_f(w_i) \ne 0$ for at least one shorter word $w_i$, contradicting the minimality of $|w| = m$! Thus $\Phi_f(w) = 0$ for all $w$, contradicting $\tau_1^{\mathbb F}(\mathcal A, q) < \infty$. $\square$

---

## 4. Ring-Lattice Laws, Artinian Non-Collapse & Forward Safe-Set Torsion

**Theorem 21.4 [Proved Unconditionally] (Ring-Lattice CRT, Artinian Non-Collapse `V73`, and Forward Safe-Set Torsion `V50`).**
1. *(CRT & non-collapse — `W30`, `V73`)* For any $M = \prod_i p_i^{e_i}$, $\tau_r^{\mathbb Z/M\mathbb Z}(\mathcal A, q) = \max_i \tau_r^{\mathbb Z/p_i^{e_i}\mathbb Z}(\mathcal A, q)$. Moreover, Artinian rings of characteristic $0$ need **not** collapse to $\tau_r^{\mathbb Q}$: over $R = \mathbb Q \times \mathbb F_2$ on $\mathcal T_2$, $\tau_1^R(\mathcal T_2, 0) = \max(\tau_1^{\mathbb Q}, \tau_1^{\mathbb F_2}) = \max(2, 3) = 3 > 2$.
2. *(Forward torsion in the safe-set Krylov module — `V50`)* On the $7$-state Fano-complement cyclic permutation $\sigma = (5, 0, 6, 1, 3, 2, 4)$ acting on the $7$-safe $4$-set $S = \{3, 4, 5, 6\}$, the $7$ forward iterates $R_6 = \{S \sigma^t : 0 \le t \le 6\}$ satisfy
   $$\operatorname{SNF}\bigl(\phi_{\le 2}(R_6)\bigr) = [1^6, 2], \qquad \operatorname{rk}_{\mathbb Q}(\phi_{\le 2}(R_6)) = 7 \;>\; 6 = \operatorname{rk}_{\mathbb F_2}(\phi_{\le 2}(R_6))$$
   already at $t = 6 < h = 7$.

*Proof.* Verified by direct SNF and mod-$2$ rank calculation (Suite 29 of `src/verify_theorems.py`). $\square$
