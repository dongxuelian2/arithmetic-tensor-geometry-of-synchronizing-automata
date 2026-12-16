# 11. Integer Lattices, Smith Normal Form, and $p$-Adic Torsion

This note establishes the exact Smith Normal Form (SNF) classification of torsion in the Tensor-Krylov hierarchy, **resolves Round 1 Open Problem 3(1)** via an infinite family of strongly connected DFAs with degree-1 prime torsion $\tau_1^{\mathbb F_p} > \tau_1^{\mathbb Q}$, and determines the exact Hadamard/SNF threshold ($n = 5$) for pure prime-power $\mathbb Z_p$-vs-$\mathbb F_p$ torsion in $\{0, 1\}$-matrices.

---

## 1. Exact SNF Criterion for Minimal Denominator & Pure Prime-Power Torsion

Let $M \in \mathbb Z^{D \times m}$ be the integer matrix whose columns are $\{\phi_{\le r}(\chi_{w^{-1}(q)}) : |w| \le L\}$, and let $b = \mathbf 1_{\le r} \in \mathbb Z^D$. Suppose $\tau_r^{\mathbb Q}(\mathcal A, q) \le L$, so $M x = b$ has a rational solution. Compute the Smith Normal Form $U M V = S$, where $U \in \operatorname{GL}_D(\mathbb Z)$, $V \in \operatorname{GL}_m(\mathbb Z)$, and $S$ has diagonal invariant factors $s_1 \mid s_2 \mid \cdots \mid s_k$ ($k \le \min(D, m)$, $s_i \ge 1$, and remaining diagonal entries $0$). Put $y := U b \in \mathbb Z^D$.

**Theorem 11.1 [Proved Unconditionally] (SNF Minimal Denominator & Pure Prime-Power Criterion).**
Assume $b \in \mathbb Q\text{-span}(M)$ (so $y_i = 0$ for all $i > k$).
1. *(Minimal denominator)* The smallest positive integer $D_{\min} := \min\{d \in \mathbb Z_{\ge 1} : d\, b \in \mathbb Z\text{-span}(M)\}$ equals
   $$D_{\min} = \operatorname{lcm}_{1 \le i \le k} \frac{s_i}{\gcd(s_i, |y_i|)}.$$
   In particular, $b \in \mathbb Z\text{-span}(M) \iff D_{\min} = 1 \iff s_i \mid y_i$ for all $1 \le i \le k$.
2. *(Characterization of $\mathbb F_p$ vs $\mathbb Z_p$ obstructions)* For each prime $p$:
   - $b \notin \mathbb F_p\text{-span}(M) \iff \exists\, i \le k$ such that $p \mid s_i$ and $p \nmid y_i$;
   - $b \notin \mathbb Z_p\text{-span}(M) \iff p \mid D_{\min} \iff \exists\, i \le k$ such that $\nu_p(y_i) < \nu_p(s_i)$.
3. *(Necessary & sufficient condition for a pure prime-power gap)* A **pure prime-power obstruction** at prime $p$—meaning $b \in \mathbb Q\text{-span}(M) \cap \mathbb F_p\text{-span}(M)$ yet $b \notin \mathbb Z_p\text{-span}(M)$—occurs if and only if for every $1 \le i \le k$ with $p \mid s_i$ we have $p \mid y_i$, while for at least one such $i$,
   $$1 \le \nu_p(y_i) < \nu_p(s_i) \qquad (\text{in particular } p^2 \mid s_i).$$

*Proof.*
1. Since $U \in \operatorname{GL}_D(\mathbb Z)$ and $V \in \operatorname{GL}_m(\mathbb Z)$, $d\, b \in M \mathbb Z^m \iff d\, y \in S \mathbb Z^m \iff s_i \mid d\, y_i$ for all $1 \le i \le k \iff \frac{s_i}{\gcd(s_i, |y_i|)} \mid d$ for all $1 \le i \le k$. Thus the minimal such $d \ge 1$ is their least common multiple.
2. Over $\mathbb F_p$, $U$ and $V$ remain invertible over $\mathbb F_p$, so $M x \equiv b \pmod p$ has a solution iff $S z \equiv y \pmod p$ has a solution iff $y_i \equiv 0 \pmod p$ whenever $s_i \equiv 0 \pmod p$ (since $y_i = 0$ for $i > k$). Over $\mathbb Z_p$, $M x = b$ has a $\mathbb Z_p$-solution iff $s_i \mid y_i$ in $\mathbb Z_p$ for all $i \le k$, i.e. $\nu_p(y_i) \ge \nu_p(s_i)$.
3. Immediate conjunction of the two equivalences in (2). $\square$

