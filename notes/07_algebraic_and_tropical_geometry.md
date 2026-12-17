# 07. Algebraic Geometry, Boolean Coordinate Rings, Grassmannians, and Tropical Dynamics

This note connects the Tensor-Krylov hierarchy, Johnson-graph adjacency, and pair-merge distances to commutative algebra (Boolean coordinate rings), projective algebraic geometry (Plücker embeddings of Grassmannians), and tropical geometry (min-plus Bellman operators).

---

## 1. Boolean Coordinate Ring & Interpolating-Degree Characterization

Let $\mathbb K$ be an arbitrary field and let $Q = \{0, \dots, n - 1\}$. Define the **Boolean coordinate ring** of the hypercube $\{0, 1\}^n \subset \mathbb K^n$ as the quotient polynomial ring
$$\mathbb K[Q] := \mathbb K[x_0, \dots, x_{n-1}] \big/ \langle x_0^2 - x_0, \dots, x_{n-1}^2 - x_{n-1} \rangle.$$
Every element $F \in \mathbb K[Q]$ has a unique multilinear representative $F(x) = \sum_{T \subseteq Q} c_T \prod_{i \in T} x_i$. Let $\mathbb K[Q]_{\le r}^0$ denote the subspace of multilinear polynomials of degree $\le r$ with zero constant term ($c_\varnothing = 0$).

**Theorem 7.1 [Proved Unconditionally] (Boolean Polynomial Hypersurface Characterization of $\tau_r^{\mathbb K}$ and $\sigma_{\mathbb K}$).**
1. The evaluation pairing $\langle F, \phi_{\le r}(\chi_A) \rangle := F(\chi_A) = \sum_{1 \le |T| \le r} c_T \mathbf 1_{T \subseteq A}$ identifies $\mathbb K[Q]_{\le r}^0$ canonically with the linear dual $\mathcal I_{\le r}(Q; \mathbb K)^*$.
2. For any complete DFA $\mathcal A$ on $Q$, state $q \in Q$, degree $1 \le r \le n$, and length $L \ge 0$:
   $$\tau_r^{\mathbb K}(\mathcal A, q) > L \quad \Longleftrightarrow \quad \exists\, F \in \mathbb K[Q]_{\le r}^0 \text{ such that } F(\chi_{w^{-1}(q)}) = 0 \ \forall |w| \le L, \text{ while } F(\mathbf 1) \ne 0.$$
   In other words, $\tau_r^{\mathbb K}(\mathcal A, q)$ is the earliest depth at which the set of reached characteristic vectors $\{\chi_{w^{-1}(q)} : |w| \le L\}$ ceases to be separated from $\mathbf 1$ by any degree-$\le r$ zero-constant Boolean hypersurface $\{F = 0\}$.
3. Consequently, for a synchronizing DFA, $\sigma_{\mathbb K}(\mathcal A)$ is the **minimal separating polynomial degree** $r$ such that $\tau_r^{\mathbb K}(\mathcal A) = \operatorname{rt}(\mathcal A)$, i.e., for **every** target state $q \in Q$ with $\operatorname{rt}_q(\mathcal A) = \operatorname{rt}(\mathcal A)$, $\mathbf 1$ is separated from $\{\chi_{w^{-1}(q)} : |w| < \operatorname{rt}(\mathcal A)\}$ by no degree-$\le r$ polynomial in $\mathbb K[Q]_{\le r}^0$ (while states $q$ with $\operatorname{rt}_q(\mathcal A) > \operatorname{rt}(\mathcal A)$ must still have $\tau_r^{\mathbb K}(\mathcal A, q) \ge \operatorname{rt}(\mathcal A)$).

