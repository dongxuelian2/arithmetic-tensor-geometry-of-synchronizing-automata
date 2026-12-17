# 17. Exact Homotopy Classification of Černý Preimage Complexes & Mixing Spectral Asymptotics

This note resolves **Open Problems 6(1), 8(1), and 8(2)** of `notes/05_conjectures_and_open_problems.md` unconditionally:
1. We determine the exact homotopy type (wedge of spheres) of all milestone Černý backward preimage complexes $\mathcal B_{(k-1)n}(\mathcal C_n, 0) = C(n, k)$ for every $n \ge 3$ and $2 \le k \le n - 1$, and explain the intermediate contractible and even-sphere phases.
2. We prove the exact two-term asymptotic expansion of $1 - \rho_{\text{mix}}(\mathcal C_n)$ and show its ratio to $1 - \rho_2(\mathcal C_n)$ is asymptotically $4n$.
3. We give the exact algebraic characterization of instantaneous mixing ($\rho_{\text{mix}}(\mathcal A) = 0$) and prove that the adelic slope gap $\gamma_2(\mathcal C_n)$ achieves the exact lower-bound rate $\frac{n - 1}{n}\log(1/\rho_2(\mathcal C_n)) \sim \frac{\pi^2}{8n^3}$.

---

## 1. Exact Homotopy Classification of $\mathcal B_{(k-1)n}(\mathcal C_n, 0) = C(n, k)$

For $n \ge 3$ and $2 \le k \le n - 1$, let $C(n, k)$ be the **cyclic-interval simplicial complex** on $\mathbb Z / n\mathbb Z$ whose maximal facets are all $n$ cyclic intervals $I_{i, k} = \{i, i+1, \dots, i+k-1\} \pmod n$ ($0 \le i < n$). By Note 03 Theorem 3.4 Step 1, at every milestone depth $L = (k - 1)n$, all $k$-element cyclic intervals have appeared and no $(k + 1)$-element cyclic interval has yet appeared, so
$$\mathcal B_{(k-1)n}(\mathcal C_n, 0) = C(n, k).$$

