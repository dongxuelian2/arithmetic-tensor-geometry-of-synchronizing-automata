# 04. Exterior-Square Positivity, Fiber Norms, and the Adelic Slope Gap

In `notes/foundations.md` (§2, §4), the exterior-power characterization $\operatorname{rank}(M_w) = 1 \iff \bigwedge^2 M_w = 0$ hits an immediate cancellation obstruction: sums $\sum_{w \in \Sigma^L} \bigwedge^r M_w$ can cancel due to signs $\pm 1$, so vanishing of an aggregate matrix does not certify synchronization. In this note, we eliminate the sign obstruction by squaring $(\bigwedge^r M_w)^{\otimes 2}$, connect its trace to elementary symmetric polynomials of preimage fiber sizes, and define an **adelic slope gap** $\gamma_2(\mathcal A)$ for the co-synchronization matrix $C_{2, L}$.

---

## 1. Sign-Free Exterior-Square Representation

Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n$ states with $|\Sigma| = k \ge 1$. For $1 \le r \le n$, consider the standard wedge basis $\{e_S : S \in \binom{Q}{r}\}$ of $\bigwedge^r \mathbb Z^n$, where $e_S = e_{s_1} \wedge \cdots \wedge e_{s_r}$ for $S = \{s_1 < \cdots < s_r\}$. Define the **diagonal subspace**
$$\mathcal D_r := \operatorname{span}_{\mathbb Z}\bigl\{ e_S \otimes e_S : S \in \tbinom{Q}{r} \bigr\} \subset \bigl(\bigwedge^r \mathbb Z^n\bigr)^{\otimes 2},$$
and the **exterior-square transfer operator**
$$\mathcal E_r := \sum_{a \in \Sigma} \bigl(\bigwedge^r M_a\bigr)^{\otimes 2}, \qquad \mathcal E_r^L = \sum_{w \in \Sigma^L} \bigl(\bigwedge^r M_w\bigr)^{\otimes 2}.$$

**Theorem 4.1 [Proved Unconditionally] (Sign-Free Exterior-Square Positivity & Spectral Synchronization).**
1. The diagonal subspace $\mathcal D_r$ is invariant under $\mathcal E_r$, and the restriction $B_r := \mathcal E_r|_{\mathcal D_r}$ is a **nonnegative integer matrix** of size $\binom{n}{r} \times \binom{n}{r}$ whose $(T, S)$-entry equals the number of letters $a \in \Sigma$ mapping $S$ injectively onto $T$ ($Sa = T$ and $|Sa| = r$).
2. Under the natural exterior-to-tensor embedding $\bigwedge^r \mathbb Z^n \hookrightarrow (\mathbb Z^n)^{\otimes r}$, $\mathcal E_r$ embeds equivariantly into $A_{2r} = \sum_{a \in \Sigma} M_a^{\otimes 2r}$.
3. Let $\rho_2(\mathcal A) := \rho(B_2) / |\Sigma|$ be the normalized spectral radius of $B_2$. Then $\mathcal A$ is synchronizing if and only if $\rho_2(\mathcal A) < 1$ (equivalently, $B_2$ is nilpotent or has spectral radius strictly less than $|\Sigma|$—in fact, since $B_2$ is an integer matrix with column sums $\le |\Sigma|$, $\rho_2(\mathcal A) < 1 \iff$ no nonempty subset of pairs is closed with column sum $|\Sigma|$ on all its pairs $\iff$ every pair can be merged).

*Proof.*
1. For any word $w$ and $r$-subset $S$, $(\bigwedge^r M_w) e_S = 0$ if $|Sw| < r$, and $\varepsilon(w, S) e_{Sw}$ with $\varepsilon(w, S) \in \{\pm 1\}$ if $|Sw| = r$. Therefore,
   $$\bigl(\bigwedge^r M_w\bigr)^{\otimes 2} (e_S \otimes e_S) = \begin{cases} 0 & |Sw| < r, \\ \varepsilon(w, S)^2\, e_{Sw} \otimes e_{Sw} = e_{Sw} \otimes e_{Sw} & |Sw| = r. \end{cases}$$
   Signs cancel identically! Summing over $a \in \Sigma$ shows $\mathcal E_r(\mathcal D_r) \subseteq \mathcal D_r$ and $(B_r)_{T, S} = \#\{a \in \Sigma : Sa = T,\ |T| = r\} \ge 0$.