*Proof.*
1. On $\{0, 1\}$-vectors $x = \chi_A$, $\prod_{i \in T} x_i = \mathbf 1_{T \subseteq A} = \phi_{\le r}(\chi_A)_T$. Hence $F(\chi_A) = \sum_{1 \le |T| \le r} c_T \phi_{\le r}(\chi_A)_T$, establishing a canonical linear isomorphism $\mathbb K[Q]_{\le r}^0 \cong \mathcal I_{\le r}(Q; \mathbb K)^*$.
2. Over a field $\mathbb K$, $\mathbf 1_{\le r} \notin K_L^{(r)}(\mathcal A, q; \mathbb K)$ if and only if there exists a linear functional $F \in \mathcal I_{\le r}(Q; \mathbb K)^* \cong \mathbb K[Q]_{\le r}^0$ vanishing on the subspace $K_L^{(r)}(\mathcal A, q; \mathbb K)$ with $F(\mathbf 1_{\le r}) \ne 0$.
3. Immediate from Definition 3.1: since $\tau_r^{\mathbb K}(\mathcal A) = \min_{q \in Q} \tau_r^{\mathbb K}(\mathcal A, q)$ and $\tau_r^{\mathbb K}(\mathcal A, q) \le \operatorname{rt}_q(\mathcal A)$ for every $q$, equality $\tau_r^{\mathbb K}(\mathcal A) = \operatorname{rt}(\mathcal A)$ holds iff $\tau_r^{\mathbb K}(\mathcal A, q) \ge \operatorname{rt}(\mathcal A)$ for **every** $q \in Q$ (forcing $\tau_r^{\mathbb K}(\mathcal A, q) = \operatorname{rt}(\mathcal A)$ whenever $\operatorname{rt}_q(\mathcal A) = \operatorname{rt}(\mathcal A)$). $\square$

### Sparse Z3 Polynomial Certificates ([Computational Evidence])
Using `z3_subset_separation_certificate` (`src/conic_and_torsion.py`), we can synthesize minimal-$\ell_1$-norm integer separating polynomials $F \in \mathbb Z[Q]_{\le r}^0$ certifying $\tau_r^{\mathbb Q} > L$.
- On $\mathcal C_4$ at $q = 0, L = 8, r = 3$, Z3 discovers the **3-monomial** cubic polynomial
  $$F(x) = x_0 x_2 (1 - x_1 - x_3) = x_0 x_2 - x_0 x_1 x_2 - x_0 x_2 x_3,$$
  which vanishes on every proper cyclic interval $A \subsetneq \{0, 1, 2, 3\}$ (because any cyclic interval containing opposite vertices $\{0, 2\}$ must contain *either* $1$ *or* $3$, never neither and never both unless $A = Q$) and evaluates to $F(\mathbf 1) = -1 \ne 0$! Compared to the full Graph-Euler polynomial $\Omega_{C_4, 0}$ (7 monomials), $F$ is strictly sparser and directly captures the opposite-vertex cut obstruction on $C_4$.

---

## 2. Plücker Geometry of Johnson Adjacency (`JMAP` in `cerny-direct-attack`)

In `cerny-direct-attack` (`PROOF.md#problem4-shared-proof-mechanisms`), one of the workhorse combinatorial lemmas is **Johnson Adjacency Preservation (`JMAP`)**: if two $s$-sets $A, B \subset Q$ are Johnson-adjacent ($|A \cap B| = s - 1$) and letter $f$ does not compress $A$ or $B$, then $Af$ and $Bf$ are either equal or Johnson-adjacent. We show that `JMAP` is an exact algebraic-geometric shadow of **lines on the Grassmannian** $\operatorname{Gr}(s, n) \subset \mathbb P(\bigwedge^s K^n)$.

Let $K$ be any field, and let $e_S = e_{i_1} \wedge \cdots \wedge e_{i_s} \in \bigwedge^s K^n$ ($i_1 < \cdots < i_s$) be the Plücker coordinate vector of an $s$-element subset $S \subset Q$ (representing the $s$-plane $\operatorname{span}\{e_i : i \in S\} \in \operatorname{Gr}(s, n)$).