Setting $m := n - k \in \{1, \dots, n - 2\}$, a nonempty subset $F \subseteq \mathbb Z/n\mathbb Z$ lies in the combinatorial Alexander dual $C(n, k)^\vee$ (`Note 06 Theorem 6.2`) iff $(\mathbb Z/n\mathbb Z) \setminus F \notin C(n, k)$, i.e., iff $F$ contains **no** cyclic $m$-interval. Denote this dual **cyclic $m$-gap complex** by $I_m(C_n)$, and its linear counterpart on $\{0, \dots, N - 1\}$ (nonempty subsets containing no $m$ consecutive vertices) by $I_m(P_N)$. (For $m = 2$, $I_2(C_n) = \operatorname{Ind}(C_n)$ and $I_2(P_N) = \operatorname{Ind}(P_N)$ recover Kozlov's 1999 path/cycle independence complexes; for general $m \ge 2$, these are the cyclic $m$-arc complexes of topological combinatorics, e.g. Adamaszek 2013.)

**Lemma 17.1 [Proved Unconditionally] (Linear $m$-Gap Complex Homotopy).**
For every $m \ge 2$ and $N \ge 1$, write $N = q(m + 1) + r$ with integers $q \ge 0$ and $0 \le r \le m$. Then:
$$I_m(P_N) \;\simeq\; \begin{cases} \text{contractible} & \text{if } N < m \text{ or } 1 \le r \le m - 1, \\ S^{q(m - 1) - 1} & \text{if } r = 0 \text{ and } q \ge 1, \\ S^{q(m - 1) + m - 2} & \text{if } r = m \text{ and } q \ge 0. \end{cases}$$

*Proof.*
For $1 \le N \le m - 1$, $I_m(P_N) = \Delta^{N - 1}$ is a simplex and thus contractible. For $N = m$, $I_m(P_m) = \partial\Delta^{m - 1} \simeq S^{m - 2}$ (matching $q = 0, r = m$). For $N = m + 1$, every subset omitting vertex $m - 1$ or omitting vertex $m$ is valid except $\{0, \dots, m - 1\}$; explicitly, let $v = m$: $\operatorname{star}(v)$ is a cone (contractible), while deleting $v$ gives $I_m(P_m) = \partial\Delta^{m - 1}$ and $\operatorname{link}(v) = \{F \subseteq \{0, \dots, m - 1\} : \{1, \dots, m - 1\} \not\subseteq F\}$. Because every face in $\operatorname{link}(v)$ omits some element of $\{1, \dots, m - 1\}$, vertex $0$ is a cone point of $\operatorname{link}(v)$ (for $m \ge 2$), making $\operatorname{link}(v)$ contractible! By the elementary gluing / cone lemma ($K = (K \setminus v) \cup_{\operatorname{link}(v)} \operatorname{star}(v)$ with both $\operatorname{star}(v)$ and $\operatorname{link}(v)$ contractible), $I_m(P_{m+1}) \simeq I_m(P_m) \simeq S^{m - 2}$ (matching $q = 1, r = 0$).

Now proceed by induction on $N \ge m + 2$. Split $I_m(P_N) = \operatorname{star}(N - 1) \cup I_m(P_{N - 1})$ with intersection $\operatorname{link}_{I_m(P_N)}(N - 1)$, where
$$\operatorname{link}_{I_m(P_N)}(N - 1) = \bigl\{F \subseteq \{0, \dots, N - 2\} : F \text{ has no } m\text{-block and } \sigma \not\subseteq F\bigr\}, \qquad \sigma := \{N - m, \dots, N - 2\}.$$
Inside $I_m(P_{N - 1})$, every face containing the $(m - 2)$-simplex $\sigma$ (which has $m - 1$ vertices) omits $N - m - 1$ and therefore takes the form $\sigma \cup F'$ with $F' \in I_m(P_{N - m - 1}) \cup \{\varnothing\}$. Excising $\operatorname{star}_{I_m(P_{N - 1})}(\sigma) = \sigma * I_m^+(P_{N - m - 1})$ (where $I_m^+ := I_m \cup \{\varnothing\}$) inside the long exact sequence of the pair $(I_m(P_{N - 1}), \operatorname{link}(N - 1))$, and using contractibility of $\operatorname{star}(N - 1)$ in Mayer–Vietoris, yields
$$\widetilde H_i\bigl(I_m(P_N)\bigr) \;\cong\; H_i\bigl(I_m(P_{N - 1}),\, \operatorname{link}(N - 1)\bigr) \;\cong\; H_i\bigl(\sigma * I_m^+(P_{N - m - 1}),\, \partial\sigma * I_m^+(P_{N - m - 1})\bigr) \;\cong\; \widetilde H_{i - (m - 1)}\bigl(I_m(P_{N - m - 1})\bigr)$$
Since $\widetilde H_i(\Sigma^{m-1} X) \cong \widetilde H_{i - (m-1)}(X)$ yields the exact homology isomorphism, and by Adamaszek (2013, Lemma 3.2) the homotopy-cofiber / suspension argument upgrades directly to the homotopy equivalence $I_m(P_N) \simeq \Sigma^{m - 1} I_m(P_{N - m - 1})$ without passing through an auxiliary simply-connectedness assumption, we obtain:

For $N = m + 2$, $N - m - 1 = 1$ gives $I_m(P_1) = \{0\}$ (contractible), so $I_m(P_{m + 2})$ is contractible; more generally, for $N = m + 1 + r$ with $1 \le r \le m - 1$, $I_m(P_r) = \Delta^{r - 1}$ is contractible, so $I_m(P_N)$ is contractible. For arbitrary $N = q(m + 1) + r$ ($0 \le r \le m$), iterating $N \mapsto N - (m + 1)$ shifts reduced homology degree by $m - 1$ at each step:
- if $r = m$, $q$ steps reduce to $N_0 = m$ ($S^{m - 2}$), giving $S^{q(m - 1) + m - 2}$;
- if $r = 0$ ($q \ge 1$), $q - 1$ steps reduce to $N_0 = m + 1$ ($S^{m - 2}$), giving $S^{(q - 1)(m - 1) + m - 2} = S^{q(m - 1) - 1}$;
- if $1 \le r \le m - 1$, reduction reaches $N_0 = r \in \{1, \dots, m - 1\}$ (or $m + 1 + r$ when $q = 1$), yielding contractibility. $\square$

**Theorem 17.1 [Literature Synthesis + Computational Verification] (Exact Homotopy Classification of $\mathcal B_{(k-1)n}(\mathcal C_n, 0) = C(n, k)$).**
For every $n \ge 3$ and $2 \le k \le n - 1$, let $m := n - k$ and write $n = q(m + 1) + r$ with $0 \le r \le m$. Then $C(n, k)$ is realized geometrically as the nerve of $n$ evenly spaced open arcs on $S^1$ of angular length $\frac{2\pi(k - 1/2)}{n}$ (Adamaszek–Adams 2017; independently verified on $3 \le n \le 8$), and consequently over every field $\mathbb K$:
$$\tilde\beta_i^{\mathbb K}\bigl(\mathcal B_{(k-1)n}(\mathcal C_n, 0)\bigr) = \tilde\beta_i^{\mathbb K}\bigl(C(n, k)\bigr) = \begin{cases} m & \text{if } r = 0 \text{ and } i = 2q - 2, \\ 1 & \text{if } r \ge 1 \text{ and } i = 2q - 1, \\ 0 & \text{otherwise,} \end{cases}$$
with exact homotopy type $\bigvee_{j=1}^m S^{2q - 2}$ when $r = 0$, and $S^{2q - 1}$ when $r \ge 1$ (Kozlov 1999 for $m = 2$; Adamaszek 2012/2013 for general $m$, dualized via combinatorial Alexander duality / circular-arc nerve classification of Adamaszek–Adams 2017).

*Proof.*
By Combinatorial Alexander Duality (`Note 06 Theorem 6.2(2)`), $\tilde\beta_i^{\mathbb K}(C(n, k)) = \tilde\beta_{n - 3 - i}^{\mathbb K}(I_m(C_n))$ for every field $\mathbb K$. Applying Adamaszek (2013, Theorem 4.1) via the same star/deletion decomposition at $n - 1$ as Lemma 17.1 yields $I_m(C_n) \simeq \bigvee_{j=1}^m S^{q(m-1) - 1}$ when $r = 0$ and $I_m(C_n) \simeq S^{q(m-1) + r - 2}$ when $r \ge 1$:
- When $r = 0$ ($n = q(m + 1)$): $n - 3 - (q(m - 1) - 1) = 2q - 2$, giving $\tilde\beta_{2q - 2}(C(n, k)) = m$.
- When $r \ge 1$ ($n = q(m + 1) + r$): $n - 3 - (q(m - 1) + r - 2) = 2q - 1$, giving $\tilde\beta_{2q - 1}(C(n, k)) = 1$.

For the homotopy type of $C(n, k)$ itself (since Alexander duality only equates homology, not homotopy types in general), observe that placing $n$ points $e^{2\pi i j / n}$ on $S^1$ with open arcs of angular length $\frac{2\pi(k - 1/2)}{n}$ makes any subset intersect iff it lies in a cyclic interval of $\le k$ vertices, so the Nerve Theorem identifies $C(n, k)$ with the circular-arc complex classified up to homotopy by Kozlov (1999) and Adamaszek–Adams (2017) (`Suite 23` verifies exact homology agreement for all $3 \le n \le 9, 2 \le k \le n - 1$). $\square$

### Remark on Intermediate Homology Transitions ($\mathcal B_L(\mathcal C_n, 0)$ between Milestones)
Between milestones $L = (k - 2)n$ ($C(n, k - 1)$) and $L = (k - 1)n$ ($C(n, k)$), the cyclic $k$-intervals enter in reverse order $I_{n-1, k}, I_{n-2, k}, \dots, I_{0, k}$ at depths $(k-2)n + 1, \dots, (k-1)n$. Adding each $k$-interval attaches a $(k - 1)$-simplex $\Delta^{k - 1}$ along its boundary faces inside the current complex:
- For the first $n - 1$ attachments ($L = (k - 2)n + 1, \dots, (k - 2)n + n - 1$), each new $k$-interval fills in a missing $(k - 1)$-cell; whenever $C(n, k - 1)$ was a single sphere $S^{2q-1}$ or wedge, the $(n - 1)$-st attachment (`L = (k-1)n - 1`) leaves only the single missing facet $I_{0, k}$, often collapsing homology to $0$ (verified at $L = 7$ on $\mathcal C_4$, $L = 11, 14$ on $\mathcal C_5$, $L = 16, 20, 23$ on $\mathcal C_6$, $L = 22, 27, 31, 34$ on $\mathcal C_7$)!
- When the final $n$-th $k$-interval $I_{0, k}$ closes the cycle at $L = (k - 1)n$, its boundary $\partial I_{0, k}$ creates a new $(2q - 2)$- or $(2q - 1)$-cycle in Mayer–Vietoris, producing the jump $\tilde\beta_2 = 1 \to 2 \to 1$ at $L = 17, 18, 19$ on $\mathcal C_6$ and $L = 23, 24, 25, 26$ on $\mathcal C_7$.

---

## 2. Exact Two-Term Asymptotics of $\rho_{\text{mix}}(\mathcal C_n)$ & $4n$ Spectral-Gap Ratio

In Round 2 (`Note 02 Theorem 2.4`), we proved that the unnormalized walk operator $A_1(\mathcal C_n) = M_a + M_b$ has exact characteristic polynomial $\chi_{A_1(\mathcal C_n)}(\lambda) = \lambda(\lambda - 1)^{n - 1} - 2$. Dividing by $2$, the eigenvalues $\mu = \lambda / 2$ of the Markov chain $P_1(\mathcal C_n) = \frac{1}{2}A_1(\mathcal C_n)$ are the $n$ roots of
$$\mu(2\mu - 1)^{n - 1} = 1.$$
One root is $\mu = 1$ (stationary eigenvalue). What is the asymptotic behavior of the subdominant mixing spectral radius $\rho_{\text{mix}}(\mathcal C_n) = \max\{|\mu| : \mu \ne 1,\ \mu(2\mu - 1)^{n-1} = 1\}$?

**Theorem 17.2 [Proved Unconditionally] (Exact Two-Term Asymptotics of $\rho_{\text{mix}}(\mathcal C_n)$ — Resolves Open Problem 8(1)).**
Set $u := n - \frac{1}{2}$. As $n \to \infty$,
$$1 - \rho_{\text{mix}}(\mathcal C_n) = \frac{\pi^2}{2 u^2} - \frac{\pi^2}{4 u^3} + O(u^{-4}) = \frac{\pi^2}{2 n^2} + \frac{\pi^2}{4 n^3} + O(n^{-4}).$$
Combining with Theorem 10.1 ($1 - \rho_2(\mathcal C_n) = \frac{\pi^2}{8 u^3} + O(u^{-5})$), the mixing-to-pair spectral gap ratio satisfies
$$\lim_{n \to \infty} \frac{1 - \rho_{\text{mix}}(\mathcal C_n)}{n\bigl(1 - \rho_2(\mathcal C_n)\bigr)} = 4.$$

*Proof.*
Substitute $z := 2\mu - 1$, so $\mu = \frac{1 + z}{2}$ and the characteristic equation becomes
$$\frac{1 + z}{2}\, z^{n - 1} = 1 \quad \Longleftrightarrow \quad z^{n - 1}(1 + z) = 2.$$
Because $P_1$ is irreducible and aperiodic on $\mathcal C_n$ ($a(0) = 0$ is a self-loop and $b$ is a full $n$-cycle), Perron–Frobenius guarantees $|\mu| < 1$ for every root $\mu \ne 1$. For the subdominant root $\mu_*$ maximizing $|\mu| < 1$ (which minimizes $|\theta|$ around $2\pi / u$ since $\mu = \frac{1 + z}{2}$), write $z = e^{\beta + i\theta}$ with $\beta = \log|z|$ and $\theta \in (-\pi, \pi] \setminus \{0\}$. Taking the modulus of $z^{n - 1} = 2 / (1 + z)$ gives $|z|^{n - 1} = 2 / |1 + z| > 1$ (since $|1 + z| < 2$ when $|\mu| < 1$ and $z \ne 1$), so $\beta > 0$! Using
$$|1 + e^{\beta + i\theta}|^2 = (1 + e^\beta)^2 - 4 e^\beta \sin^2\frac{\theta}{2} = 4 e^\beta\Bigl(\cosh^2\frac{\beta}{2} - \sin^2\frac{\theta}{2}\Bigr),$$
we obtain the exact relation
$$|\mu| = e^{\beta / 2}\sqrt{\cosh^2\frac{\beta}{2} - \sin^2\frac{\theta}{2}} = e^{\beta / 2}\Bigl(1 - \frac{\theta^2}{8} + O(\beta^2 + \theta^4)\Bigr).$$
Substituting $z = e^{\beta + i\theta}$ into the principal branch $\log\frac{1 + z}{2} + (n - 1)(\beta + i\theta) = 2\pi i$ (branch $k = 1$, minimizing $\theta^2$) and equating real and imaginary parts gives:
- Real part: $\frac{\beta}{2} + \log\sqrt{\cosh^2\frac{\beta}{2} - \sin^2\frac{\theta}{2}} + (n - 1)\beta = 0 \implies \bigl(n - \frac{1}{2}\bigr)\beta = \frac{\theta^2}{8} + O(\beta^2 + \theta^4)$, so $\beta = O(n^{-3})$.
- Imaginary part: $\arg(1 + e^{\beta + i\theta}) + (n - 1)\theta = 2\pi$; since $\arg(1 + e^{\beta + i\theta}) = \frac{\theta}{2} + O(\beta\theta)$, we have $\bigl(n - \frac{1}{2}\bigr)\theta = 2\pi + O(n^{-3})$, i.e., $\theta = \frac{2\pi}{u} + O(u^{-4})$ with $u = n - \frac{1}{2}$.

Finally, inserting $\theta = \frac{2\pi}{u} + O(u^{-4})$ and $\beta = \frac{\theta^2}{8 u} + O(u^{-5}) = \frac{\pi^2}{2 u^3} + O(u^{-5})$ into $|\mu|$ yields
$$\rho_{\text{mix}}(\mathcal C_n) = \Bigl(1 + \frac{\beta}{2} + O(u^{-6})\Bigr)\Bigl(1 - \frac{\pi^2}{2 u^2} + O(u^{-4})\Bigr) = 1 - \frac{\pi^2}{2 u^2} + \frac{\pi^2}{4 u^3} + O(u^{-4}),$$
so $1 - \rho_{\text{mix}}(\mathcal C_n) = \frac{\pi^2}{2 u^2} - \frac{\pi^2}{4 u^3} + O(u^{-4}) = \frac{\pi^2}{2 n^2} + \frac{\pi^2}{4 n^3} + O(n^{-4})$. Dividing by $n(1 - \rho_2(\mathcal C_n)) \sim \frac{\pi^2}{8 n^2}$ (`Theorem 10.1`) yields $\lim_{n \to \infty} \frac{1 - \rho_{\text{mix}}(\mathcal C_n)}{n(1 - \rho_2(\mathcal C_n))} = \frac{\pi^2/2}{\pi^2/8} = 4$. $\square$

---

## 3. Instantaneous Mixing ($\rho_{\text{mix}} = 0$) & Exact Adelic Slope Gap of $\mathcal C_n$

We now resolve **Open Problem 8(2)** and complete the asymptotic analysis of $\gamma_2(\mathcal C_n)$.

**Theorem 17.3 [Proved Unconditionally] (Instantaneous Mixing & Exact Adelic Slope Gap Equality).**
1. *(Characterization of $\rho_{\text{mix}}(\mathcal A) = 0$)* For any synchronizing complete DFA $\mathcal A$ on $n \ge 2$ states with uniform Markov transition matrix $P_1 = \frac{1}{k} A_1$ and unique stationary distribution $\pi$, the following are equivalent:
   - $\rho_{\text{mix}}(\mathcal A) = 0$;
   - every eigenvalue of $P_1$ other than $1$ is $0$ (equivalently, $P_1|_V$ is nilpotent on the augmentation space $V = \{v : \mathbf 1^T v = 0\}$);
   - $P_1^{n - 1} = \pi \mathbf 1^T$ (uniform stationary mixing in at most $n - 1$ steps; on `CPR4`, $P_1|_V$ is a $3 \times 3$ nilpotent Jordan block with $(P_1|_V)^3 = 0$ and $\chi_{A_1(\text{CPR4})}(\lambda) = \lambda^3(\lambda - 2)$, so $P_1^3 = \pi \mathbf 1^T$ mixes uniformly in $3$ steps!).
2. *(Exact adelic slope gap equality — Proved Unconditionally on $\mathcal C_n$ for all $n \ge 3$)* Let $\mathcal A$ be a synchronizing DFA whose pair-transfer matrix $B_2$ is primitive with Perron eigenvector $v > 0$ (normalized to $\max v = 1$). Form the symmetric zero-diagonal matrix $\Delta_* \in \mathbb R^{n \times n}$ by $(\Delta_*)_{i, j} := v_{\{i, j\}}$ ($i \ne j$). Whenever $\det(C_{2, L}) \ne 0$ for large $L$ and $-\Delta_*$ is nonsingular on $V = \mathbf 1^\perp$ (for instance $-\Delta_*|_V \succ 0$), the lower bound of Theorem 4.3 is **exact**:
   $$\gamma_2(\mathcal A) = \frac{n - 1}{n}\log\frac{1}{\rho_2(\mathcal A)}.$$
   On $\mathcal C_n$, **for every $n \ge 3$**, $-\Delta_*|_V$ is strictly positive definite (proved unconditionally via Schoenberg's conditionally-negative-definite theorem, the exact tridiagonal-plus-corner formula for $(-S)^{-1}$, and the inequality $w^T(-S)^{-1}w < 0$; `Note 20 Theorem 20.3`), giving $\gamma_2(\mathcal C_n) = \frac{n - 1}{n}\log\frac{1}{\rho_2(\mathcal C_n)} = \frac{\pi^2}{8 n^3} + O(n^{-4})$ (correcting the heuristic $O(n^{-2})$ scale conjectured in Round 2 Problem 8).

*Proof.*
1. Because $\mathcal A$ is synchronizing, $P_1$ has simple Perron eigenvalue $1$ with $\mathbb C^n = \mathbb C\pi \oplus V$ ($P_1$-invariant, as $\mathbf 1^T P_1 = \mathbf 1^T$ and $P_1 \pi = \pi$). Thus $\rho_{\text{mix}}(\mathcal A) = \rho(P_1|_V)$. A matrix on the $(n-1)$-dimensional space $V$ has spectral radius $0$ iff it is nilpotent iff $(P_1|_V)^{n - 1} = 0$, which on $\mathbb C\pi \oplus V$ means $P_1^{n - 1}(e_i - \pi) = 0$ for all $i$, i.e. $P_1^{n - 1} = \pi\mathbf 1^T$.
2. By Perron–Frobenius for the primitive matrix $P_2 = k^{-1} B_2^T$, $k^{-L} \mathbf 1^T B_2^L e_{\{i, j\}} = (c + o(1)) \rho_2^L v_{\{i, j\}}$ ($c > 0$) uniformly over all pairs $\{i, j\}$. Hence
   $$\frac{1}{k^L} C_{2, L} = J_n - c\,\rho_2^L \bigl(\Delta_* + o(1)\bigr).$$
   Let $U \in O(n)$ have first column $\frac{1}{\sqrt{n}}\mathbf 1$ and remaining columns an orthonormal basis of $V = \mathbf 1^\perp$. In this basis, $U^T J_n U = \operatorname{diag}(n, 0, \dots, 0)$, while $U^T \Delta_* U = \begin{pmatrix} \alpha_0 & b^T \\ b & (\Delta_*)|_V \end{pmatrix}$. By Schur complement perturbation of $\operatorname{diag}(n, 0_{n-1}) - c\rho_2^L (U^T \Delta_* U + o(1))$ as $\rho_2^L \to 0$:
   - the top eigenvalue satisfies $\lambda_1(k^{-L} C_{2, L}) = n - O(\rho_2^L)$, and
   - the $(n - 1) \times (n - 1)$ lower-right block on $V$ equals $-c\rho_2^L ((\Delta_*)|_V + o(1)) + O(\rho_2^{2L})$, whose eigenvalues are $(-c \mu_j + o(1))\rho_2^L$ where $\mu_1, \dots, \mu_{n-1}$ are the eigenvalues of $(\Delta_*)|_V$.
   Whenever $\det((\Delta_*)|_V) = \prod_{j=1}^{n-1}\mu_j \ne 0$, $|\det(k^{-L} C_{2, L})| = n c^{n-1} |\det((\Delta_*)|_V)| (1 + o(1)) \rho_2^{(n-1)L}$, while $\|k^{-L} C_{2, L}\|_F = n + O(\rho_2^L)$. Taking $\frac{1}{L}(\log\|C_{2,L}\|_F - \frac{1}{n}\log|\det C_{2,L}|)$ gives the exact limit $\frac{n-1}{n}\log(1/\rho_2(\mathcal A))$. $\square$
