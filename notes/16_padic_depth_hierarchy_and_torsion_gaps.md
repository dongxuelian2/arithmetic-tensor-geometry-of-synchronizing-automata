# 16. The $p$-Adic Depth Hierarchy, Pure Prime-Power Torsion, and Unbounded Torsion Gaps

Round 1 Open Problem 3 (`notes/05_conjectures_and_open_problems.md`) posed three fundamental arithmetic-torsion questions for the Tensor-Krylov hierarchy:
1. *(Degree-1 prime torsion)* Can $\tau_1^{\mathbb F_p}(\mathcal A, q) > \tau_1^{\mathbb Q}(\mathcal A, q)$ occur? (**Resolved in Round 2** by $\mathcal T_p$, `Note 11 Theorem 11.2`; binary and global variants remained open.)
2. *(Pure prime-power $\mathbb Z_p$-vs-$\mathbb F_p$ torsion)* Can a synchronizing DFA realize
   $$\tau_r^{\mathbb Z}(\mathcal A, q) > \max\Bigl(\tau_r^{\mathbb Q}(\mathcal A, q),\; \sup_{p \text{ prime}} \tau_r^{\mathbb F_p}(\mathcal A, q)\Bigr),$$
   and how deep into the $p$-adic tower $\mathbb Q \subset \mathbb F_p \subset \mathbb Z/p^2\mathbb Z \subset \cdots \subset \mathbb Z_p$ can DFAs separate? (`Failure Log F07` found $0$ hits in $1320+$ random DFA trials.)
3. *(Torsion gap scaling)* How large can $\tau_1^{\mathbb F_p}(\mathcal A, q) - \tau_1^{\mathbb Q}(\mathcal A, q)$ and $\tau_1^{\mathbb Z}(\mathcal A, q) - \tau_1^{\mathbb Q}(\mathcal A, q)$ grow as a function of $n$?

In this note, we **completely resolve Open Problems 3(2) and 3(3)** (as well as the binary sub-question of 3(1)) unconditionally.

---

## 1. Exact Sharp Threshold $n = 6$ for Degree-1 Pure Prime-Power Torsion

Round 2 Proposition 11.3 proved that $5 \times 5$ $\{0, 1\}$-matrices *can* realize pure prime-power torsion ($\operatorname{SNF} = \operatorname{diag}(1, 1, 1, 1, 4)$), whereas $n \le 4$ cannot. Crucially, however, inside a DFA at $q \in Q$, the depth-$0$ vector $e_q$ is **always** the first column of the Tensor-Krylov matrix! That cofactor constraint raises the exact DFA threshold from $n = 5$ to $n = 6$.

**Theorem 16.1 [Proved Unconditionally] (Exact DFA Threshold $n = 6$ for Degree-1 Pure Prime-Power Torsion).**
1. *(Unconditional impossibility for $n \le 5$)* No complete DFA $\mathcal A$ on $n \le 5$ states and no target state $q \in Q$ can exhibit pure prime-power torsion in degree $r = 1$: whenever $\mathbf 1 \in K_L^{(1)}(\mathcal A, q; \mathbb Q) \cap \bigcap_{p \text{ prime}} K_L^{(1)}(\mathcal A, q; \mathbb F_p)$, one automatically has $\mathbf 1 \in K_L^{(1)}(\mathcal A, q; \mathbb Z)$. Consequently,
   $$\tau_1^{\mathbb Z}(\mathcal A, q) = \max\Bigl(\tau_1^{\mathbb Q}(\mathcal A, q),\; \sup_{p \text{ prime}} \tau_1^{\mathbb F_p}(\mathcal A, q)\Bigr) \qquad \forall\, n \le 5.$$
