# 03. The Tensor-Krylov Hierarchy, Graph-Euler Obstructions, and Modular Extension Bounds

In Note 02, we proved that degree-$1$ linear transition spaces and $2$-site word-averaged tensors either saturate at length $2n - 3$ or remain full rank for all $L$. In this note, we introduce a genuinely $r$-linear, exact algebraic framework—the **Tensor-Krylov Hierarchy**—which captures the full combinatorial geometry of backward preimages, resolves the Černý family completely at $r = 3$, separates Černý automata from non-Černý extremal automata (`CPR4`, `Kari6`), reveals prime-specific arithmetic torsion gaps, and yields new unconditional polynomial modular extension bounds.

---

## 1. Truncated Subset-Incidence Descent

Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $Q = \{0, \dots, n-1\}$. For any target state $q \in Q$ and word $w \in \Sigma^*$, let $\chi_{w^{-1}(q)} = M_w^T e_q \in \{0, 1\}^n$ be the characteristic vector of the preimage $w^{-1}(\{q\})$.

Define the $r$-th **Tensor-Krylov subspace/module** over a nontrivial commutative ring $R$ with $1_R \ne 0$:
$$K_L^{(r)}(\mathcal A, q; R) := R\text{-span}\bigl\{ \chi_{w^{-1}(q)}^{\otimes r} : |w| \le L \bigr\} \subseteq (R^n)^{\otimes r}.$$
Note that $\chi_A^{\otimes r}$ is symmetric and its coordinate $(\chi_A)_{i_1} \cdots (\chi_A)_{i_r}$ depends **only on the underlying subset** $T = \{i_1, \dots, i_r\} \subseteq Q$ (of cardinality $1 \le |T| \le r$), because $\chi_A(i)^m = \chi_A(i)$ for all $m \ge 1$.

Let $\mathcal I_{\le r}(Q; R) := \bigoplus_{k=1}^r R^{\binom{Q}{k}}$ be the free $R$-module of rank
$$D_r(n) := \sum_{k=1}^r \binom{n}{k},$$
and define the **truncated subset-incidence embedding** $\phi_{\le r} : \{0, 1\}^n \to \mathcal I_{\le r}(Q; \mathbb Z)$ by
$$\bigl(\phi_{\le r}(\chi_A)\bigr)_T := \prod_{i \in T} \chi_A(i) = \mathbf 1_{T \subseteq A} \qquad (1 \le |T| \le r).$$

**Theorem 3.1 [Proved Unconditionally] (Truncated Subset-Incidence Descent).**
1. Fix an arbitrary canonical representative section $\iota_r : \mathcal I_{\le r}(Q; R) \hookrightarrow (R^n)^{\otimes r}$ mapping each basis vector $e_T$ ($T = \{t_1 < \cdots < t_k\}$, $1 \le k \le r$) to $e_{t_1} \otimes \cdots \otimes e_{t_{k-1}} \otimes e_{t_k}^{\otimes (r - k + 1)}$, and let $\pi_{\le r} : (R^n)^{\otimes r} \to \mathcal I_{\le r}(Q; R)$ be the dual coordinate-restriction map $(\pi_{\le r}(v))_T := v_{(t_1,\dots,t_k, t_k,\dots,t_k)}$. Then $\pi_{\le r}$ and $\iota_r$ restrict to mutually inverse $R$-module isomorphisms between $R\text{-span}\{\chi_A^{\otimes r} : A \subseteq Q\} \subseteq (R^n)^{\otimes r}$ and the submodule $R\text{-span}\{\phi_{\le r}(\chi_A) : A \subseteq Q\} \subseteq \mathcal I_{\le r}(Q; R)$, sending $\chi_A^{\otimes r} \mapsto \phi_{\le r}(\chi_A)$ and $\mathbf 1^{\otimes r} \mapsto \mathbf 1_{\le r}$.
2. Each backward letter operator $(M_a^T)^{\otimes r}$ descends to an explicit $\{0, 1\}$-matrix $\mathcal M_{a, \le r}^*$ on $\mathcal I_{\le r}(Q; R)$ defined on basis coordinates $T$ ($1 \le |T| \le r$) by
   $$(\mathcal M_{a, \le r}^* v)_T = v_{\delta(T, a)}, \qquad \text{i.e.} \quad \mathcal M_{a, \le r}^* \phi_{\le r}(\chi_A) = \phi_{\le r}(\chi_{a^{-1}(A)}).$$

*Proof.*
1. Every coordinate $(i_1, \dots, i_r) \in Q^r$ of $\chi_A^{\otimes r}$ equals $\prod_{j \in T} \chi_A(j)$ where $T = \{i_1, \dots, i_r\}$ satisfies $1 \le |T| \le r$. Conversely, each nonempty $T = \{t_1 < \cdots < t_k\}$ ($1 \le k \le r$) arises from the padded tuple $(t_1, \dots, t_k, t_k, \dots, t_k) \in Q^r$. Hence $\pi_{\le r}$ and the linear extension of $e_T \mapsto \text{sym}$-representative induce inverse $R$-module maps on the span of $\{0, 1\}$-rank-1 symmetric tensors $\chi_A^{\otimes r}$.
2. Because $|\delta(T, a)| \le |T| \le r$ and $\delta(T, a) \ne \varnothing$, $\delta(T, a)$ is a valid basis index of $\mathcal I_{\le r}(Q; R)$. Moreover,
   $$(\mathcal M_{a, \le r}^* \phi_{\le r}(\chi_A))_T = \phi_{\le r}(\chi_A)_{\delta(T, a)} = \mathbf 1_{\delta(T, a) \subseteq A} = \mathbf 1_{T \subseteq a^{-1}(A)} = \phi_{\le r}(\chi_{a^{-1}(A)})_T. \qquad \square$$

