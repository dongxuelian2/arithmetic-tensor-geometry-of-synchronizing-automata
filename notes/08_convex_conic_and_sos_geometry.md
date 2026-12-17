# 08. Convex, Conic, and Lagrange Size-Spectrum Geometry

In Note 05 (Problem 2), we observed that passing from linear spans $K_L^{(r)}$ to **nonnegative cones** $K_L^{(r), +}$ and **convex polytopes** eliminates signed cancellations that caused $\tau_2^{\mathbb Q}(\mathcal C_n, 0) = \binom{n}{2} < (n - 1)^2$. This note develops that convex-geometric framework, connects it by LP duality to the two-sided clique polytopes of `cerny-direct-attack`, proves a universal Lagrange size-spectrum escape theorem, and establishes the exact $\ell_2$-margin trajectory of $\mathcal C_n$.

---

## 1. Preimage Polytopes, Conic Obstruction, and Dual Clique Polytopes

For a complete DFA $\mathcal A$, target state $q \in Q$, and depth $L \ge 0$, define the **backward preimage polytope** and **degree-$r$ conic hull**:
$$\Pi_L(\mathcal A, q) := \operatorname{conv}\bigl\{ \chi_{w^{-1}(q)} : |w| \le L \bigr\} \subset [0, 1]^n, \qquad K_L^{(r), +}(\mathcal A, q) := \operatorname{cone}\bigl\{ \chi_{w^{-1}(q)}^{\otimes r} : |w| \le L \bigr\} \subset \mathbb R_{\ge 0}^{n^r}.$$
Define the **conic hitting time** $\tau_r^+(\mathcal A, q) := \inf\{L \ge 0 : \mathbf 1^{\otimes r} \in K_L^{(r), +}(\mathcal A, q)\}$.

**Theorem 8.1 [Proved Unconditionally] (Exact Conic Obstruction & LP Polar Duality).**
Let $\mathcal A$ be a synchronizing DFA on $n \ge 2$ states and $q \in Q$ with $\operatorname{rt}_q(\mathcal A) < \infty$.
1. *(Exact conic characterization at $r \ge 2$)* For every $r \ge 2$, $\tau_r^+(\mathcal A, q) = \operatorname{rt}_q(\mathcal A)$ (whereas at $r = 1$, $\mathbf 1 \in \Pi_{n-1}(\mathcal C_n, 0)$ already at $L = n - 1$). More precisely, for every $L < \operatorname{rt}_q(\mathcal A)$, the quadratic functional $\Phi_{n-1}(X) = \langle J_n - (n - 1)I_n, X \rangle$ strictly separates $\mathbf 1^{\otimes 2}$ from $K_L^{(2), +}(\mathcal A, q)$:
   $$\Phi_{n-1}(\chi_A^{\otimes 2}) = |A|\bigl(|A| - (n - 1)\bigr) \le 0 \quad \forall |A| \le n - 1, \qquad \Phi_{n-1}(\mathbf 1^{\otimes 2}) = n > 0.$$
2. *(LP polar duality with `cerny-direct-attack` clique polytopes)* On $\mathcal P_h = \{x \in \mathbb R_{\ge 0}^n : x(C) \le 1\ \forall \text{clique } C \subseteq P_h\}$ (`PROOF.md#problem4-fractional-clique`), a set $S$ is $h$-safe iff $\chi_S \in \mathcal P_h$. By LP duality, the maximum weight $\beta_h = \max\{\mathbf 1^T x : x \in \mathcal P_h\}$ equals the **fractional clique-cover number** $\min\{\sum_C y_C : y \ge 0,\ \sum_{C \ni i} y_C \ge 1\ \forall i \in Q\}$, and lifting $\mathcal P_h$ to the homogenized cone $\widehat{\mathcal C}_h := \operatorname{cone}\{(x, 1) \in \mathbb R_{\ge 0}^{n+1} : x \in \mathcal P_h\}$ places all homogenized clique inequalities $x_0 - x(C) \ge 0$ (corresponding to $1 - x(C) \ge 0$) inside the dual cone $\widehat{\mathcal C}_h^*$.