2. The alternating projection/embedding $e_{s_1}\wedge\cdots\wedge e_{s_r} \mapsto \sum_{\pi \in S_r} \operatorname{sgn}(\pi) e_{s_{\pi(1)}} \otimes \cdots \otimes e_{s_{\pi(r)}}$ intertwines $\bigwedge^r M_a$ with $M_a^{\otimes r}$. Squaring sends $(\bigwedge^r M_a)^{\otimes 2}$ into $M_a^{\otimes 2r}$, intertwining $\mathcal E_r$ with $A_{2r}$.
3. Notice that $\mathbf 1^T B_2^L e_{\{u, v\}} = \#\{w \in \Sigma^L : \delta(u, w) \ne \delta(v, w)\}$ counts length-$L$ words that fail to merge $\{u, v\}$. If $\mathcal A$ is synchronizing, let $w_0$ be a reset word of length $L_0$; then every word contains $w_0$ with positive probability on blocks of length $L_0$, so $\mathbf 1^T B_2^{m L_0} \le (k^{L_0} - 1)^m \mathbf 1^T$ entrywise, forcing $\rho(B_2) \le (k^{L_0} - 1)^{1/L_0} < k$, i.e., $\rho_2(\mathcal A) < 1$. Conversely, if $\rho(B_2) < k$, then $k^{-L} \mathbf 1^T B_2^L \mathbf 1 \to 0$ as $L \to \infty$, so for sufficiently large $L$, $\mathbf 1^T B_2^L \mathbf 1 < k^L$, meaning at least one word $w \in \Sigma^L$ merges ALL pairs $\{u, v\} \in \binom{Q}{2}$ simultaneously and is therefore a synchronizing word. $\square$

---

## 2. Elementary Symmetric Fiber Norm Identity

**Theorem 4.2 [Proved Unconditionally] (Elementary Symmetric Fiber Norm Identity).**
For every word $w \in \Sigma^*$ and $1 \le r \le n$, let $f_q(w) := |w^{-1}(\{q\})|$ be the preimage fiber sizes of $w$. Then
$$\bigl\|\bigwedge^r M_w\bigr\|_F^2 = e_r\bigl(f_0(w), f_1(w), \dots, f_{n-1}(w)\bigr) = \sum_{0 \le q_1 < \cdots < q_r < n} f_{q_1}(w)\cdots f_{q_r}(w),$$
where $e_r$ is the $r$-th elementary symmetric polynomial. Summing over all words of length $L$ gives
$$\sum_{w \in \Sigma^L} e_r\bigl(f_0(w), \dots, f_{n-1}(w)\bigr) = \mathbf 1^T B_r^L \mathbf 1.$$
In particular, $w$ is synchronizing if and only if $e_2(f_0(w), \dots, f_{n-1}(w)) = 0$.

*Proof.*
In the standard basis $\{e_S : |S| = r\}$, every column of $\bigwedge^r M_w$ is either $0$ or $\pm e_T$, so $\|\bigwedge^r M_w\|_F^2 = \operatorname{Tr}\bigl((\bigwedge^r M_w)^T (\bigwedge^r M_w)\bigr)$ counts the number of $r$-subsets $S \in \binom{Q}{r}$ such that $|Sw| = r$, i.e., $w$ is injective on $S$. An $r$-subset $S$ is mapped injectively into $Q$ by $w$ iff it selects one element from each of $r$ distinct nonempty fibers $w^{-1}(\{q_1\}), \dots, w^{-1}(\{q_r\})$ with $q_1 < \cdots < q_r$. The number of such $r$-subsets is precisely $\sum_{q_1 < \cdots < q_r} \prod_{j=1}^r f_{q_j}(w) = e_r(f_0(w), \dots, f_{n-1}(w))$. Summing over $w \in \Sigma^L$, each pair $(w, S)$ with $|Sw| = r$ contributes $1$ to $\mathbf 1^T B_r^L \mathbf 1$ by Theorem 4.1(1). $\square$

---

## 3. The Adelic Slope Gap of $C_{2, L}$