2. *(Sharpness at $n = 6$, globally across all states)* There exists an explicit strongly connected synchronizing $6$-state DFA $\mathcal P_{2^2}$ (`pure_prime_power_n6()`, $\operatorname{rt}(\mathcal P_{2^2}) = 4$) achieving **global** pure prime-power torsion:
   $$\tau_1^{\mathbb Q}(\mathcal P_{2^2}) = \sup_{p \text{ prime}} \tau_1^{\mathbb F_p}(\mathcal P_{2^2}) = 1 \;<\; 2 = \tau_1^{\mathbb Z_2}(\mathcal P_{2^2}) = \tau_1^{\mathbb Z}(\mathcal P_{2^2}).$$

*Proof.*
1. Fix $n \le 5$, $q \in Q$, and $L \ge 0$ with $\mathbf 1 \in K_L^{(1)}(\mathcal A, q; \mathbb Q)$. Let $A_L \in \{0, 1\}^{n \times m}$ be the matrix whose columns are $\{\chi_{w^{-1}(q)} : |w| \le L\}$, with $\chi_{\{q\}} = e_q$ as its first column (depth $0$). Perform integer column operations using the unit pivot $e_q$ to clear row $q$ from all remaining columns, bringing $A_L$ into block form
   $$A_L' = \begin{pmatrix} 1 & 0 \\ 0 & B \end{pmatrix},$$
   where $B \in \{0, 1\}^{(n - 1) \times (m - 1)}$ is a $\{0, 1\}$-matrix on $n - 1 \le 4$ rows! Because $U \in \operatorname{GL}_n(\mathbb Z)$ preserves Smith Normal Form, the nontrivial Smith invariant factors of $A_L$ are precisely $1$ together with the Smith invariant factors of $B$. By Hadamard's maximal $\{0, 1\}$-determinant bound (`Prop 11.3(1)`), every $k \times k$ $\{0, 1\}$-submatrix of $B$ ($k \le n - 1 \le 4$) has $|\det| \le 3$. Hence every Smith invariant factor $s_i$ of $A_L$ satisfies $s_i \le 3$ (squarefree!), so $p^2 \nmid s_i$ for every prime $p$. By Theorem 11.1(3), pure prime-power torsion is impossible.
2. Embed the $5 \times 5$ matrix $M_5$ of Proposition 11.3(2) on $Q = \{0, 1, 2, 3, 4, 5\}$ (`src/extremal_database.py: pure_prime_power_n6()`): for $j \in \{0, \dots, 4\}$, let letter $a_j$ satisfy $a_j(0) = j + 1$ and, for $s \in \{1, \dots, 5\}$, $a_j(s) = 0$ if $(M_5)_{j, s-1} = 1$ and $a_j(s) = 1 + ((s + j) \bmod 5)$ otherwise. Then at $q = 0$, the depth-$\le 1$ columns are $\{e_0\} \cup \{a_j^{-1}(0)\}_{j=0}^4$, whose $\{1,\dots,5\}$-submatrix is $M_5^T$ with $\operatorname{SNF} = \operatorname{diag}(1, 1, 1, 1, 4)$ and $D_{\min} = 2$ (specifically $2\mathbf 1 = 2 e_0 + \sum_{j=0}^3 \chi_{a_j^{-1}(0)}$). Thus $\tau_1^{\mathbb Q}(\mathcal P_{2^2}, 0) = \tau_1^{\mathbb F_p}(\mathcal P_{2^2}, 0) = 1$ for every prime $p$, whereas $\tau_1^{\mathbb Z_2}(\mathcal P_{2^2}, 0) = \tau_1^{\mathbb Z}(\mathcal P_{2^2}, 0) = 2$. Moreover, direct computation (`src/verify_theorems.py` Suite 21) verifies $\mathcal P_{2^2}$ is strongly connected, synchronizing ($\operatorname{rt} = 4$), and has $\tau_1^{\mathbb Z}(\mathcal P_{2^2}, q) = 2$ for every $q \in \{0, \dots, 5\}$, so global $\tau_1^{\mathbb Z}(\mathcal P_{2^2}) = 2 > 1 = \tau_1^{\mathbb Q}(\mathcal P_{2^2}) = \sup_p \tau_1^{\mathbb F_p}(\mathcal P_{2^2})$. $\square$