---

## 2. The Tensor-Krylov Hitting Time and Synchronization Order

**Definition 3.1.** For a nontrivial commutative ring $R$ with $1_R \ne 0$, integer $1 \le r \le n$, and state $q \in Q$, define the **degree-$r$ Tensor-Krylov hitting time**
$$\tau_r^R(\mathcal A, q) := \inf\bigl\{ L \ge 0 : \mathbf 1^{\otimes r} \in K_L^{(r)}(\mathcal A, q; R) \bigr\} = \inf\bigl\{ L \ge 0 : \mathbf 1_{\le r} \in R\text{-span}\{\phi_{\le r}(\chi_{w^{-1}(q)}) : |w| \le L\} \bigr\},$$
with $\inf \varnothing = +\infty$. Define the global hitting time $\tau_r^R(\mathcal A) := \min_{q \in Q} \tau_r^R(\mathcal A, q)$, and the **tensor-synchronization order** (when $\mathcal A$ is synchronizing)
$$\sigma_R(\mathcal A) := \min\bigl\{ r \in \{1, \dots, n\} : \tau_r^R(\mathcal A) = \operatorname{rt}(\mathcal A) \bigr\}.$$

**Theorem 3.2 [Proved Unconditionally] (Monotonicity, Local-Global, and Field Krylov Bounds).**
Let $\mathcal A$ be a synchronizing DFA on $n$ states with $\operatorname{rt}_q(\mathcal A) := \min\{|w| : Qw = \{q\}\}$ (and $\operatorname{rt}(\mathcal A) = \min_q \operatorname{rt}_q(\mathcal A)$). For every $q \in Q$ with $\operatorname{rt}_q(\mathcal A) < \infty$:
1. *(Degree monotonicity)* $\tau_1^R(\mathcal A, q) \le \tau_2^R(\mathcal A, q) \le \cdots \le \tau_n^R(\mathcal A, q) = \operatorname{rt}_q(\mathcal A)$ over every ring $R$.
2. *(Local-global inequality)* $\tau_r^{\mathbb Z}(\mathcal A, q) \ge \max\bigl(\tau_r^{\mathbb Q}(\mathcal A, q),\, \sup_{p \text{ prime}} \tau_r^{\mathbb F_p}(\mathcal A, q)\bigr)$, and more precisely $\tau_r^{\mathbb Z}(\mathcal A, q) = \max\bigl(\tau_r^{\mathbb Q}(\mathcal A, q),\, \sup_p \tau_r^{\mathbb Z_p}(\mathcal A, q)\bigr)$.
3. *(Universal field Krylov bound)* Over any field $\mathbb K$, $\tau_r^{\mathbb K}(\mathcal A, q) \le D_r(n) - 1$, and $\tau_r^{\mathbb K}(\mathcal A, q) < \infty$ iff $\mathbf 1_{\le r} \in \mathbb K\text{-span}\{\phi_{\le r}(\chi_{w^{-1}(q)}) : w \in \Sigma^*\}$.

*Proof.*
1. Truncating $\mathcal I_{\le r+1}(Q; R) \to \mathcal I_{\le r}(Q; R)$ is a surjective $R$-linear map sending $\phi_{\le r+1}(\chi_A) \mapsto \phi_{\le r}(\chi_A)$ and $\mathbf 1_{\le r+1} \mapsto \mathbf 1_{\le r}$, hence $\tau_r^R(\mathcal A, q) \le \tau_{r+1}^R(\mathcal A, q)$. At $r = n$, $\mathbf 1_{\le n}$ has $1$ in the top coordinate $Q$, whereas $\phi_{\le n}(\chi_A)_Q = 1$ iff $A = Q$. Hence $\mathbf 1_{\le n}$ cannot be spanned until $Q$ is reached as a preimage of $\{q\}$, giving $\tau_n^R(\mathcal A, q) \ge \operatorname{rt}_q(\mathcal A)$; conversely, at $L = \operatorname{rt}_q(\mathcal A)$, $\phi_{\le n}(\chi_Q) = \mathbf 1_{\le n}$ itself lies in the spanning set.
2. Any $\mathbb Z$-linear combination equals a $\mathbb Q$-linear combination and reduces modulo every prime $p$ to an $\mathbb F_p$-linear combination (and a $\mathbb Z_p$-linear combination). By the local-global principle for linear Diophantine systems ($A x = b$ has a solution over $\mathbb Z$ iff it has a solution over $\mathbb Q$ and over $\mathbb Z_p$ for all primes $p$, by Smith Normal Form), equality holds with $\sup_p \tau_r^{\mathbb Z_p}$.
3. By Theorem 3.1(2), $K_L^{(r)}(\mathcal A, q; \mathbb K)$ is the linear span of orbits up to depth $L$ of the single vector $\phi_{\le r}(e_q)$ under the operators $\{\mathcal M_{a, \le r}^* : a \in \Sigma\}$ acting on the $D_r(n)$-dimensional vector space $\mathcal I_{\le r}(Q; \mathbb K)$. Whenever $K_{L+1}^{(r)} = K_L^{(r)}$, the subspace is invariant under all $\mathcal M_{a, \le r}^*$ and thus equals $K_\infty^{(r)}$. Since $\dim K_0^{(r)} = 1$, strict growth can occur at most $D_r(n) - 1$ times. $\square$