Recall the co-synchronization matrix $C_{2, L} = \sum_{w \in \Sigma^L} M_w^T M_w \in \mathbb Z^{n \times n}$. Notice that $(C_{2, L})_{i, j} = \#\{w \in \Sigma^L : \delta(i, w) = \delta(j, w)\}$ counts words merging $i$ and $j$, so:
- $\operatorname{Tr}(C_{2, L}) = n k^L$, while $\mathbf 1^T C_{2, L} \mathbf 1 = \sum_{w \in \Sigma^L} \sum_{q \in Q} f_q(w)^2 = n^2 k^L - 2 \mathbf 1^T B_2^L \mathbf 1$.
- Every off-diagonal entry satisfies $k^L - (C_{2, L})_{i, j} = \mathbf 1^T B_2^L e_{\{i, j\}} \le C L^{m - 1} (k \rho_2)^L$, where $m \le \binom{n}{2}$ is the maximal Jordan block size of $B_2$ on the spectral circle $|\lambda| = k\rho_2$ (and $C > 0$ is a constant independent of $L$).

When $\det(C_{2, L}) \ne 0$, the product of the Smith invariant factors $d_1 \mid \cdots \mid d_n$ of $C_{2, L}$ is $|\det C_{2, L}|$, so the arithmetic-geometric comparison between Frobenius norm and determinant (Theorem 1.1 / Proposition 1.1) motivates the **adelic slope gap**:
$$\gamma_2(\mathcal A) := \liminf_{L \to \infty} \frac{1}{L}\left(\log \|C_{2, L}\|_F - \frac{1}{n}\log |\det C_{2, L}|\right).$$

**Theorem 4.3 [Proved Unconditionally] (Adelic Slope Gap Criterion).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n \ge 2$ states with $|\Sigma| = k \ge 1$.
1. If $\mathcal A$ is a permutation automaton (every $a \in \Sigma$ is bijective), then $C_{2, L} = k^L I_n$ for all $L \ge 0$, so $\det(C_{2, L}) = k^{nL}$, $\|C_{2, L}\|_F = \sqrt{n} k^L$, and $\gamma_2(\mathcal A) = 0$.
2. If $\mathcal A$ is synchronizing and $C_{2, L}$ is nonsingular for sufficiently large $L$ (for instance, whenever $\mathcal A$ has at least one permutation letter, by Theorem 2.5(1)), then $\rho_2(\mathcal A) > 0$ and
   $$\gamma_2(\mathcal A) \ge \frac{n - 1}{n}\log\frac{1}{\rho_2(\mathcal A)} > 0.$$

*Proof.*
1. Immediate from $M_w^T M_w = I_n$ for every $w \in \Sigma^L$.
2. First observe that nonsingularity of $C_{2, L}$ for large $L$ forces $\rho_2(\mathcal A) > 0$: if $\rho_2(\mathcal A) = 0$, then the $\binom{n}{2} \times \binom{n}{2}$ matrix $B_2$ is nilpotent, so $B_2^L = 0$ for all $L \ge \binom{n}{2}$. Hence every word of length $L \ge \binom{n}{2}$ merges every pair of states, giving $C_{2, L} = k^L J_n$ of rank $1 < n$, a contradiction.
   Now write $C_{2, L} = k^L J_n - \Delta_L$, where $J_n = \mathbf 1 \mathbf 1^T$ is the all-ones matrix and $(\Delta_L)_{i, j} = \#\{w \in \Sigma^L : \delta(i, w) \ne \delta(j, w)\}$ for $i \ne j$ (and $0$ on the diagonal). Let $m \le \binom{n}{2}$ be the maximal Jordan block size of $B_2$ associated with eigenvalues of modulus $k\rho_2(\mathcal A) > 0$. By the Jordan normal form of $B_2^L$, there exists a constant $C_1 > 0$ (independent of $L$) such that for all $L \ge 1$,
   $$\sum_{i < j} (\Delta_L)_{i, j} = \mathbf 1^T B_2^L \mathbf 1 \le C_1 L^{m - 1} (k\rho_2)^L.$$
   Because $\Delta_L$ is symmetric with zero diagonal and nonnegative entries, $\|\Delta_L\|_2 \le \|\Delta_L\|_F \le \sqrt{2}\sum_{i < j} (\Delta_L)_{i, j} \le \sqrt{2} C_1 L^{m - 1} (k\rho_2)^L$.
   Since $k^L J_n$ is real symmetric with eigenvalues $(n k^L, 0, \dots, 0)$, Weyl's eigenvalue perturbation theorem for symmetric matrices bounds the eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n > 0$ of $C_{2, L}$ by:
   $$\lambda_1(C_{2, L}) \le n k^L + \|\Delta_L\|_2 = n k^L \bigl(1 + O(L^{m - 1}\rho_2^L)\bigr), \qquad \lambda_j(C_{2, L}) \le \|\Delta_L\|_2 \le \sqrt{2} C_1 L^{m - 1} (k\rho_2)^L \quad (2 \le j \le n).$$
   Multiplying gives (for sufficiently large $L$)
   $$|\det C_{2, L}| = \prod_{j=1}^n \lambda_j(C_{2, L}) \le C_2\, L^{(n - 1)(m - 1)} k^{nL} \rho_2^{(n - 1)L}$$
   for a constant $C_2 > 0$ independent of $L$. Meanwhile, $\|C_{2, L}\|_F \ge \lambda_1(C_{2, L}) \ge \frac{1}{n}\mathbf 1^T C_{2, L} \mathbf 1 = n k^L - \frac{2}{n}\mathbf 1^T B_2^L \mathbf 1 = n k^L \bigl(1 - O(L^{m - 1}\rho_2^L)\bigr)$. Therefore,
   $$\frac{1}{L}\left(\log \|C_{2, L}\|_F - \frac{1}{n}\log|\det C_{2, L}|\right) \ge \frac{n - 1}{n}\log\frac{1}{\rho_2(\mathcal A)} - \frac{(n - 1)(m - 1)\log L + O(1)}{n L} \longrightarrow \frac{n - 1}{n}\log\frac{1}{\rho_2(\mathcal A)}$$
   as $L \to \infty$, since $\frac{\log L}{L} \to 0$ and $\rho_2(\mathcal A) < 1$ (Theorem 4.1(3)). $\square$