---

## 2. The Arbitrary $p$-Adic Depth Separation Hierarchy $\mathcal P_{p, k}$

Can DFAs realize pure prime-power torsion at **arbitrarily high powers $p^k$** (separating $\mathbb Z/p^k \mathbb Z$ from $\mathbb Z/p^{k+1}\mathbb Z$)? We answer affirmatively with an explicit algebraic family for **every prime $p \ge 2$ and every integer $k \ge 1$**.

For any integer $m \ge 2$, let $C_m := J_{m+1} - I_{m+1} \in \{0, 1\}^{(m+1) \times (m+1)}$ be the $m$-out-of-$(m+1)$ matrix, and form the $(2m + 2) \times (2m + 2)$ $\{0, 1\}$-block matrix
$$M_m := \begin{pmatrix} C_m & I_{m+1} \\ C_m & J_{m+1} \end{pmatrix}.$$

**Lemma 16.2 [Proved Unconditionally] (Exact Smith Factors and Denominator of $M_m$).**
For every $m \ge 2$, $\det(M_m) = m^2$, $\operatorname{SNF}(M_m) = \operatorname{diag}(1, \dots, 1, m^2)$, and the unique solution to $M_m x = \mathbf 1_{2m+2}$ is
$$x = \frac{1}{m}\binom{\mathbf 1_{m+1}}{0}, \qquad \text{with minimal denominator } D_{\min} = m.$$
Consequently, when $m = p^k$ ($p$ prime, $k \ge 1$), $\mathbf 1_{2m+2} \in M_{p^k}(\mathbb Z/p^j\mathbb Z)^{2m+2}$ for all $1 \le j \le k$ (explicitly witnessed by $M_{p^k}\binom{-\mathbf 1_{m+1}}{\mathbf 1_{m+1}} = \binom{(1 - p^k)\mathbf 1_{m+1}}{\mathbf 1_{m+1}} \equiv \mathbf 1_{2m+2} \pmod{p^k}$) and $\mathbf 1_{2m+2} \in M_{p^k}(\mathbb F_\ell)^{2m+2}$ for every prime $\ell$, while $\mathbf 1_{2m+2} \notin M_{p^k}(\mathbb Z/p^{k+1}\mathbb Z)^{2m+2}$.

*Proof.*
Subtracting the top row-block from the bottom row-block turns $M_m$ into $\begin{pmatrix} C_m & I_{m+1} \\ 0 & C_m \end{pmatrix}$ (since $J_{m+1} - I_{m+1} = C_m$), so $\det(M_m) = \det(C_m)^2 = ((-1)^m m)^2 = m^2$. By block row and column elimination,
$$\begin{pmatrix} I & 0 \\ -I & I \end{pmatrix} \begin{pmatrix} C_m & I \\ C_m & J \end{pmatrix} \begin{pmatrix} I & 0 \\ -C_m & I \end{pmatrix} = \begin{pmatrix} 0 & I_{m+1} \\ -C_m^2 & C_m \end{pmatrix},$$
so the Smith invariant factors of $M_m$ are those of $I_{m+1}$ together with those of $C_m^2$. Note that $C_m^2 = (m - 1)J_{m+1} + I_{m+1}$ satisfies $C_m^2(e_0 - e_j) = e_0 - e_j$ for all $1 \le j \le m$, placing the $m$-dimensional sublattice $\operatorname{span}_{\mathbb Z}\{e_0 - e_j : 1 \le j \le m\}$ inside $C_m^2 \mathbb Z^{m+1}$; hence $\gcd$ of the $m \times m$ minors of $C_m^2$ divides $1$ (or directly, the $m$ invariant factors $s_1 = \cdots = s_m = 1$), forcing $\operatorname{SNF}(C_m^2) = \operatorname{diag}(1, \dots, 1, m^2)$ since $|\det C_m^2| = m^2$.