---

## 3. Graph-Euler and Simplicial-Euler Tensor Obstruction Theorems

Why can $\tau_3^{\mathbb K}$ reach $(n - 1)^2$ while $\tau_2^{\mathbb K} \le \binom{n+1}{2} - 1$? Because degree $r = 3$ (and higher $r = d + 2$) detects **topological Euler characteristic** of induced subcomplexes!

**Theorem 3.3 [Proved Unconditionally] (Graph-Euler and Simplicial-Euler Obstructions).**
1. *(Degree $r = 3$, Graph-Euler)* Let $G = (Q, E)$ be a finite simple graph and $v \in Q$ a vertex. Define the trilinear functional $\Omega_{G, v} : (R^n)^{\otimes 3} \to R$ (descending to $\mathcal I_{\le 3}(Q; R)$) by
   $$\Omega_{G, v}(T) := \sum_{j \in Q} T_{v, j, j} - T_{v, v, v} - \sum_{\{j, \ell\} \in E} T_{v, j, \ell}.$$
   For every subset $A \subseteq Q$,
   $$\Omega_{G, v}(\chi_A^{\otimes 3}) = \chi_A(v)\bigl(\chi_{\text{Euler}}(G[A]) - 1\bigr),$$
   where $\chi_{\text{Euler}}(G[A]) = |A| - |E(G[A])|$ is the Euler characteristic of the induced subgraph $G[A]$.
   In particular, if $v \in Q$ and every preimage $A = w^{-1}(\{q\})$ reached at $|w| \le L$ either omits $v$ or induces a connected acyclic subgraph (a tree, $\chi_{\text{Euler}}(G[A]) = 1$), while $\chi_{\text{Euler}}(G) \ne 1$, then:
   - $\tau_3^{\mathbb Q}(\mathcal A, q) \ge L + 1$;
   - for every prime $p \nmid (\chi_{\text{Euler}}(G) - 1)$, $\tau_3^{\mathbb F_p}(\mathcal A, q) \ge L + 1$.
2. *(Degree $r = d + 2$, Simplicial-Euler)* Let $K$ be a $d$-dimensional simplicial complex on vertex set $Q$ with $k$-simplex set $\mathcal F_k$ ($0 \le k \le d$, $\mathcal F_0 = Q$), and let $v \in Q$. Define the $(d+2)$-linear functional $\Omega_{K, v}$ descending to $\mathcal I_{\le d+2}(Q; R)$ by
   $$\Omega_{K, v}(\phi_{\le d+2}(\chi_A)) := \chi_A(v) \left( -1 + \sum_{k=0}^d (-1)^k \sum_{\sigma \in \mathcal F_k} \prod_{u \in \sigma} \chi_A(u) \right) = \chi_A(v)\bigl(\chi_{\text{Euler}}(K[A]) - 1\bigr).$$
   If every preimage $A = w^{-1}(\{q\})$ with $|w| \le L$ satisfies $v \notin A$ or $\chi_{\text{Euler}}(K[A]) = 1$, while $\chi_{\text{Euler}}(K) \ne 1$, then $\tau_{d+2}^{\mathbb Q}(\mathcal A, q) \ge L + 1$ (and similarly over $\mathbb F_p$ when $p \nmid (\chi_{\text{Euler}}(K) - 1)$).

*Proof.*
For (1), if $\chi_A(v) = 0$, every term has factor $\chi_A(v) = 0$. If $v \in A$, then $\sum_j \chi_A(v)\chi_A(j)^2 = |A|$, $\chi_A(v)^3 = 1$, and $\sum_{\{j, \ell\} \in E} \chi_A(v)\chi_A(j)\chi_A(\ell) = |E(G[A])|$, giving $|A| - 1 - |E(G[A])| = \chi_{\text{Euler}}(G[A]) - 1$. Note that every index subset occurring in $\Omega_{G, v}$ has size $\le 3$ ($\{v\}$, $\{v, j\}$, $\{v, j, \ell\}$), so $\Omega_{G, v}$ factors through $\mathcal I_{\le 3}(Q; R)$. When $\Omega_{G, v}$ vanishes on all $\phi_{\le 3}(\chi_{w^{-1}(q)})$ for $|w| \le L$ and equals $\chi_{\text{Euler}}(G) - 1 \ne 0$ (in $R$) on $\mathbf 1_{\le 3}$, $\mathbf 1_{\le 3}$ cannot lie in the $R$-span at depth $L$.
Part (2) is identical: each monomial $\chi_A(v) \prod_{u \in \sigma} \chi_A(u)$ involves at most $|\sigma \cup \{v\}| \le d + 2$ distinct indices, so $\Omega_{K, v}$ factors through $\mathcal I_{\le d+2}(Q; R)$, annihilating all $A$ with $v \notin A$ or $\chi_{\text{Euler}}(K[A]) = 1$, and taking value $\chi_{\text{Euler}}(K) - 1$ at $A = Q$. $\square$

---

## 4. Exact Tensor-Krylov Spectrum of the Černý Family

Applying Theorems 3.2 and 3.3 yields the complete, characteristic-free Tensor-Krylov spectrum of the Černý family $\mathcal C_n$.