*Proof.*
1. If $L < \operatorname{rt}_q(\mathcal A)$, every nonempty preimage $A = w^{-1}(q)$ with $|w| \le L$ satisfies $1 \le |A| \le n - 1$, so $\Phi_{n-1}(\chi_A^{\otimes 2}) \le 0$. By linearity, every conic combination $\sum_j c_j \chi_{A_j}^{\otimes 2} \in K_L^{(2), +}$ ($c_j \ge 0$) has $\Phi_{n-1} \le 0$, whereas $\Phi_{n-1}(\mathbf 1^{\otimes 2}) = n^2 - (n - 1)n = n > 0$. The same applies to $r \ge 2$ via projection onto the first two tensor legs, and conversely at $L = \operatorname{rt}_q(\mathcal A)$, $\chi_Q^{\otimes r} = \mathbf 1^{\otimes r} \in K_L^{(r), +}$.
2. Standard strong LP duality for packing cliques vs. fractional clique covers in the vertex-clique incidence matrix of $P_h$. $\square$

---

## 2. Lagrange Size-Spectrum Escape Polynomials

While Theorem 8.1 shows that a *single* quadratic functional $\Phi_{n-1}$ separates $\mathbf 1^{\otimes 2}$ from all subsets of size $\le n - 1$ over $\mathbb R_{\ge 0}$, over $\mathbb Q$ (without nonnegativity!) one can only forbid $r$ sizes using a degree-$r$ polynomial—which yields a general **size-spectrum escape theorem** unifying Theorem 3.5(3) and degree-1 Pin–Frankl bounds!

Let $\mathcal S = \{k_1, \dots, k_r\} \subset \{0, 1, \dots, n - 1\}$ be any set of $r$ forbidden subset cardinalities ($1 \le r \le n$). Define the univariate **Lagrange size-escape polynomial**
$$P_{\mathcal S}(t) := \prod_{k \in \mathcal S} (t - k) = \sum_{j=0}^r c_j t^j.$$

**Theorem 8.2 [Proved Unconditionally] (Lagrange Size-Spectrum Representation on $\mathcal I_{\le r}(Q; \mathbb Q)$).**
Using the Stirling numbers of the second kind $\left\{\begin{matrix} j \\ s \end{matrix}\right\}$, define the rational weights
$$w_s(\mathcal S) := \sum_{j=s}^r c_j\, s!\, \genfrac\{\}{0pt}{}{j}{s} \qquad (1 \le s \le r),$$
and the linear functional $\widetilde P_{\mathcal S} \in \mathcal I_{\le r}(Q; \mathbb Q)^*$ given on $v \in \mathcal I_{\le r}(Q; \mathbb Q)$ by $\widetilde P_{\mathcal S}(v) = \sum_{s=1}^r w_s(\mathcal S) \sum_{|T| = s} v_T$. Then for every subset $A \subseteq Q$:
$$\widetilde P_{\mathcal S}\bigl(\phi_{\le r}(\chi_A)\bigr) + c_0 = P_{\mathcal S}(|A|) = \prod_{k \in \mathcal S} (|A| - k).$$
In particular, whenever $0 \in \mathcal S$ (so $c_0 = 0$), $\widetilde P_{\mathcal S}$ is a **purely linear functional** on $\mathcal I_{\le r}(Q; \mathbb Q)$ annihilating every subset of cardinality in $\mathcal S \setminus \{0\}$ and taking the nonzero value $\prod_{k \in \mathcal S}(n - k) \ne 0$ at $A = Q$.

*Proof.*
For any $j \ge 1$ and $m = |A|$, the classical identity $m^j = \sum_{s=1}^{\min(j, m)} s! \left\{\begin{matrix} j \\ s \end{matrix}\right\} \binom{m}{s}$ (since $\binom{m}{s} = 0$ for $s > m$) expresses $|A|^j$ as a linear combination of $\binom{|A|}{s} = \sum_{|T| = s} \phi_{\le r}(\chi_A)_T$ for $1 \le s \le j \le r$. Substituting $m^j$ into $P_{\mathcal S}(m) = c_0 + \sum_{j=1}^r c_j m^j$ and swapping sums yields $\widetilde P_{\mathcal S}(\phi_{\le r}(\chi_A)) + c_0 = P_{\mathcal S}(|A|)$. When $0 \in \mathcal S$, $c_0 = P_{\mathcal S}(0) = 0$. $\square$