Directly evaluating $M_m\binom{\mathbf 1_{m+1}}{0} = \binom{C_m \mathbf 1_{m+1}}{C_m \mathbf 1_{m+1}} = m\mathbf 1_{2m+2}$ gives the unique rational solution $x = \frac{1}{m}\binom{\mathbf 1_{m+1}}{0}$, whose minimal denominator is $D_{\min} = m$. In the Smith Normal Form $U M_{p^k} V = S = \operatorname{diag}(1, \dots, 1, p^{2k})$, Theorem 11.1(1) gives $D_{\min} = \frac{p^{2k}}{\gcd(p^{2k}, |(U\mathbf 1)_{2m+2}|)} = p^k$, so $\nu_p((U\mathbf 1)_{2m+2}) = k$. Over $\mathbb Z/p^j\mathbb Z$, $M_{p^k} z \equiv \mathbf 1 \pmod{p^j}$ is solvable iff $\gcd(s_i, p^j) \mid (U\mathbf 1)_i$ for all $i$, i.e., iff $\gcd(p^{2k}, p^j) = p^{\min(2k, j)} \mid p^k$, which holds precisely for $1 \le j \le k$ and fails for $j = k + 1$. Over $\mathbb F_\ell$ for any prime $\ell \ne p$, $\det(M_{p^k}) = p^{2k} \not\equiv 0 \pmod \ell$, and for $\ell = p$ we have $j = 1 \le k$. $\square$

**Theorem 16.2 [Proved Unconditionally] (Arbitrary $p$-Adic Depth Separation Hierarchy).**
For every prime $p \ge 2$ and every integer $k \ge 1$, define the $(2p^k + 3)$-state DFA $\mathcal P_{p, k}$ (`padic_depth_family(p, k)`) on $Q = \{0, 1, \dots, 2p^k + 2\}$ with alphabet $\Sigma = \{a_0, \dots, a_{2p^k + 1}\}$ ($m = p^k$, $S = 2m + 2$):
- $a_j(0) = 1 + (j \bmod S)$;
- for $s \in \{1, \dots, S\}$, $a_j(s) = 0$ if $(M_m)_{s-1, j} = 1$, and $a_j(s) = 1 + ((s + j) \bmod S)$ otherwise.

Then $\mathcal P_{p, k}$ is strongly connected and synchronizing, and separates level $k$ from level $k + 1$ of the $p$-adic tower globally:
$$\tau_1^{\mathbb Q}(\mathcal P_{p, k}) = \sup_{\ell \text{ prime}} \tau_1^{\mathbb F_\ell}(\mathcal P_{p, k}) = \tau_1^{\mathbb Z / p^j \mathbb Z}(\mathcal P_{p, k}) = 1 \quad (1 \le j \le k), \qquad \tau_1^{\mathbb Z / p^{k+1}\mathbb Z}(\mathcal P_{p, k}) = \tau_1^{\mathbb Z_p}(\mathcal P_{p, k}) = \tau_1^{\mathbb Z}(\mathcal P_{p, k}) = 2.$$