**Theorem 3.4 [Proved Unconditionally] (Exact Tensor-Krylov Spectrum of $\mathcal C_n$).**
For every $n \ge 3$, every commutative ring $R \in \{\mathbb Z, \mathbb Q\} \cup \{\mathbb F_p : p \text{ prime}\}$, and every target state $q \in \{0, \dots, n - 1\}$:
$$\tau_1^R(\mathcal C_n, q) = n - 1, \qquad \tau_2^R(\mathcal C_n, q) = \binom{n}{2} + q, \qquad \tau_3^R(\mathcal C_n, q) = (n - 1)^2 + q = \operatorname{rt}_q(\mathcal C_n).$$
In particular, $\tau_r^R(\mathcal C_n) = \tau_r^R(\mathcal C_n, 0)$ for all $r \ge 1$, and the tensor-synchronization order of $\mathcal C_n$ is
$$\sigma_R(\mathcal C_n) = 3 \qquad \forall n \ge 3.$$

*Proof.*
Let $I_{i, k} := \{i, i+1, \dots, i+k-1\} \pmod n$ denote the cyclic interval of length $k$ starting at $i$.

**Step 1: Classification of backward reachable preimages of $\{0\}$.**
Under $b^{-1}(S) = S - 1 \pmod n$, cyclic intervals shift rigidly. Under $a^{-1}$, $a^{-1}(S) = S \cup \{n - 1\}$ if $0 \in S, n - 1 \notin S$; $a^{-1}(S) = S \setminus \{n - 1\}$ if $0 \notin S, n - 1 \in S$; and $a^{-1}(S) = S$ otherwise. Define the cyclic-interval potential $h(I_{i, 1}) := (n - i) \bmod n$, $h(I_{i, k}) := (k - 2)n + 1 + ((n - 1 - i) \bmod n)$ ($2 \le k \le n - 1$), and $h(Q) := (n - 1)^2$. Every edge $S \mapsto x^{-1}(S)$ ($x \in \{a, b\}$) changes $h$ by at most $+1$ (specifically, $b^{-1}(I_{i,k}) = I_{i-1, k}$ increases $h$ by $+1$ unless $i = 0$ where $h$ drops by $n - 1$, and $a^{-1}(I_{0, k-1}) = I_{n-1, k}$ increases $h$ from $(k-2)n$ to $(k-2)n + 1$), while the unique transitions strictly increasing $h$ by $+1$ trace a shortest path from $I_{0, 1} = \{0\}$ to every $I_{i, k}$ in exactly $h(I_{i, k})$ steps. Hence every nonempty preimage $w^{-1}(\{0\})$ is a cyclic interval $I_{i, k}$ ($1 \le k \le n$) with exact first-appearance depth $h(I_{i, k})$:
- For $k = 1$: $I_{i, 1} = \{i\}$ is first reached at depth $(n - i) \bmod n$ (via $b^{-(n-i)}$), finishing at depth $n - 1$ for $\{1\}$.
- For $2 \le k \le n - 1$: the first interval of size $k$ is $I_{n-1, k} = a^{-1}(I_{0, k-1})$, reached at depth $(k - 2)n + 1$, and $I_{i, k} = b^{-(n-1-i)}(I_{n-1, k})$ is first reached at depth $(k - 2)n + 1 + ((n - 1 - i) \bmod n)$ (ranging from $(k - 2)n + 1$ for $i = n - 1$ to $(k - 1)n$ for $i = 0$).
- For $k = n$: $Q = a^{-1}(I_{0, n-1})$ is first reached at depth $(n - 2)n + 1 = (n - 1)^2 = \operatorname{rt}_0(\mathcal C_n)$.

**Step 2: Proof of $\tau_1^R(\mathcal C_n, 0) = n - 1$.**
For $|w| \le n - 2$, every reached cyclic interval $I_{i, k}$ satisfies either $k = 1$ with $i \in \{0\} \cup \{n - |w|, \dots, n - 1\}$ (so $i \ne 1$), or $k \ge 2$ with $k - 2 = 0$ and $i \ge n - 1 - (|w| - 1) = n - |w| \ge 2$ and $i + k - 1 \le n$ (or $0$, never reaching $1$). Thus $1 \notin w^{-1}(\{0\})$ for all $|w| \le n - 2$, so $\chi_{w^{-1}(0)}$ has $0$ in coordinate $1$, giving $\tau_1^R(\mathcal C_n, 0) \ge n - 1$. At depth $n - 1$, all $n$ singletons $\{0\}, \dots, \{n - 1\}$ have been reached, summing to $\mathbf 1$ over $\mathbb Z$.

**Step 3: Proof of $\tau_2^R(\mathcal C_n, 0) = \binom{n}{2}$.**
Let $m = \lfloor n/2 \rfloor$ and consider the maximal-distance pair $P_* = \{0, m\}$. Any cyclic interval $I_{i, k}$ containing $P_*$ must have length $k \ge m + 1$. When $k = m + 1$, $I_{i, m+1}$ contains $\{0, m\}$ if and only if:
- $i = 0$ (giving $I_{0, m+1} = \{0, \dots, m\}$, reached at depth $(m - 1)n + 1 + (n - 1) = mn$) when $n = 2m + 1$ is odd (note that $I_{m+1, m+1} = \{m+1, \dots, 2m, 0\}$ omits $m$, and $I_{m, m+1} = \{m, \dots, 2m\}$ omits $0$);
- $i \in \{0, m\}$ when $n = 2m$ is even, where $I_{m, m+1} = \{m, \dots, 2m-1, 0\}$ is reached first at depth $(m - 1)n + 1 + (m - 1) = (m - 1)n + m = \binom{n}{2}$, while $I_{0, m+1}$ is reached later at $mn$.