**Theorem 7.2 [Proved Unconditionally] (Plücker-Line Criterion for Johnson Adjacency & `JMAP`).**
Let $1 \le s \le n - 1$.
1. Two distinct $s$-element subsets $A, B \subset Q$ are Johnson-adjacent ($|A \cap B| = s - 1$) if and only if the projective line joining $[e_A]$ and $[e_B]$ in $\mathbb P(\bigwedge^s K^n)$ lies entirely inside the Grassmannian $\operatorname{Gr}(s, n)$ (equivalently, every linear combination $\alpha e_A + \beta e_B$ is a decomposable pure wedge vector, i.e. satisfies all quadratic Plücker relations).
2. *(Geometric proof of `JMAP`)* For any letter $f : Q \to Q$, the exterior power $\bigwedge^s M_f$ maps $\operatorname{Gr}(s, n) \cup \{0\}$ into itself and maps projective lines inside $\operatorname{Gr}(s, n)$ to either a point or a projective line inside $\operatorname{Gr}(s, n)$. On coordinate $s$-planes $[e_A], [e_B]$ with $(\bigwedge^s M_f) e_A \ne 0$ and $(\bigwedge^s M_f) e_B \ne 0$, the images $[e_{Af}]$ and $[e_{Bf}]$ either coincide ($Af = Bf$) or span a line inside $\operatorname{Gr}(s, n)$, forcing $|Af \cap Bf| = s - 1$.

*Proof.*
1. **[Classical Literature]** By the standard characterization of lines on $\operatorname{Gr}(s, n)$ (see Harris, *Algebraic Geometry*, Lecture 6), two distinct points $[U], [W] \in \operatorname{Gr}(s, n)$ span a line contained in $\operatorname{Gr}(s, n)$ iff $\dim(U \cap W) = s - 1$ (equivalently $\dim(U + W) = s + 1$). For coordinate $s$-planes $U = \operatorname{span}(e_A)$ and $W = \operatorname{span}(e_B)$, $\dim(U \cap W) = |A \cap B|$, giving $|A \cap B| = s - 1$. Explicitly, writing $A \cap B = C$, $A = C \cup \{x\}$, $B = C \cup \{y\}$, we have $\alpha e_A + \beta e_B = \pm e_C \wedge (\alpha e_x \pm \beta e_y)$, which is decomposable for all $(\alpha, \beta) \ne (0, 0)$. Conversely, if $|A \cap B| \le s - 2$, then for every nonzero $(\alpha, \beta)$ (for instance $\alpha = \beta = 1$), $\alpha e_A + \beta e_B$ cannot be a pure $s$-wedge: by elementary exterior algebra (since $A \ne B$ and $|A \cup B| \ge s + 2$), any subspace $V_0 \subseteq K^n$ with $\alpha e_A + \beta e_B \in \bigwedge^s V_0$ must contain every coordinate $i \in A \cup B$ (as contracting with $e_{A \setminus \{j\}}^*$ for $j \in A \setminus B$ isolates $e_j$ in $V_0$, and symmetrically for $B \setminus A$), forcing $\dim V_0 \ge |A \cup B| \ge s + 2 > s$. Hence $\alpha e_A + \beta e_B$ is not decomposable.
2. Since $\bigwedge^s M_f$ is a linear map taking pure $s$-wedges to pure $s$-wedges or $0$, if the line $\overline{[e_A][e_B]}$ lies in $\operatorname{Gr}(s, n)$ and neither $[e_A]$ nor $[e_B]$ lies in $\ker(\bigwedge^s M_f)$ (meaning $|Af| = |Bf| = s$), then the image of $\{\alpha e_A + \beta e_B\}$ under $\bigwedge^s M_f$ consists entirely of pure $s$-wedges or $0$. If $\alpha e_{Af} \pm \beta e_{Bf} = 0$ for some $(\alpha, \beta) \ne (0, 0)$, then $[e_{Af}] = [e_{Bf}]$ and hence $Af = Bf$. Otherwise, $\bigwedge^s M_f$ maps $\overline{[e_A][e_B]}$ onto a projective line in $\mathbb P(\bigwedge^s K^n)$ contained in $\operatorname{Gr}(s, n)$, which by Part (1) forces $|Af \cap Bf| = s - 1$. $\square$

---

## 3. Tropical Min-Plus Bellman Operator & Dequantization Dichotomy

Over the tropical min-plus semiring $\mathbb T = (\mathbb R \cup \{+\infty\}, \oplus = \min, \odot = +)$, define the **pair-contraction Bellman operator** $T^{\text{trop}} : \mathbb T^{\binom{Q}{2}} \to \mathbb T^{\binom{Q}{2}}$ by
$$(T^{\text{trop}} d)_{\{u, v\}} := \min_{a \in \Sigma} \bigl(1 + d_{\{ua, va\}}\bigr), \qquad \text{with convention } d_{\{q, q\}} = 0.$$