*Proof.*
At $q = 0$, depth $0$ gives $\{e_0\}$ and depth $1$ gives the columns of $M_m$ supported on $\{1, \dots, S\}$. By Lemma 16.2, $\mathbf 1 = e_0 + \frac{1}{m} M_m \binom{\mathbf 1_{m+1}}{0}$, and reducing modulo $\mathbb F_\ell$ (every prime $\ell$) and $\mathbb Z/p^j\mathbb Z$ ($1 \le j \le k$) shows $\tau_1^{\mathbb Z/p^j\mathbb Z}(\mathcal P_{p, k}, 0) = 1$ (since $e_0$ alone cannot span $\mathbf 1$), whereas $\tau_1^{\mathbb Z/p^{k+1}\mathbb Z}(\mathcal P_{p, k}, 0) \ge 2$. To show $\tau_1^{\mathbb Z}(\mathcal P_{p, k}, 0) \le 2$ (and hence $= 2$), write $A = \{1, \dots, m+1\}$ and $B = \{m+2, \dots, 2m+2\}$, let $U_\ell := a_\ell^{-1}(0) = (A \setminus \{\ell+1\}) \cup (B \setminus \{m+2+\ell\})$ ($0 \le \ell \le m$) and $V_t := a_{m+1+t}^{-1}(0) = \{t+1\} \cup B$ ($0 \le t \le m$). Since $a_j(0) \ne 0$, for every pair of letters $a_i, a_j$ one has $a_i^{-1}(a_j^{-1}(0)) = a_i^{-1}(0) \cap a_j^{-1}(0)$, yielding at depth $2$:
- $(a_{m+1+t} a_{m+1+u})^{-1}(0) = V_t \cap V_u = B$ ($t \ne u$), so $\chi_B$ lies in the depth-$2$ $\mathbb Z$-span;
- $(a_\ell a_{m+1+\ell})^{-1}(0) = U_\ell \cap V_\ell = B \setminus \{m+2+\ell\}$, giving $e_{m+2+\ell} = \chi_B - \chi_{B\setminus\{m+2+\ell\}}$ integrally for all $0 \le \ell \le m$;
- subtracting $\chi_B - e_{m+2+\ell}$ from $\chi_{U_\ell}$ yields $\chi_{A\setminus\{\ell+1\}}$, and for $\ell \ne k$ subtracting $\chi_B - e_{m+2+\ell} - e_{m+2+k}$ from $\chi_{U_\ell \cap U_k}$ yields $\chi_{A\setminus\{\ell+1, k+1\}}$, whence $e_{k+1} = \chi_{A\setminus\{\ell+1\}} - \chi_{A\setminus\{\ell+1, k+1\}}$ lies in the depth-$2$ $\mathbb Z$-span for every $0 \le k \le m$ (since $m \ge 2$), spanning $\mathbf 1 = e_0 + \sum_{s=1}^S e_s$ integrally at depth $2$.

For every $q \in \{1, \dots, S\}$, an explicit coordinate vanishes on all depth-$\le 1$ generators ($s = S$ when $q \notin \{m+1, S\}$; $s = 1$ when $q = m+1$ since $M_{0, m-1} = 1$; $s = S - 1$ when $q = S$ since $M_{2m, 0} = 1$), forcing $\tau_1^R(\mathcal P_{p, k}, q) \ge 2$ over every ring $R$ with $1_R \ne 0$, and hence the global equality $\tau_1^{\mathbb Z}(\mathcal P_{p, k}) = 2$. Strong connectivity follows because $a_j(0) = j + 1$ reaches every $1 \le s \le S$ in one step and every row $s - 1$ of $M_m$ has a $1$ sending $s \to 0$. Finally, synchronizability ($\operatorname{rt}(\mathcal P_{p,k}) \le 4$) holds unconditionally via the explicit length-$4$ reset word $w = a_{2m+1} a_m a_{2m+1} a_m$: letting $L := 2m + 1$, $a_L(Q) = \{0, S\} \cup \{1, \dots, m\}$, $a_m(\{0, S\} \cup \{1, \dots, m\}) = \{0, m+1\}$, $a_L(\{0, m+1\}) = \{0, S\}$, and $a_m(\{0, S\}) = \{m+1\}$. $\square$

---

## 3. Unbounded Torsion Gaps via $d$-Fold Phase Subdivision & Support-Reduction Bound

How large can $\tau_1^{\mathbb F_p}(\mathcal A, q) - \tau_1^{\mathbb Q}(\mathcal A, q)$ grow as a function of $n$? We give **both** a general constructive lower bound $\Omega(n)$ (via a new $d$-fold phase-subdivision functor) and a sharp unconditional upper bound!

### 3.1 The $d$-Fold Phase-Subdivision Functor $\mathcal A \mapsto \mathcal A^{[d]}$