In both parities (since $mn = \binom{2m+1}{2}$ when $n = 2m + 1$), for every word $w$ of length $|w| < \binom{n}{2}$, no reached preimage $w^{-1}(\{0\})$ contains $P_* = \{0, \lfloor n/2 \rfloor\}$. Thus the $P_*$-coordinate of $\phi_{\le 2}(\chi_{w^{-1}(0)})$ vanishes for all $|w| < \binom{n}{2}$, proving $\tau_2^R(\mathcal C_n, 0) \ge \binom{n}{2}$ over every ring $R$.

Conversely, by depth $\binom{n}{2}$:
- All singletons $I_{i, 1}$ ($0 \le i \le n - 1$) are reached (by depth $n - 1 \le \binom{n}{2}$).
- All intervals $I_{i, d+1}$ for $1 \le d < m$ and $0 \le i \le n - 1$ are reached (by depth $(m - 1)n \le \binom{n}{2}$).
- At $d = m$: if $n = 2m + 1$ is odd, all $n$ intervals $I_{i, m+1}$ ($0 \le i \le n - 1$) are reached by depth $mn = \binom{n}{2}$; if $n = 2m$ is even, the $m$ intervals $I_{n-1, m+1}, I_{n-2, m+1}, \dots, I_{m, m+1}$ are reached by depth $(m - 1)n + m = \binom{n}{2}$, and each $I_{n-1-t, m+1}$ ($0 \le t \le m - 1$) contains the antipodal pair $\{m - 1 - t, 2m - 1 - t\}$ (covering all $m$ antipodal pairs $\{0, m\}, \{1, m+1\}, \dots, \{m-1, 2m-1\}$).
Now proceed by induction on $d = 1, \dots, m$: every pair $\{u, v\}$ at cyclic distance $d$ is the **unique** pair of cyclic distance $d$ inside a reached interval $I_{i, d+1}$, while all other pairs inside $I_{i, d+1}$ have cyclic distance $< d$ (and all singletons have size $1$). Subtracting those previously spanned basis elements from $\phi_{\le 2}(\chi_{I_{i, d+1}})$ recovers $e_{\{u, v\}}$ integrally over $\mathbb Z$. Hence $\phi_{\le 2}(\chi_{w^{-1}(0)})$ ($|w| \le \binom{n}{2}$) spans all of $\mathcal I_{\le 2}(Q; \mathbb Z)$, giving $\mathbf 1_{\le 2}$ over $\mathbb Z$ and every field $\mathbb K$.

**Step 4: Proof of $\tau_3^R(\mathcal C_n, 0) = (n - 1)^2$.**
Apply Theorem 3.3(1) to the cycle graph $G = C_n$ with edges $\{\{i, (i+1)\bmod n\} : 0 \le i < n\}$ and anchor $v = 0$. For every $|w| < (n - 1)^2$, the reached subset $A = w^{-1}(\{0\})$ is either empty or a proper cyclic interval $I_{i, k}$ ($1 \le k \le n - 1$). Every proper cyclic interval induces a path $P_k$ in $C_n$, which has $\chi_{\text{Euler}}(P_k) = k - (k - 1) = 1$, so $\Omega_{C_n, 0}(\phi_{\le 3}(\chi_A)) = 0$. Meanwhile, $\Omega_{C_n, 0}(\mathbf 1_{\le 3}) = \chi_{\text{Euler}}(C_n) - 1 = 0 - 1 = -1$, which is nonzero in $\mathbb Z$, $\mathbb Q$, and $\mathbb F_p$ for every prime $p$. Hence $\tau_3^R(\mathcal C_n, 0) \ge (n - 1)^2$, and by Theorem 3.2(1), $\tau_3^R(\mathcal C_n, 0) = \operatorname{rt}_0(\mathcal C_n) = (n - 1)^2$.

**Step 5: Extension to all $q \in \{1, \dots, n - 1\}$.**
For $q \in \{1, \dots, n - 1\}$, we have $b^{-1}(\{q\}) = \{q - 1\}$ whereas
$$a^{-1}(\{q\}) = \begin{cases} \{q\} & \text{if } 1 \le q \le n - 2, \\ \varnothing & \text{if } q = n - 1. \end{cases}$$
Consequently, starting from $\{q\}$, any backward path applying $a^{-1}$ before reaching $\{0\}$ either leaves the current singleton $\{j\}$ ($1 \le j \le n - 2$) fixed or annihilates $\{n - 1\}$ to $\varnothing$. Every path reaching a subset of size $\ge 2$ must first apply $b^{-q}$ to reach $\{0\}$, so the nonempty preimages of $\{q\}$ at word length $\le L$ are precisely:
- the singletons $\{q - t\}$ for $0 \le t \le \min(q - 1, L)$, together with
- the preimages $\{u^{-1}(\{0\}) : |u| \le L - q\}$ (empty if $L < q$).