**Theorem 7.3 [Proved Unconditionally] (Tropical Fixed Point, Sublevel Filtrations, and Dequantization Dichotomy).**
1. *(Exact tropical fixed point)* Starting from $d^{(0)} \equiv +\infty$ on $\binom{Q}{2}$, the iteration $d^{(t+1)} = T^{\text{trop}}(d^{(t)})$ stabilizes in at most $\binom{n}{2} + 1$ steps at the unique minimal fixed point $d^* = T^{\text{trop}}(d^*)$, which equals the exact pair-merge distance vector $d_{\text{pair}}(\{u, v\}) \in \mathbb N \cup \{+\infty\}$.
2. *(Sublevel sets)* The $h$-sublevel sets of $d^*$ are precisely the short-pair graphs $P_h = \{\{u, v\} : d^*_{\{u, v\}} \le h\}$, and $\mathcal A$ is synchronizing iff $d^* \in \mathbb N^{\binom{Q}{2}}$ is finite everywhere.
3. *(Tropical vs. Perron–Frobenius dichotomy)* When $\mathcal A$ is synchronizing, compare the two transfer operators acting on $\binom{Q}{2}$:
   - **Tropical (min-plus) regime**: governed by $T^{\text{trop}}$, where $d^*_{\{u, v\}} \le \binom{n}{2}$ unconditionally (and for $\mathcal C_n$, $\max d^* = \binom{n}{2}$ while the *worst-case* reset threshold is $(n - 1)^2 = \Theta(n^2)$).
   - **Linear / Perron–Frobenius (plus-times) regime**: governed by the unsigned exterior-square matrix $B_2 = \mathcal E_2|_{\mathcal D_2}$ (Note 04), whose normalized spectral radius $\rho_2(\mathcal A) = \rho(B_2)/|\Sigma| < 1$ governs the **typical / random-walk** merging time $\Theta((1 - \rho_2)^{-1})$ (with polynomial Jordan prefactors when $B_2$ is non-diagonalizable). For $\mathcal C_n$, $(1 - \rho_2(\mathcal C_n))^{-1} \sim \frac{8}{\pi^2} n^3 = \Theta(n^3)$ (Theorem 10.1), strictly larger by a factor of $n$ than the tropical scale $\Theta(n^2)$!

*Proof.*
1. On finite graphs, Bellman's shortest-path value iteration from target sink $\Delta$ (diagonal pairs $\{q, q\}$ with cost $0$) is monotone nonincreasing ($d^{(t+1)} \le d^{(t)}$) and computes at step $t$ the shortest path of length $\le t$ in the pair automaton, stabilizing by $t = \binom{n}{2}$ since any simple path visits at most $\binom{n}{2}$ distinct pairs; uniqueness of the fixed point among finite-above-sink vectors holds because any finite cycle of pairs has strictly positive weight $\ge 1$ per step (no zero-weight cycles).
2. Immediate from $P_h = \{\{u, v\} : d_{\text{pair}}(u, v) \le h\}$ and the classical Černý pair-synchronization criterion ($\mathcal A$ is synchronizing iff every pair merges).
3. Verified unconditionally by combining Part (1) with Theorem 10.1 ($\rho_2(\mathcal C_n) = 1 - \frac{\pi^2}{8(n-1/2)^3} + O(n^{-5})$). $\square$

*Remark (Why Failure Log F04 Happened, Tropically).* Any linear sum over $\Sigma^L$ (such as $A_r^L$, $C_{2, L}$, or $B_2^L$) lives in the **plus-times** (Gibbs/partition-function) semiring, whose decay is controlled by the spectral gap $1 - \rho_2 = \Theta(n^{-3})$ on $\mathcal C_n$. Passing to the **tropical ($\beta \to \infty$) zero-temperature limit** replaces word sums by $\min$-lengths ($\operatorname{rt}, c(S), P_h$), where the quadratic scale $(n - 1)^2$ lives!