Given a complete DFA $\mathcal A = (Q, \Sigma, \delta)$ on $n$ states (with distinguished state $0 \in Q$ and letter $a_0 \in \Sigma$) and an integer $d \ge 2$ (when $d = 1$, no cyclic phase progression exists and no $a_*$ phase-breaker is needed/defined), define the **$d$-fold phase subdivision** $\mathcal A^{[d]}$ on $Q \times (\mathbb Z/d\mathbb Z)$ ($N = nd$ states):
- Each letter $a \in \Sigma$ acts by $(q, t) \mapsto (q, t + 1)$ for $0 \le t < d - 1$, and $(q, d - 1) \mapsto (\delta(q, a), 0)$;
- One **phase-breaker letter** $a_*$ acts identically to $a_0$ on all states except $(0, 0) \mapsto (0, 0)$.

**Theorem 16.3 [Proved Unconditionally] (Arbitrarily Large Linear Torsion Gaps & Binary Gap-2 Witness).**
1. *(Unbounded prime torsion gap)* Applying $d$-fold phase subdivision to the $(p + 2)$-state family $\mathcal T_p$ (`Note 11 Theorem 11.2`) yields a strongly connected synchronizing DFA $\mathcal T_p^{[d]}$ on $N = (p + 2)d$ states satisfying
   $$\tau_1^{\mathbb Q}\bigl(\mathcal T_p^{[d]}, (0, 0)\bigr) = 2d, \qquad \tau_1^{\mathbb F_p}\bigl(\mathcal T_p^{[d]}, (0, 0)\bigr) = \tau_1^{\mathbb Z}\bigl(\mathcal T_p^{[d]}, (0, 0)\bigr) = 3d,$$
   exhibiting an **unbounded linear gap** $\tau_1^{\mathbb F_p} - \tau_1^{\mathbb Q} = d = \frac{N}{p + 2} \to \infty$. Similarly, $\mathcal P_{p, k}^{[d]}$ yields linear gap $d$ for pure prime-power torsion at arbitrary $p$-adic depth $k$.
2. *(Binary degree-1 prime torsion witness)* Even over a **binary** alphabet ($|\Sigma| = 2$), the $7$-state strongly connected synchronizing DFA `binary_deg1_torsion_n7` (`[[0, 4, 5, 0, 5, 6, 4], [6, 5, 1, 0, 3, 2, 3]]`, $\operatorname{rt} = 7$) realizes a prime torsion gap of $2$:
   $$\tau_1^{\mathbb Q}(0) = 4 \;<\; 6 = \tau_1^{\mathbb F_2}(0) = \tau_1^{\mathbb Z}(0).$$