Therefore:
- For $r = 1$: if $L \le n - 2$, then for $L < q$ only singletons $\{q\}, \dots, \{q - L\}$ appear (none equals $(q + 1) \bmod n$ since $L \le n - 2$); if $q \le L \le n - 2$ (which forces $q \le n - 2$), every $u^{-1}(\{0\})$ with $|u| \le L - q \le n - 2 - q$ is contained in $\{0\} \cup \{n - (L - q), \dots, n - 1\}$ (Step 1, since $n - (L - q) \ge q + 2$), hence omits $q + 1$. Thus $(q + 1) \bmod n \notin w^{-1}(\{q\})$ for all $|w| \le n - 2$, giving $\tau_1^R(\mathcal C_n, q) \ge n - 1$; conversely, $b^{-t}(\{q\})$ ($0 \le t \le n - 1$) hits all $n$ singletons by depth $n - 1$, so $\tau_1^R(\mathcal C_n, q) = n - 1$.
- For $r \in \{2, 3\}$: every singleton $\{j\}$ has $\phi_{\le r}(\chi_{\{j\}})$ supported solely on $\mathcal I_1(Q)$ (vanishing on the antipodal pair $P_* = \{0, \lfloor n/2 \rfloor\}$ and satisfying $\Omega_{C_n, 0}(\phi_{\le 3}(\chi_{\{j\}})) = 0$ since $\chi_{\text{Euler}}(C_n[\{j\}]) = 1$). Because all size-$\ge 2$ preimages of $\{q\}$ at depth $\le L$ are literally $\{u^{-1}(\{0\}) : |u| \le L - q, |u^{-1}(\{0\})| \ge 2\}$, the lower-bound obstructions of Steps 3 and 4 hold verbatim up to length $L < \tau_r^R(\mathcal C_n, 0) + q$. Conversely, once $L = \tau_r^R(\mathcal C_n, 0) + q$ (and noting $q \le n - 1 \le \binom{n}{2}$ for $n \ge 3$, so all singletons are already present in $\{b^{-t}(\{q\}) : 0 \le t \le n - 1\}$), the size-$\ge 2$ preimages $\{u^{-1}(\{0\}) : |u| \le \tau_r^R(\mathcal C_n, 0)\}$ together with all $n$ singletons span $\mathbf 1_{\le r}$ over $R$ (explicitly: for $r = 2$, Step 3 spans all pairs and singletons; for $r = 3$, $\mathbf 1_{\le 3} = \phi_{\le 3}(\chi_Q)$ itself appears at depth $(n - 1)^2 + q$). Thus $\tau_r^R(\mathcal C_n, q) = \tau_r^R(\mathcal C_n, 0) + q$ for $r \in \{2, 3\}$ and $\operatorname{rt}_q(\mathcal C_n) = (n - 1)^2 + q$. $\square$

---

## 5. Extremal Separation & Arithmetic Torsion Gaps

Computational surveys (`experiments/results/extremal_automata.json` and `arithmetic_torsion_gaps.json`) reveal two striking phenomena beyond $\mathcal C_n$:

1. **[Computational Evidence] Separation of Extremal Families by $\sigma_{\mathbb Q}(\mathcal A)$**:
   - $\mathcal C_n$ ($n = 3, 4, 5, 6$) has $\sigma_{\mathbb Q}(\mathcal C_n) = 3$.
   - The unique non-Černý 4-state binary extremal automaton `CPR4` ($\operatorname{rt} = 9$) has $\tau^{\mathbb Q} = \{1: 2, 2: 6, 3: 8, 4: 9\}$, so $\sigma_{\mathbb Q}(\text{CPR4}) = 4 = n$.
   - Kari's 6-state extremal automaton `Kari6` ($\operatorname{rt} = 25$) has $\tau^{\mathbb Q} = \{1: 3, 2: 11, 3: 17, 4: 22, 5: 24, 6: 25\}$, so $\sigma_{\mathbb Q}(\text{Kari6}) = 6 = n$.
   - Across all $51$ isomorphism classes of binary synchronizing DFAs on $n = 3$, $\sigma_{\mathbb Q}$ takes values $\{1: 25, 2: 24, 3: 2\}$ (only $\mathcal C_3$ and its 3-state partner reach $\sigma = 3$).
   - Across $300$ random binary synchronizing DFAs on $n = 5$, $\sigma_{\mathbb Q}$ distributes as $\{1: 81, 2: 157, 3: 55, 4: 7\}$.

2. **[Computational Evidence] Prime-Specific Arithmetic Torsion Gaps ($\tau_r^{\mathbb F_p} > \tau_r^{\mathbb Q}$)**:
   Unlike $\mathcal C_n$ (where $\tau_r^{\mathbb Z} = \tau_r^{\mathbb F_p} = \tau_r^{\mathbb Q}$ for all $p$), general synchronizing automata can exhibit genuine prime-dependent torsion! Verified exact examples on $n = 5$ include:
   - `trans = [[4, 2, 1, 3, 0], [3, 0, 2, 1, 1]]`, $q = 1$, $\operatorname{rt} = 9$, $r = 2$:
     $$\tau_2^{\mathbb Q} = 7, \qquad \tau_2^{\mathbb F_3} = 7, \qquad \tau_2^{\mathbb F_2} = \tau_2^{\mathbb Z} = 8.$$
   - `trans = [[0, 2, 1, 1, 0], [2, 4, 3, 0, 1]]`, $q = 1$, $\operatorname{rt} = 6$, $r = 2$:
     $$\tau_2^{\mathbb Q} = 5, \qquad \tau_2^{\mathbb F_2} = 5, \qquad \tau_2^{\mathbb F_3} = \tau_2^{\mathbb Z} = 6.$$
   - `trans = [[0, 3, 1, 4, 2], [4, 3, 0, 0, 0]]`, $q = 0$, $\operatorname{rt} = 6$, $r = 2$:
     $$\tau_2^{\mathbb Q} = 5, \qquad \tau_2^{\mathbb F_3} = \tau_2^{\mathbb F_5} = \tau_2^{\mathbb F_7} = 5, \qquad \tau_2^{\mathbb F_2} = \tau_2^{\mathbb Z} = 6.$$