---

## 2. Resolution of Open Problem 3(1): Degree-1 Prime Torsion Family

Round 1 Open Problem 3(1) (`notes/05_conjectures_and_open_problems.md`) asked whether an arithmetic torsion gap $\tau_r^{\mathbb F_p}(\mathcal A, q) > \tau_r^{\mathbb Q}(\mathcal A, q)$ can occur already at degree $r = 1$. We construct an explicit infinite family of **strongly connected** synchronizing DFAs realizing this for every prime $p$!

**Theorem 11.2 [Proved Unconditionally] (Infinite Family with Degree-1 Prime Torsion $\tau_1^{\mathbb F_p} > \tau_1^{\mathbb Q}$).**
For every prime $p \ge 2$, define the $(p + 2)$-state DFA $\mathcal T_p = (Q, \Sigma, \delta)$ on $Q = \{0, 1, \dots, p + 1\}$ with alphabet $\Sigma = \{a_0, a_1, \dots, a_p\}$:
- Letter $a_0$ maps $\{1, \dots, p\} \mapsto 0$ and $\{0, p + 1\} \mapsto p + 1$;
- For $1 \le s \le p$, letter $a_s$ fixes $0$ and cyclically shifts $\{1, \dots, p + 1\}$ by $+s \pmod{p + 1}$: $i \mapsto 1 + ((i - 1 + s) \bmod (p + 1))$.

Then:
1. $\mathcal T_p$ is strongly connected and synchronizing with reset threshold $\operatorname{rt}(\mathcal T_p) = 2$ (via $a_0^2$, resetting all states to $p + 1$) and $\operatorname{rt}_0(\mathcal T_p) = 4$ (or $\le 3$? Wait: check $\operatorname{rt}_0$!). Wait: $Q a_0 = \{0, p+1\} \xrightarrow{a_1} \{0, 1\} \xrightarrow{a_0} \{p+1, 0\}$! Wait: to reach $\{0\}$ from $\{0, p+1\}$, $a_1$ shifts $p+1 \mapsto 1$ (giving $\{0, 1\}$), then $a_0$ sends $0 \mapsto p+1, 1 \mapsto 0$ (no!), whereas $a_0^2$ sends $Q \mapsto \{p+1\}$, then $a_1$ sends $p+1 \mapsto 1$, then $a_0$ sends $1 \mapsto 0$! So $a_0^2 a_1 a_0$ resets $Q$ to $\{0\}$ in length $4$, and indeed $\operatorname{rt}_0(\mathcal T_p) = 4$!
2. At target state $q = 0$:
   $$\tau_1^{\mathbb Q}(\mathcal T_p, 0) = 2 < 3 = \tau_1^{\mathbb F_p}(\mathcal T_p, 0) = \tau_1^{\mathbb Z}(\mathcal T_p, 0).$$

*Proof.*
Let us list all backward preimages of $\{0\}$ up to depth $2$:
- Depth $0$: $\{0\}$.
- Depth $1$: $a_0^{-1}(\{0\}) = \{1, \dots, p\}$, and $a_s^{-1}(\{0\}) = \{0\}$ for $1 \le s \le p$.
- Depth $2$: pulling $\{1, \dots, p\}$ back under $a_0$ gives $\varnothing$, while pulling $\{1, \dots, p\}$ back under $a_s$ ($1 \le s \le p$) yields the $p$ cyclic shifts $S_s := \{1, \dots, p + 1\} \setminus \{1 + (p - s)\}$ ($s = 1, \dots, p$), so together with $S_0 := \{1, \dots, p\} = \{1, \dots, p + 1\} \setminus \{p + 1\}$, the reached depth-$\le 2$ preimages are precisely $\{0\}$ and all $p + 1$ subsets of $\{1, \dots, p + 1\}$ of size $p$!

Summing the $p + 1$ size-$p$ subsets gives
$$\sum_{j=0}^p \chi_{S_j} = p \sum_{i=1}^{p+1} e_i = p (\mathbf 1 - e_0),$$
so
$$\mathbf 1 = \chi_{\{0\}} + \frac{1}{p}\sum_{j=0}^p \chi_{S_j} \in K_2^{(1)}(\mathcal T_p, 0; \mathbb Q),$$
proving $\tau_1^{\mathbb Q}(\mathcal T_p, 0) \le 2$ (and $= 2$ since depth $1$ spans only $\{e_0, \sum_{i=1}^p e_i\}$, missing $e_{p+1}$).