**Corollary 8.3 [Proved Unconditionally] (Universal Size-Spectrum Escape Bound).**
Let $\mathcal A$ be a complete DFA on $n$ states, $S \subsetneq Q$ a nonempty subset, and $\mathcal S \subset \{0, 1, \dots, n - 1\}$ a set of $r \ge 2$ forbidden sizes containing $0$ and $|S|$ (for instance $\mathcal S = \{0, |S|\}$ at $r = 2$, recovering Theorem 3.5(3) via $\widetilde P_{\{0, k\}} = \widetilde\Phi_k$, or any $r - 2$ additional intermediate sizes $\{0, |S|, k_1, \dots, k_{r-2}\}$). If *some* word $u \in \Sigma^*$ produces a preimage size $|u^{-1}(S)| \notin \mathcal S$ (in particular, if $\mathcal A$ is synchronizing and $S$ meets the unique sink SCC, taking $u$ a reset word into $S$ gives $|u^{-1}(S)| = n \notin \mathcal S$), then there exists a word $w$ of length
$$|w| \le D_r(n) - 1 = \sum_{s=1}^r \binom{n}{s} - 1$$
such that $|w^{-1}(S)| \notin \mathcal S$.

*Proof.*
Inside $\mathcal I_{\le r}(Q; \mathbb Q)$ of dimension $D_r(n)$, the kernel $H_0 = \ker(\widetilde P_{\mathcal S})$ is a proper hyperplane (dimension $D_r(n) - 1$) since $\widetilde P_{\mathcal S}(\phi_{\le r}(\chi_{u^{-1}(S)})) = P_{\mathcal S}(|u^{-1}(S)|) \ne 0$. Because $\phi_{\le r}(\chi_S) \in H_0$ is nonzero and $N_L = \mathbb Q\text{-span}\{\phi_{\le r}(\chi_{w^{-1}(S)}) : |w| \le L\}$ satisfies the Krylov no-stall property (if $N_{L+1} = N_L$, then $N_L$ is invariant under every $\mathcal M_{a, \le r}^*$ by Theorem 3.1(2) and hence equals $N_\infty$, contradicting $\phi_{\le r}(\chi_{u^{-1}(S)}) \notin H_0$ if $N_L \subseteq H_0$), $N_L$ starts at dimension $1$ and must escape $H_0$ in at most $D_r(n) - 2$ strict dimension steps, i.e. by depth $L \le D_r(n) - 1$. $\square$

---

## 3. Exact Euclidean $\ell_2$-Margin of the Preimage Polytope

While Theorem 8.1 shows $\mathbf 1 \in \Pi_L(\mathcal A, q)$ can already occur at $L = n - 1$ (since $r = 1$ allows convex averages of smaller sets), tracking the **Euclidean distance** $\operatorname{dist}_2(\mathbf 1, \Pi_L(\mathcal A, q))$ measures how close the convex hull of reached preimages comes to the all-ones vector.

**Theorem 8.4 [Proved Unconditionally] (Exact Černý $\ell_2$-Margin Formula).**
For the $n$-state Černý automaton $\mathcal C_n$ ($n \ge 3$) at target state $q = 0$:
1. At $L = 0$, $\Pi_0(\mathcal C_n, 0) = \{e_0\}$ gives $\operatorname{dist}_2(\mathbf 1, \Pi_0) = \sqrt{n - 1}$.
2. At every milestone $L = (k - 1)n$ with $2 \le k \le n - 1$,
   $$\operatorname{dist}_2\bigl(\mathbf 1,\, \Pi_{(k-1)n}(\mathcal C_n, 0)\bigr) = \frac{n - k}{\sqrt{n}}.$$
3. At $L = (n - 1)^2$, $\mathbf 1 \in \Pi_{(n-1)^2}(\mathcal C_n, 0)$ and $\operatorname{dist}_2(\mathbf 1, \Pi_{(n-1)^2}) = 0$.