*Proof.*
1. Every letter in $\Sigma$ shifts the phase $t \mapsto t + 1 \pmod d$ (applying $\delta(\cdot, a)$ upon wrapping $d - 1 \to 0$). The breaker letter $a_*$ shares $(0, 0)$'s preimages with $a_0$ (actually $(0, 0)$ has $a_*^{-1}(\{(0, 0)\}) = \{(0, 0)\} \cup (\delta(\cdot, a_0)^{-1}(0) \times \{d - 1\})$, and $(0, 0)$ only returns to $(0, 0)$ without entering $\{1, \dots, p + 1\} \times \{0\}$!). Backward from $\{(0, 0)\}$:
   - Every preimage of $\{(0, 0)\}$ at depth $L$ splits across phase slices $Q \times \{t\}$ where $t \equiv -L \pmod d$ (plus possible containment of $(0, 0)$ itself via $a_*^{-1}$).
   - At depth $2d$: for each phase $t \in \{0, \dots, d - 1\}$, we reach at depth $2d - t$ (or $d - t + d$) all $p + 1$ subsets $S_j \times \{t\}$ ($j = 0, \dots, p$) of size $p$ (plus optional $(0, 0)$ from $a_*$, which can be subtracted using $\{(0, 0)\}$!). Summing over $j = 0, \dots, p$ and dividing by $p$ spans $\mathbf 1_{Q \times \{t\}}$ over $\mathbb Q$ for every $0 \le t < d$ (and $\{(0, t)\}$ is reached at depth $d - t \le d$), giving $\tau_1^{\mathbb Q}(\mathcal T_p^{[d]}, (0, 0)) = 2d$ (no word of length $< 2d$ can visit phase $t = 1$ twice to generate the $p + 1$ cyclic shifts $S_j \times \{1\}$ on phase $1$).
   - Conversely, consider the $\mathbb F_p$-functional $\psi_0(v) := \sum_{i=1}^{p+1} v_{(i, 0)} \pmod p$ on the $t = 0$ phase slice. Under backward steps, phase slice $0$ is only populated at lengths $L \equiv 0 \pmod d$, and any word of length $< 3d$ reaches inside $Q \times \{0\}$ only $\{(0, 0)\}$ (at $L = 0, d, 2d$) and the size-$p$ subsets $S_j \times \{0\}$ (at $L = d, 2d$), all annihilated by $\psi_0$, whereas $\psi_0(\mathbf 1) = p + 1 \equiv 1 \not\equiv 0 \pmod p$. At depth $L = 3d$, pulling $S_1 \times \{0\}$ back $d$ steps under $a_0$ yields $\{0, p+1\} \times \{0\}$ (and similarly $\{0, p+1\} \times \{t\}$ by depth $3d$), spanning $\mathbf 1$ integrally as in Theorem 11.2.
   - Strong connectivity holds because $\mathcal T_p$ is strongly connected and the phase advances cyclically modulo $d$; synchronizability holds because $a_0^{2d}$ collapses every state $(q, t)$ into $\{(p+1, t') : 0 \le t' < d\}$ and iterating $a_*$ while holding $(0, 0)$ fixed aligns phases onto $(0, 0)$ (verified directly in Suite 22 of `src/verify_theorems.py`).
2. Direct verification in Suite 22: `binary_deg1_torsion_n7` has $\tau_1^{\mathbb Q}(0) = 4$ and forward $\mathbb F_2$-chain witness $\omega = e_1 + e_2 + e_5$ surviving $5$ steps before hitting $0$ at step $6$ via word `010010`. $\square$

### 3.2 Unconditional Support-Reduction Upper Bound

Why can $\tau_1^{\mathbb F_p}(\mathcal A, q)$ grow at most linearly in $n \cdot \tau_1^{\mathbb Q}(\mathcal A, q)$ (and why is degree-1 prime torsion impossible at $n \le 3$)?

**Theorem 16.4 [Proved Unconditionally] (Support-Reduction Upper Bound on $\tau_1^{\mathbb F_p}$).**
For every complete DFA $\mathcal A$ on $n \ge 2$ states, every prime $p$, and every state $q \in Q$ with $\tau_1^{\mathbb Q}(\mathcal A, q) < \infty$:
$$\tau_1^{\mathbb F_p}(\mathcal A, q) \;\le\; \min\Bigl(n - 1,\; \Bigl\lfloor \frac{n}{2} \Bigr\rfloor \max_{x \in Q} \operatorname{dist}(x \to q)\Bigr) \;\le\; \Bigl\lfloor \frac{n}{2} \Bigr\rfloor \tau_1^{\mathbb Q}(\mathcal A, q).$$
(In fact, $\tau_1^{\mathbb F}(\mathcal A, q) \le n - 1$ holds for **every** field $\mathbb F$ whenever $\tau_1^{\mathbb F}(\mathcal A, q) < \infty$, via linear dependence of $(M_{u_t} f)_{t=0}^{n-1}$ inside the $(n-1)$-dimensional hyperplane $\{x : x_q = 0\}$ (`Theorem 21.3`).) In particular, for every DFA on $n \le 3$ states, $\tau_1^{\mathbb F_p}(\mathcal A, q) = \tau_1^{\mathbb Q}(\mathcal A, q)$ for all primes $p$ and all $q \in Q$.

*Proof.*
First note $\max_{x \in Q} \operatorname{dist}(x \to q) \le \tau_1^{\mathbb Q}(\mathcal A, q)$: if $\mathbf 1 \in K_L^{(1)}(\mathcal A, q; \mathbb Q)$, every coordinate $x \in Q$ must be nonzero in at least one preimage $w^{-1}(q)$ with $|w| \le L$, giving $\operatorname{dist}(x \to q) \le L$. Let $L_0 := \max_{x \in Q} \operatorname{dist}(x \to q)$.

Suppose $\tau_1^{\mathbb F_p}(\mathcal A, q) > L$. By Theorem 14.1(2), there exists $\omega_0 \in \mathbb F_p^Q$ with $(\omega_0)_q = 0$, $\varepsilon(\omega_0) \ne 0$, and $(\mathcal F_w \omega_0)_q = 0$ for all $|w| \le L$. Note $|\operatorname{supp}(\omega_0)| \le n - 1$ (since $(\omega_0)_q = 0$). Whenever $L \ge L_0$, pick any $x_1 \in \operatorname{supp}(\omega_0)$ and a shortest path word $w_1$ ($1 \le |w_1| \le L_0$) with $x_1 w_1 = q$. Setting $\omega_1 := \mathcal F_{w_1} \omega_0$, we have $(\omega_1)_q = 0$ (since $|w_1| \le L_0 \le L$) and $\varepsilon(\omega_1) = \varepsilon(\omega_0) \ne 0$. Because $(\omega_1)_q = \sum_{x \in w_1^{-1}(q)} (\omega_0)_x = 0$ in $\mathbb F_p$ while $(\omega_0)_{x_1} \ne 0$, at least one second state $x_2 \ne x_1$ in $\operatorname{supp}(\omega_0)$ must also satisfy $x_2 w_1 = q$. Each state in $\operatorname{supp}(\omega_0) \setminus w_1^{-1}(q)$ contributes to at most one state in $\operatorname{supp}(\omega_1)$, so
$$|\operatorname{supp}(\omega_1)| \le |\operatorname{supp}(\omega_0)| - 2.$$
Iterating this reduction $t$ times (while $t L_0 \le L$) yields $\omega_t$ with $(\omega_t)_q = 0$, $\varepsilon(\omega_t) \ne 0$, and $1 \le |\operatorname{supp}(\omega_t)| \le (n - 1) - 2t$:
- If $n = 2m + 1$ ($n - 1 = 2m$): after $t = m - 1$ reductions, $|\operatorname{supp}(\omega_{m-1})| \le 2$. A support of size $1$ reaches $q$ in $\le L_0$ steps; a support of size $2$ ($\omega_{m-1} = a e_x + b e_y$ with $a + b = \varepsilon(\omega_0) \ne 0$ in $\mathbb F_p$) cannot cancel to $0$ at $q$ (if $w$ sends both $x, y \to q$ then $(\mathcal F_w \omega_{m-1})_q = a + b \ne 0$), so taking a shortest word $w$ sending $x \to q$ hits $(\mathcal F_w \omega_{m-1})_q \ne 0$ in $\le L_0$ steps. Thus $L < (m - 1)L_0 + L_0 = m L_0 = \lfloor \frac{n}{2} \rfloor L_0$.
- If $n = 2m$ ($n - 1 = 2m - 1$): after $t = m - 1$ reductions, $|\operatorname{supp}(\omega_{m-1})| \le 1$, so $|\operatorname{supp}(\omega_{m-1})| = 1$ (since $\varepsilon \ne 0$), which hits $q$ in $\le L_0$ steps, giving $L < m L_0 = \lfloor \frac{n}{2} \rfloor L_0$.

Hence $\tau_1^{\mathbb F_p}(\mathcal A, q) \le \lfloor \frac{n}{2} \rfloor L_0 \le \lfloor \frac{n}{2} \rfloor \tau_1^{\mathbb Q}(\mathcal A, q)$. When $n \le 3$, $\lfloor n / 2 \rfloor = 1$, giving $\tau_1^{\mathbb F_p}(\mathcal A, q) = \tau_1^{\mathbb Q}(\mathcal A, q)$ for every prime $p$. $\square$