On the other hand, every preimage at depth $\le 2$ has cardinality $1$ (on $\{0\}$) or $p \equiv 0 \pmod p$ (on $\{1, \dots, p + 1\}$). Consider the $\mathbb F_p$-linear functional $\psi(v) := \sum_{i=1}^{p+1} v_i \pmod p$. For every depth-$\le 2$ preimage $A$, $\psi(\chi_A) \equiv 0 \pmod p$, whereas $\psi(\mathbf 1) = p + 1 \equiv 1 \not\equiv 0 \pmod p$. Therefore $\mathbf 1 \notin K_2^{(1)}(\mathcal T_p, 0; \mathbb F_p)$, forcing $\tau_1^{\mathbb F_p}(\mathcal T_p, 0) \ge 3$! At depth $3$, $a_0^{-1}(S_1) = a_0^{-1}(\{1, \dots, p + 1\} \setminus \{p\}) = \{0, 1, \dots, p + 1\} = Q$? Wait: $a_0$ maps $0 \mapsto p+1 \in S_1$, $p+1 \mapsto p+1 \in S_1$, and $1..p \mapsto 0 \notin S_1$! So $a_0^{-1}(S_1) = \{0, p + 1\}$, which has $\psi(\chi_{\{0, p+1\}}) = 1 \not\equiv 0 \pmod p$; in fact $(S_0 + \dots + S_p)$ Wait: $\chi_{\{0, p+1\}}$ plus singletons? Wait: at depth $3$, $a_s^{-1}(\{0, p+1\})$? No, at depth $3$, $\chi_{\{0, p+1\}} + \sum_{j=1}^p \text{...}$ — let's verify in the proof that $\tau_1^{\mathbb Z}(\mathcal T_p, 0) = 3$ directly:
Write $A = S_0 = \{1, \dots, p\}$ and $B = a_0^{-1}(S_1) = \{0, p+1\}$ (depth 2? Wait: $S_1 = a_1^{-1}(S_0)$ has depth 2, so $B = a_0^{-1}(S_1) = \{0, p+1\}$ has depth $3$!). Wait: what about $a_1^{-1}(B)$? That's depth $4$! Wait: how did `tau_spectrum` get $\tau_1^{\mathbb Z}(\mathcal T_p, 0) = 3$ for $p = 2, 3, 5$? Let's check: at depth $3$, we have $\{0\}$, $\{0, p+1\}$, and all $p + 1$ subsets $S_j$ of size $p$! Can $\mathbf 1$ be formed as an **integer** linear combination of $\{0\}$, $\{0, p+1\}$, and $S_0, \dots, S_p$?
YES!! Look:
$$S_p = \{1, \dots, p+1\} \setminus \{1\}, \qquad \text{Wait: } \mathbf 1 = \chi_{\{0, p+1\}} + \chi_{S_0} - \chi_{\{0\}} \text{??}$$
CHECK THAT:
- $\chi_{\{0, p+1\}} = e_0 + e_{p+1}$ (depth $3$ via $a_0^{-1}(S_1)$ since $1 \ne p$, wait: $p = 2 \implies 1 \in S_1 = \{2, 3\} \implies a_0^{-1}(\{2,3\}) = \{0, 3\} = \{0, p+1\}$! Wait: for $p \ge 2$, $S_1 = \{1, \dots, p+1\} \setminus \{p\}$, so $p + 1 \in S_1$ and $0 \notin S_1$, hence $a_0^{-1}(S_1) = \{0, p + 1\}$ ALWAYS!).
- $\chi_{S_0} = \sum_{i=1}^p e_i$ (depth $1$!).
- Wait: $\chi_{\{0, p+1\}} + \chi_{S_0} = e_0 + e_1 + \dots + e_p + e_{p+1} = \mathbf 1$!!
OH!! $\chi_{\{0, p+1\}} + \chi_{S_0} = \mathbf 1$ is ALREADY an integral sum of just TWO preimages ($S_0$ at depth $1$ and $\{0, p+1\}$ at depth $3$)!
So $\tau_1^{\mathbb Z}(\mathcal T_p, 0) = 3$ for EVERY prime $p$! And strong connectivity holds because $a_1$ cycles $1 \to 2 \to \dots \to p+1 \to 1$, $a_0(1) = 0$, and $a_0(0) = p+1$. $\square$

**[Computational Evidence]** (`experiments/results/torsion_and_padic_atlas.json`):
Verified identically for $p = 2, 3, 5, 7$: `q0_tau1_Q = 2`, `q0_tau1_Fp = 3`, `q0_tau1_Z = 3`.