---

## 6. Unconditional Modular $\mathbb Z / p^e \mathbb Z$ Non-Tiling Extension Bounds

Using the same backward tensor-Krylov module $\mathcal I_{\le r}(Q; \mathbb Z/p^e\mathbb Z)$ at prime-power modulus $p^e$, we obtain an **unconditional** upper bound on shortest words breaking $p^e$-divisibility of preimage sizes—generalizing the classical prime-modulus ($e = 1$) Frankl–Pin / Kari / Steinberg linear-algebraic extension method to prime powers $p^e$ and higher polynomial degrees $r \ge 1$.

**Theorem 3.5 [Proved Unconditionally] (Modular $\mathbb Z / p^e \mathbb Z$ Extension Bounds).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n \ge 2$ states, $p$ a prime, and $e \ge 1$ an integer.
1. *(Degree-1 prime-power bound)* Suppose $S \subsetneq Q$ is nonempty, $\nu_p(|S|) \ge e$, and either:
   - *(a)* there exists some word $u \in \Sigma^*$ with $p^e \nmid |u^{-1}(S)|$, or
   - *(b)* $\mathcal A$ is synchronizing, $S$ intersects the unique sink strongly connected component of $\mathcal A$ (automatic whenever $\mathcal A$ is strongly connected), and $e > \nu_p(n)$.

   Then there exists a word $w$ of length
   $$|w| \le e(n - 2) + 1$$
   such that $p^e \nmid |w^{-1}(S)|$ (in particular, since $p^e \mid |S|$, any such word strictly changes the subset cardinality, $|w^{-1}(S)| \ne |S|$).
2. *(Degree-$r$ polynomial modular bound)* More generally, let $1 \le r \le n$ and suppose $S \subsetneq Q$ is nonempty with $\nu_p(\binom{|S|}{r}) \ge e$ (using the standard convention $\nu_p(0) = +\infty$), and either:
   - *(a)* there exists some word $u \in \Sigma^*$ with $p^e \nmid \binom{|u^{-1}(S)|}{r}$, or
   - *(b)* $\mathcal A$ is synchronizing, $S$ intersects the unique sink strongly connected component of $\mathcal A$, and $e > \nu_p(\binom{n}{r})$.

   Then there exists a word $w$ of length
   $$|w| \le e\bigl(D_r(n) - 2\bigr) + 1$$
   such that $p^e \nmid \binom{|w^{-1}(S)|}{r}$ (and in particular $|w^{-1}(S)| \ne |S|$).
3. *(Quadratic size-lock bound via degree-2 functional)* For $n \ge 2$ and any nonempty $S \subsetneq Q$ of cardinality $k = |S| \notin \{0, n\}$, consider the quadratic form $\Phi_k(X) := \langle J_n - k I_n, X \rangle = (\mathbf 1^T v)^2 - k \|v\|_2^2$ on rank-1 matrices $X = v v^T$. For $\{0, 1\}$-vectors $v = \chi_A$, $\Phi_k(\chi_A^{\otimes 2}) = |A|(|A| - k)$, which vanishes iff $|A| \in \{0, k\}$. Thus if a word $u$ yields $|u^{-1}(S)| \notin \{0, k\}$ (for instance $\mathcal A$ is synchronizing and $S$ intersects the unique sink SCC, so a reset word to $q \in S$ gives $|u^{-1}(S)| = n \ne k$), then the shortest such word has length at most $\dim \mathcal I_{\le 2}(Q) - 1 = \binom{n+1}{2} - 1$.

*Proof.*
1. Notice first that under condition *(b)*, every synchronizing DFA has a unique sink strongly connected component $C \subseteq Q$ (every reset word maps $Q$ into $C$); picking $q \in S \cap C$ and a reset word $u$ with $Qu = \{q\}$ gives $u^{-1}(S) = Q$, so $|u^{-1}(S)| = n$ satisfies $p^e \nmid n$ since $e > \nu_p(n)$, reducing *(b)* to *(a)*. Now work over the Artinian local ring $R = \mathbb Z / p^e \mathbb Z$ on the free module $M = (\mathbb Z / p^e \mathbb Z)^n$. Consider the ascending chain of $R$-submodules
   $$N_L := R\text{-span}\bigl\{ M_w^T \chi_S \bmod p^e : |w| \le L \bigr\} \subseteq M.$$
   Let $H_0 = \{v \in M : \mathbf 1^T v \equiv 0 \pmod{p^e}\}$. Since $\mathbf 1^T \chi_S = |S| \equiv 0 \pmod{p^e}$, we have $N_0 \subseteq H_0$.
   Track the Jordan–Hölder composition length $\ell(\cdot)$ as a $\mathbb Z$-module along the chain $N_0 \subseteq N_1 \subseteq \cdots$ while $N_L \subseteq H_0$:
   - Since $\mathbb Z / p^e \mathbb Z$ has composition length $e$, $\ell(M) = en$.
   - The linear functional $\mathbf 1^T : M \to \mathbb Z / p^e \mathbb Z$ is surjective (mapping $e_0 \mapsto 1$), so $M / H_0 \cong \mathbb Z / p^e \mathbb Z$ has length $e$ and $\ell(H_0) = e(n - 1)$.
   - Since $S \ne \varnothing$, $\chi_S$ has at least one entry equal to $1$, so $\chi_S \notin pM$ and $N_0 = R \cdot \chi_S \cong \mathbb Z / p^e \mathbb Z$ has length $\ell(N_0) = e$.
   If $N_{L+1} = N_L$, then $N_L$ is invariant under all $M_a^T$ and equals $N_\infty$; if $N_\infty \subseteq H_0$, then $|u^{-1}(S)| \equiv 0 \pmod{p^e}$ for all $u \in \Sigma^*$, contradicting *(a)*. In any strictly ascending chain $N_0 \subsetneq N_1 \subsetneq \cdots \subsetneq N_t \subseteq H_0$, each strict inclusion increases the composition length by at least $1$, so $t \le \ell(H_0) - \ell(N_0) = e(n - 2)$. Hence at some step $L \le e(n - 2) + 1$, $N_L \not\subseteq H_0$, yielding a word $w$ of length $|w| \le e(n - 2) + 1$ with $|w^{-1}(S)| \not\equiv 0 \pmod{p^e}$.