*Proof.*
At $L = (k - 1)n$ ($2 \le k \le n - 1$), Note 03 Theorem 3.4 Step 1 proves that every preimage $A = w^{-1}(\{0\})$ with $|w| \le (k - 1)n$ is a cyclic interval of cardinality $|A| \le k$. Consequently, every point $x \in \Pi_{(k-1)n}(\mathcal C_n, 0)$ satisfies $\langle \mathbf 1, x \rangle \le k$. By Cauchy–Schwarz,
$$\|\mathbf 1 - x\|_2 \ge \frac{\langle \mathbf 1, \mathbf 1 - x \rangle}{\|\mathbf 1\|_2} \ge \frac{n - k}{\sqrt{n}}.$$
Conversely, all $n$ cyclic intervals $I_{i, k}$ ($0 \le i \le n - 1$) of size $k$ are reached by depth $(k - 2)n + 1 + (n - 1) = (k - 1)n$. Their uniform convex average $\bar x = \frac{1}{n}\sum_{i=0}^{n-1} \chi_{I_{i, k}} = \frac{k}{n}\mathbf 1$ lies in $\Pi_{(k-1)n}(\mathcal C_n, 0)$ and satisfies $\|\mathbf 1 - \bar x\|_2 = \bigl\|\frac{n - k}{n}\mathbf 1\bigr\|_2 = \frac{n - k}{\sqrt{n}}$. $\square$

*Remark (Why $k = 1$ at $L = n - 1$ differs).* At $L = n - 1$, all $n$ singletons are reached, **and** size-2 cyclic intervals $\{n-1, 0\}, \{n-2, n-1\}, \dots, \{1, 2\}$ have already entered (for $n \ge 3$), lowering $\operatorname{dist}_2(\mathbf 1, \Pi_{n-1}(\mathcal C_n, 0))$ strictly below $\frac{n - 1}{\sqrt{n}}$ (e.g., on $\mathcal C_4$ at $L = 3$, $\frac{1}{2}(\chi_{\{0,3\}} + \chi_{\{1,2\}}) = \frac{1}{2}\mathbf 1$ already achieves margin $1.0 < 1.5$).

**[Computational Evidence]** (`experiments/results/conic_margin_and_entropy.json`):
Exact convex QP optimization (with KKT dual gap $< 10^{-12}$) confirms Theorem 8.4 and compares $\mathcal C_4$ against `CPR4` (where `CPR4` maintains a strictly larger $\ell_2$-margin than $\mathcal C_4$ at $L = 1, \dots, 6$):
- `Cerny_4` ($L = 0..9$): `[1.7321, 1.4142, 1.2247, 1.0000, 1.0000, 0.7746, 0.6325, 0.5774, 0.5000, 0.0000]` (exact at $L = 4$: $(4 - 2)/\sqrt{4} = 1.0$; at $L = 8$: $(4 - 3)/\sqrt{4} = 0.5$).
- `CPR4` ($q=0$, $\operatorname{rt}_0 = 11$, $L = 0..11$): `[1.7321, 1.5811, 1.5000, 1.2649, 1.1832, 1.1339, 1.0000, 0.7746, 0.6325, 0.5774, 0.5000, 0.0000]`.
- `Cerny_5` ($L = 0, 5, 10, 15, 16$): $L=5 \mapsto \frac{3}{\sqrt{5}} = 1.3416$, $L=10 \mapsto \frac{2}{\sqrt{5}} = 0.8944$, $L=15 \mapsto \frac{1}{\sqrt{5}} = 0.4472$, $L=16 \mapsto 0.0000$.
- *Sum-of-Squares (SOS) Perspective*: Separating $\mathbf 1^{\otimes 2}$ from $\Pi_L$ using degree-$2d$ SOS multipliers on $x_i^2 - x_i = 0$ is equivalent to the Lasserre/SOS hierarchy over Boolean polynomials $\mathbb R[Q]$ (Theorem 7.1), where our Graph-Euler functional $\Omega_{G, v}$ provides an explicit degree-$3$ (non-SOS, signed!) linear separator at $L = (n - 1)^2 - 1$. Whether degree-$4$ SOS certificates can enforce quadratic compression bounds without exponential blowup remains an open direction ([Note 05 Problem 2](05_conjectures_and_open_problems.md)).