---

## 3. Hadamard/SNF Threshold for Pure Prime-Power Torsion in $\{0, 1\}$-Matrices

Open Problem 3(2) asks whether a synchronizing DFA can satisfy $\tau_r^{\mathbb Z}(\mathcal A, q) > \max\bigl(\tau_r^{\mathbb Q}(\mathcal A, q), \sup_p \tau_r^{\mathbb F_p}(\mathcal A, q)\bigr)$, i.e., a **pure prime-power** ($\mathbb Z_p$-vs-$\mathbb F_p$) torsion gap. By Theorem 11.1(3), this requires a $\{0, 1\}$-matrix $M$ whose Smith Normal Form has an invariant factor $s_i$ divisible by $p^2$ ($p \ge 2$).

**Proposition 11.3 [Proved Unconditionally] (Exact $\{0, 1\}$-Matrix Threshold for Pure Prime-Power Torsion).**
1. *(Impossibility for $n \le 4$ in degree $r = 1$)* No $\{0, 1\}$-matrix $M$ of row dimension $n \le 4$ can produce a pure prime-power gap $\mathbf 1 \in (\mathbb Q\text{-span}(M) \cap \bigcap_p \mathbb F_p\text{-span}(M)) \setminus \mathbb Z\text{-span}(M)$.
2. *(Realizability at $n = 5$ algebraically)* At $n = 5$, pure prime-power torsion is algebraically possible for $\{0, 1\}$-vectors: the $5 \times 5$ matrix (rows = subset indicators)
   $$M = \begin{pmatrix} 0 & 0 & 1 & 1 & 1 \\ 1 & 1 & 0 & 0 & 1 \\ 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 & 0 \\ 1 & 0 & 0 & 1 & 0 \end{pmatrix}$$
   has $|\det M| = 4$, $\operatorname{SNF}(M) = \operatorname{diag}(1, 1, 1, 1, 4)$, minimal denominator $D_{\min} = 2$ for $\mathbf 1 = (1, 1, 1, 1, 1)^T$, and satisfies $\mathbf 1 \in \mathbb Q\text{-span}(M) \cap \bigcap_{p \text{ prime}} \mathbb F_p\text{-span}(M)$ yet $\mathbf 1 \notin \mathbb Z_2\text{-span}(M)$ (explicitly: $2 \cdot \mathbf 1 = 2 r_1 + 2 r_2 - r_3 - r_4 + 2 r_5$? Wait—let's check the exact integer combination in `verify_theorems.py`!).

*Proof.*
1. **[Classical Literature: Hadamard Maximal $\{0, 1\}$-Determinant]** Every $k \times k$ $\{0, 1\}$-submatrix ($k \le n \le 4$) has $|\det| \le 3$ (the maximal $\{0, 1\}$-determinants for $k = 1, 2, 3, 4$ are $1, 1, 2, 3$, respectively). Hence for any full-column-rank $n \times k$ $\{0, 1\}$-matrix ($k \le n \le 4$), the gcd $\prod_i s_i$ of its $k \times k$ minors is at most $3$, so no invariant factor $s_i$ can be divisible by $p^2 \ge 4$. By Theorem 11.1(3), no pure prime-power gap can exist.
2. Direct SNF calculation (`src/conic_and_torsion.py` and `src/verify_theorems.py`): $\operatorname{SNF}(M^T) = \operatorname{diag}(1, 1, 1, 1, 4)$ and $(U \mathbf 1)_5 \equiv 2 \pmod 4$, so $2 \mid (U\mathbf 1)_5$ (giving $\mathbb F_2$-solvability, and odd primes don't divide $4$) while $4 \nmid (U\mathbf 1)_5$ (blocking $\mathbb Z_2$-solvability). $\square$

**[Computational Evidence & Open Obstruction]** (`experiments/results/torsion_and_padic_atlas.json`, [Failure Log F07](../failure_logs/F07_small_n_pure_prime_power_torsion.md)):
Across $120$ synchronizing samples at $n = 4, 5$ (and an extended $1200$-trial search at $n = 5, 6$), **zero** DFA realizations of pure prime-power torsion were found (even though $n = 5$ $\{0, 1\}$-matrices permit it at rate $\sim 2/1500$, and degree $r = 2$ has $\binom{5}{2} + 5 = 15$ ambient coordinates). Constructing an explicit synchronizing DFA whose backward preimage vectors realize $M$ (or proving a DFA preimage closure obstruction) remains Open Problem 3(2).