---

## 4. Computational Scaling of $1 - \rho_2(\mathcal C_n)$ and $C_{2, L}$ Smith Factors

From `experiments/results/cerny_spectrum.json`:
1. **[Computational Evidence] Cubic Spectral Gap Scaling for $\mathcal C_n$**:
   Across $n = 3, \dots, 24$, $1 - \rho_2(\mathcal C_n)$ decreases monotonically and satisfies $n^3(1 - \rho_2(\mathcal C_n)) \approx 1.315$ at $n = 24$ (from $2.1696$ at $n = 3$, $1.6137$ at $n = 6$, $1.4436$ at $n = 10$, $1.3323$ at $n = 20$, $1.3150$ at $n = 24$).
   - *Heuristic explanation*: In the random walk on pairs $\{u, v\}$ in $\mathcal C_n$, the cyclic gap $d = (v - u) \bmod n \in \{1, \dots, n - 1\}$ stays invariant unless one of the two states lies at $n - 1$ (which occurs at rate $\Theta(1/n)$) and letter $a$ is applied, shifting $d$ by $\pm 1$ (or merging at $d \in \{1, n - 1\}$). A random walk on $\{1, \dots, n - 1\}$ with step rate $\Theta(1/n)$ has effective diffusion constant $D_{\text{eff}} = \Theta(1/n)$, so the principal Dirichlet eigenvalue on an interval of length $n$ scales as $D_{\text{eff}}(\pi / n)^2 = \Theta(1/n^3)$.
   - Interestingly, comparing extremal benchmarks at fixed $n$:
     - `Cerny_4` ($\rho_2 = 0.970857$) vs `CPR4` ($\rho_2 = 0.978767$): `CPR4` has a *smaller* spectral gap than $\mathcal C_4$ at the same reset threshold $9$.
     - `Cerny_6` ($\rho_2 = 0.992529$) vs `Kari6` ($\rho_2 = 0.995067$): `Kari6` has a *smaller* spectral gap than $\mathcal C_6$ at the same reset threshold $25$.

2. **[Computational Evidence] Smith Factors of $C_{2, L}(\mathcal C_n)$**:
   For $n = 3, 4, 5$ and $L = 1, \dots, 8$, $\operatorname{SNF}(C_{2, L}(\mathcal C_n))$ has almost all invariant factors equal to $1$ (or small powers of $2$ or $3$), while the last invariant factor $d_n$ grows exponentially (e.g., for $n = 4, L = 8$: $\operatorname{SNF} = [1, 1, 1, 2098353513]$), and the exact matrix adelic loss stays well below our sharpened bound $\lambda \log\|C_{2, L}\|_F - \frac{\lambda}{2}\log n$ (e.g., $1.317 < 5.677 < 6.370$ at $n = 4, L = 8, \lambda = 1$).