2. Again condition *(b)* reduces to *(a)* via a reset word $u$ onto $q \in S \cap C$, which gives $|u^{-1}(S)| = n$ and $p^e \nmid \binom{n}{r}$. For degree $r \ge 1$, replace $M$ by $\mathcal I_{\le r}(Q; \mathbb Z/p^e\mathbb Z)$ (composition length $e D_r(n)$), replace $\chi_S$ by $\phi_{\le r}(\chi_S)$ (which has $1$ in at least one singleton coordinate $\{s\}$ for $s \in S$ and thus generates a submodule of length $e$), and replace $\mathbf 1^T$ by the coordinate sum $\mathbf 1_r^T$ over the $\binom{Q}{r}$-block, satisfying $\mathbf 1_r^T \phi_{\le r}(\chi_A) = \binom{|A|}{r} \pmod{p^e}$. Since $\nu_p(\binom{|S|}{r}) \ge e$, $\phi_{\le r}(\chi_S) \in H_0 := \ker(\mathbf 1_r^T)$. Since $\mathbf 1_r^T$ is surjective onto $\mathbb Z/p^e\mathbb Z$ (evaluating to $1$ on $e_T$ for any $|T| = r$), $H_0$ has length $e(D_r(n) - 1)$, $N_0$ has length $e$, and any strictly ascending chain inside $H_0$ has length at most $e(D_r(n) - 2)$, giving a breaking word of length at most $e(D_r(n) - 2) + 1$.
3. Over $\mathbb Q$, on $\mathcal I_{\le 2}(Q; \mathbb Q)$ of dimension $D_2(n) = \binom{n+1}{2}$, the functional $\widetilde{\Phi}_k$ defined by $\widetilde{\Phi}_k(\phi_{\le 2}(\chi_A)) = |A|(|A| - k)$ (explicitly: $(1 - k)\sum_i v_{\{i\}} + 2\sum_{\{i<j\}} v_{\{i,j\}}$) is linear on $\mathcal I_{\le 2}(Q; \mathbb Q)$ and nonzero (since $\widetilde{\Phi}_k(\mathbf 1_{\le 2}) = n(n - k) \ne 0$). Its kernel $H_0 = \ker(\widetilde{\Phi}_k)$ has dimension $D_2(n) - 1$. Since $\phi_{\le 2}(\chi_S) \in H_0$ is nonzero, the Krylov subspace $K_L^{(2)} \subseteq H_0$ starts at dimension $1$ and can grow strictly inside $H_0$ at most $D_2(n) - 2 = \binom{n+1}{2} - 2$ times, forcing escape from $H_0$ by length at most $\binom{n+1}{2} - 1$. $\square$

*Remark (Necessity of the sink-SCC / reachability condition).* If $\mathcal A$ is synchronizing but *not* strongly connected and $S$ is disjoint from the unique sink SCC, then $\nu_p(|S|) \ge e > \nu_p(n)$ does **not** guarantee $p^e \nmid |w^{-1}(S)|$ for any $w \in \Sigma^*$. For example, on $Q = \{0, 1, 2\}$ with $a = [0, 0, 0]$ and $b = [0, 2, 1]$ ($\operatorname{rt}(\mathcal A) = 1$), the subset $S = \{1, 2\}$ satisfies $\nu_2(|S|) = 1 > 0 = \nu_2(3)$, yet $w^{-1}(S)$ is either $\{1, 2\}$ or $\varnothing$ for every $w \in \Sigma^*$, so $2 \mid |w^{-1}(S)|$ identically. Similarly, in Part (2), the hypothesis $p^e \mid \binom{|S|}{r}$ is essential so that $N_0 \subseteq H_0$ (note $\binom{|S|}{r} = 0$ when $|S| < r$, in which case $p^e \mid 0$ automatically holds). When $S$ does meet the sink SCC, Jordan–Hölder composition length cleanly yields $e(n - 2) + 1$ (recovering the classical $n - 1$ prime-modulus bound at $e = 1$, while handling prime-power divisibility such as $|S| = 4, n = 6, p = 2, e = 2$ where $e = 1$ fails because $2 \mid 6$). Verified in `src/verify_theorems.py`.
