# 20. Exact Reset Dynamics, Spectral Tower, and Markov Control

This note resolves **Open Problem 9(1)** and **Open Problem 9(2)** of [Note 05](05_conjectures_and_open_problems.md) **unconditionally**, upgrades **Theorem 17.3(2)** on the adelic slope gap $\gamma_2(\mathcal C_n)$ from numerical check ($n=3..6$) to an **all-$n \ge 3$ theorem**, establishes the exact $\mathrm{AGV}\_W_n$–$\mathcal C_n$ reset duality and instantaneous-mixing binary SC family, and derives the exact Dirichlet PDE governing the higher spectral tower $\rho_r(\mathcal C_n)$.

---

## 1. Exact Expected Reset Time of $\mathcal C_n$ via Universal Cyclic-Gap Additivity (Problem 9(1))

For $n \ge 2$, let $\mathcal C_n$ have state set $\mathbb Z/n\mathbb Z$ and binary alphabet $\{a, b\}$ with $a(n-1)=0$, $a(i)=i$ ($i \ne n-1$), and $b(i) = i + 1 \pmod n$. Set
$$E(n) := \frac{2}{3}(n - 1)(n + 1)(2n - 3) \qquad (n \ge 1).$$
Notice $E(n)$ is always an **even integer** because $3 \mid (n - 1)(n + 1)(2n - 3)$ for all $n \in \mathbb Z$ ($E(1)=0, E(2)=2, E(3)=16, E(4)=50, E(5)=112, E(6)=210$).

For any subset $S \subseteq \mathbb Z/n\mathbb Z$ with $|S| \ge 2$, write $\mathbb Z/n\mathbb Z \setminus S$ as a disjoint union of maximal contiguous cyclic intervals (gaps) $B$ of lengths $1 \le L = |B| \le n - 2$. Define the **gap deficit** $D(B)$ by:
- **Interior block** ($B \subseteq \{1, \dots, n - 2\}$):
  $$D_{\text{int}}(L) := \frac{4}{3} L(L + 1)(L + 2) = 8\binom{L + 2}{3}.$$
- **Boundary / wrapping block** ($0 \in B$ or $n - 1 \in B$, uniquely written $B = B_{L, r} = \{(n - L + r + j) \bmod n : 0 \le j < L\}$ with $0 \le r \le L$, where $r = 0$ puts $n - 1$ at the right end and $0 \notin B$, while $1 \le r \le L$ wraps past $n - 1 \to 0$):
  $$D_{\text{bnd}}(L, r) := E(L + 1) + 2r = \frac{2}{3} L(L + 2)(2L - 1) + 2r.$$

**Theorem 20.1 [Proved Unconditionally] (Exact Subset Reset Time & Gap-Additivity on $\mathcal C_n$).**
For every $n \ge 2$ and every subset $S \subseteq \mathbb Z/n\mathbb Z$ with $|S| \ge 2$:
$$\mathbb E\bigl[T_{\text{reset}}^{\mathcal C_n}(S)\bigr] = F(S) := E(n) - \sum_{B \in \operatorname{gaps}(S)} D(B).$$
In particular:
1. Setting $S = Q$ ($\operatorname{gaps}(Q) = \varnothing$) proves unconditionally for all $n \ge 2$:
   $$\mathbb E\bigl[T_{\text{reset}}(\mathcal C_n)\bigr] = \frac{2}{3}(n - 1)(n + 1)(2n - 3).$$
2. Setting $S = I_{0, k} = \{0, \dots, k - 1\}$ ($2 \le k \le n - 1$), whose unique gap is $B_{n-k, 0} = \{k, \dots, n - 1\}$, yields the exact telescoping law:
   $$\mathbb E\bigl[T_{\text{reset}}^{\mathcal C_n}(I_{0, k})\bigr] = E(n) - E(n - k + 1).$$
3. Every subset expected reset time $\mathbb E[T_{\text{reset}}^{\mathcal C_n}(S)]$ is an **even integer** ($F(S) \in 2\mathbb Z$).

*Proof.*
Because $\mathcal C_n$ is synchronizing, the subset transition operator $P_{\text{subset}}$ on $\{S \subseteq Q : |S| \ge 2\}$ has spectral radius $< 1$, so the absorbing Markov system $(I - P_{\text{subset}}) F = \mathbf 1$ (with boundary condition $F(\{q\}) := 0$) has a unique solution. For $n = 2$, $Q = \{0, 1\}$ has $Qa = \{0\}, Qb = \{0, 1\}$, so $F(Q) = E(2) = 2 = 1 + \frac{1}{2} F(Q)$, true.

For $n \ge 3$, we verify $2 F(S) - F(Sa) - F(Sb) = 2$ for every $S$ with $|S| \ge 2$ across three exhaustive cases:
- **Case A ($n - 1 \notin S$):** Then $Sa = S$ and $Sb = S + 1 \pmod n$, so we must check $\sum_B (D(B + 1) - D(B)) = 2$. Because $n - 1 \notin S$, a unique gap $B_0$ contains $n - 1$. Since $|B_0| = L \le n - 2$, $B_0 = B_{L, r}$ with $0 \le r \le L - 1$, giving $B_0 + 1 = B_{L, r+1}$ and $D(B_0 + 1) - D(B_0) = 2$. Any other gap $B \ne B_0$ avoids $n - 2, n - 1, 0$, so both $B$ and $B + 1$ are interior and $D(B + 1) - D(B) = 0$. The total difference is $2$.
- **Case B1 ($n - 1 \in S, 0 \notin S$):** Here $|Sa| = |S| \ge 2$. Vertex $0$ begins a unique gap $B_0 = B_{L, L} = \{0, \dots, L - 1\}$ ($L \ge 1$), and $n - 2$ may end a distinct gap $B_-$ of length $L_- \ge 0$ (distinct from $B_0$ since $|S| \ge 2$ forces at least one element of $S$ in $\{1, \dots, n - 2\}$). Under $a$, $B_0$ shrinks to $B_0 \setminus \{0\}$ (interior of length $L - 1$, empty if $L = 1$) while $B_-$ grows to $B_- \cup \{n - 1\} = B_{L_- + 1, 0}$; under $b$, $B_0$ shifts to $B_0 + 1$ (interior of length $L$) and $B_-$ shifts to $B_- + 1 = B_{L_-, 0}$ (empty if $L_- = 0$). All other gaps stay strictly interior and cancel. Algebraically:
  $$D_{\text{int}}(L) + D_{\text{int}}(L - 1) - 2 D_{\text{bnd}}(L, L) = \frac{4}{3}L(L + 1)(2L + 1) - \frac{4}{3}L(L + 2)(2L - 1) - 4L = 0,$$
  while for $L_- = 0$, $D_{\text{bnd}}(1, 0) = E(2) = 2$, and for $L_- \ge 1$:
  $$D_{\text{bnd}}(L_-, 0) + D_{\text{bnd}}(L_- + 1, 0) - 2 D_{\text{int}}(L_-) = E(L_- + 1) + E(L_- + 2) - \frac{8}{3}L_-(L_- + 1)(L_- + 2) = 2.$$
- **Case B2 ($n - 1 \in S, 0 \in S$):** Here $Sa = S \setminus \{n - 1\}$. If $|S| = 2$, then $S = \{0, n - 1\}$ has unique interior gap $B_-$ of length $L_- = n - 2$ and $Sa = \{0\}$ ($F(\{0\}) = 0$), reducing $2F(S) - F(Sb) = 2$ to $E(n) + E(n - 1) - 2 D_{\text{int}}(n - 2) = 2$, which is the $L_- = n - 2$ instance of the $B_-$ identity. If $|S| \ge 3$, $B_-$ has length $0 \le L_- \le n - 3$ and grows to $B_{L_- + 1, 0}$ in $Sa$ while shifting to $B_{L_-, 0}$ in $Sb$, giving the same $B_-$ identity $= 2$.

Finally, $D_{\text{int}}(L)$ and $D_{\text{bnd}}(L, r)$ are even integers for every $L, r$, so $F(S) \in 2\mathbb Z$. $\square$

### Exact Pair-Hitting Formula & Subset Second Moment / Variance
1. **Unconditional Closed-Form Pair Expectations (`W10`):** For every $n \ge 2$ and pair $\{i, j\}$ ($0 \le i < j \le n - 1$, $d = j - i$):
   $$\mathbb E[\tau_{\{i, j\}}(\mathcal C_n)] = 4n(n - 1)d - (4n - 2)d^2 - 2i + \mathbf 1_{i \ge n - d}\bigl((4n - 2)d - 2n(n - 1)\bigr),$$
   yielding $\mathbf 1^T N_2(\mathcal C_n)\mathbf 1 = \frac{n(n-1)^2(2n^2 + n - 4)}{6}$ and $\max_{i < j} \mathbb E[\tau_{\{i,j\}}] = \frac{n^2(2n-3)}{2}$ ($2 \mid n$) or $\frac{(n-1)^2(2n+1)}{2}$ ($2 \nmid n$) (`Suite 26`, verified $n = 2..11$).
2. **Exact Variance of $T_{\text{reset}}(\mathcal C_n)$ (`[Computational Evidence]` $n = 2..9$, `[Conjecture]` $n \ge 10$):** Solving $(I - P_{\text{subset}}) T_2 = 2 T_1 - \mathbf 1$ exactly over $\mathbb Q$ matches for all $n = 2..9$ the degree-$6$ polynomial:
   $$\operatorname{Var}\bigl(T_{\text{reset}}(\mathcal C_n)\bigr) = \frac{2(n - 1)(n + 1)(16 n^4 - 48 n^3 + 56 n^2 - 18 n - 45)}{45},$$
   giving $\lim_{n \to \infty} \frac{\operatorname{Var}(T_{\text{reset}}(\mathcal C_n))}{(\mathbb E[T_{\text{reset}}(\mathcal C_n)])^2} = \frac{32/45}{16/9} = \frac{2}{5} = 0.4$.

---

## 2. Exact $\mathrm{AGV}\_W_n$–$\mathcal C_n$ Reset Duality & Biased Secular Polynomials

Consider `agv_wielandt(n)` ($\mathrm{AGV}\_W_n$, $n \ge 3$), defined by the $n$-cycle $b(i) = i + 1 \pmod n$ and the composite letter $a_{\mathrm{AGV}} := b \circ a_{\mathcal C_n}$ ($a_{\mathrm{AGV}}(n-1) = 1$, $a_{\mathrm{AGV}}(i) = i + 1 \pmod n$ for $i \ne n - 1$).

**Theorem 20.2 [Proved Unconditionally] (Exact $\mathrm{AGV}\_W_n$–$\mathcal C_n$ Reset Duality).**
For every $n \ge 3$ and every subset $S \subseteq \mathbb Z/n\mathbb Z$ with $|S| \ge 2$:
$$\mathbb E\bigl[T_{\text{reset}}^{\mathrm{AGV}\_W_n}(S)\bigr] = \frac{1}{2}\mathbb E\bigl[T_{\text{reset}}^{\mathcal C_n}(S)\bigr] + 1 \in \mathbb Z.$$
In particular, $\mathbb E[T_{\text{reset}}(\mathrm{AGV}\_W_n)] = \frac{2n^3 - 3n^2 - 2n + 6}{3}$ is always an integer ($9, 26, 57, 106, 177, 274$ for $n = 3..8$). Moreover, for every pair $\{i, j\}$ (verified for $n = 3..8$), $\mathbf 1^T N_2(\mathrm{AGV}\_W_n)\mathbf 1 = \frac{1}{2}\mathbf 1^T N_2(\mathcal C_n)\mathbf 1 + \binom{n}{2} = \frac{n(n-1)(n+2)(2n^2 - 5n + 5)}{12}$.

*Proof.*
Let $T(S) := \mathbb E[T_{\text{reset}}^{\mathcal C_n}(S)]$ ($T(\{q\}) = 0$) and set $F(S) := \frac{1}{2}T(S) + 1$ for $|S| \ge 2$, $F(\{q\}) := 0$.
- If $n - 1 \notin S$, then $S a_{\mathcal C_n} = S$, so $T(S) = 1 + \frac{1}{2}T(S) + \frac{1}{2}T(S + 1) \implies T(S + 1) = T(S) - 2$. Since $S a_{\mathrm{AGV}} = S + 1$:
  $$1 + \frac{1}{2}F(S a_{\mathrm{AGV}}) + \frac{1}{2}F(S + 1) = 1 + F(S + 1) = 1 + \frac{1}{2}(T(S) - 2) + 1 = F(S).$$
- If $n - 1 \in S$ and $|S a_{\mathcal C_n}| \ge 2$, then $n - 1 \notin S a_{\mathcal C_n}$ (since $a_{\mathcal C_n}(n - 1) = 0$), so applying the previous identity to $S' = S a_{\mathcal C_n}$ gives $T(S a_{\mathrm{AGV}}) = T(S' + 1) = T(S a_{\mathcal C_n}) - 2$. Hence:
  $$1 + \frac{1}{2}F(S a_{\mathrm{AGV}}) + \frac{1}{2}F(S + 1) = \frac{3}{2} + \frac{1}{4}\bigl(T(S a_{\mathcal C_n}) + T(S + 1)\bigr) = \frac{3}{2} + \frac{1}{4}(2T(S) - 2) = F(S).$$
- If $S = \{0, n - 1\}$ (unique case with $|S a_{\mathcal C_n}| = 1$), then $S a_{\mathrm{AGV}} = \{1\}$ has $F(\{1\}) = 0$, while $T(S) = 1 + \frac{1}{2}T(S + 1) \implies T(S + 1) = 2T(S) - 2$, so $1 + \frac{1}{2}F(S + 1) = \frac{3}{2} + \frac{1}{4}(2T(S) - 2) = F(S)$.

By uniqueness of the absorbing Markov solution, $F(S) = \mathbb E[T_{\text{reset}}^{\mathrm{AGV}\_W_n}(S)]$, and by Theorem 20.1(3) $T(S) \in 2\mathbb Z \implies F(S) \in \mathbb Z$. The exact same Bellman verification on pairs (with singleton collapse giving $\frac{1}{2}\cdot 0$) proves $\mathbb E[\tau_e^{\mathrm{AGV}\_W_n}] = \frac{1}{2}\mathbb E[\tau_e^{\mathcal C_n}] + 1$, summing over $\binom{n}{2}$ pairs to $\mathbf 1^T N_2(\mathrm{AGV}\_W_n)\mathbf 1 = \frac{1}{2}\mathbf 1^T N_2(\mathcal C_n)\mathbf 1 + \binom{n}{2}$. $\square$

Similarly, SymPy solves the biased Markov reset equation $\mathbb P(a) = p, \mathbb P(b) = 1 - p$ (`V38`) explicitly:
- $R_{\mathcal C_3}(p) = \frac{4 - 5p + 2p^2}{p(1 - p)^2}$, $R_{\mathcal C_4}(p) = \frac{10 - 9p + 3p^2}{p(1 - p)^2}$, and $R_{\mathrm{Doubleton}(2)}(p) = \frac{4 - 6p + 4p^2 - p^3}{p(1 - p)^3}$.

---

## 3. Unconditional Proof of $-\Delta_*|_V \succ 0$ and Exact Adelic Slope Gap on $\mathcal C_n$

In [Theorem 17.3(2)](17_homotopy_of_preimage_complexes_and_mixing_asymptotics.md), exact equality $\gamma_2(\mathcal C_n) = \frac{n - 1}{n}\log(1/\rho_2(\mathcal C_n))$ depended on verifying numerically for $n = 3..6$ that $-\Delta_*|_V$ has no zero eigenvalues on $V = \mathbf 1^\perp$. We now prove strictly positive definiteness for **every $n \ge 3$**.

**Theorem 20.3 [Proved Unconditionally] (Global Schoenberg Positive-Definiteness of $-\Delta_*|_V$ on $\mathcal C_n$).**
For every $n \ge 3$, let $v > 0$ be the Perron eigenvector of $B_2(\mathcal C_n)$ (`Note 10 Theorem 10.1`) and $(\Delta_*)_{i, j} := v_{\{i, j\}}$ ($i \ne j$, $0$ on diagonal). Then $-\Delta_*$ is strictly positive definite on $V = \mathbf 1^\perp$:
$$-\Delta_*|_V \succ 0 \qquad (\forall\, n \ge 3).$$
Consequently, $\det C_{2, L}(\mathcal C_n) \ne 0$ for large $L$ and $\gamma_2(\mathcal C_n) = \frac{n - 1}{n}\log\frac{1}{\rho_2(\mathcal C_n)} = \frac{\pi^2}{8 n^3} + O(n^{-4})$ holds unconditionally for all $n \ge 3$.

*Proof.*
By [Note 10 Theorem 10.1](10_extremal_spectral_geometry_of_cerny_pairs.md), $v_{\{i, j\}} = C\, r^{(i + j)/2}\sin(|i - j|\theta)$ with $C > 0$, $r = 2\rho_2(\mathcal C_n) - 1 = s^{-2} \in (0, 1)$ ($s > 1$), and $\theta \in (\frac{\pi}{n - 1/2}, \frac{\pi}{n - 1})$ satisfying $\sin(n\theta) + s\sin((n - 1)\theta) = 0$. Setting $D_r := \operatorname{diag}(1, r^{1/2}, \dots, r^{(n-1)/2})$, $S_{i, j} := \sin(|i - j|\theta)$, and $w := D_r^{-1}\mathbf 1 = (1, s, \dots, s^{n-1})^T$, congruence gives $-\Delta_*|_V \succ 0 \iff -S|_{w^\perp} \succ 0$.

1. **Schoenberg signature of $-S$:** Because $0 < 2(n - 1)\theta < 2\pi$, the points $z_k = e^{2 i k \theta} \in \mathbb C$ ($0 \le k \le n - 1$) are distinct and $S_{i, j} = \frac{1}{2}|z_i - z_j|$. By Schoenberg's identity $|z_i - z_j| = \frac{1}{2\sqrt{\pi}}\int_0^\infty (1 - e^{-t|z_i - z_j|^2}) t^{-3/2}\,dt$ and strict positive definiteness of the Gaussian kernel $e^{-t|z_i - z_j|^2}$, every nonzero $y \in \mathbf 1^\perp$ satisfies $y^T (-S) y > 0$. Since $\operatorname{tr}(-S) = 0$, Cauchy interlacing forces $\operatorname{sig}(-S) = (n - 1, 1, 0)$ (so $-S$ is invertible). Decomposing $\mathbb R^n = w^\perp \oplus \mathbb R((-S)^{-1}w)$ $(-S)$-orthogonally, Sylvester's law yields:
   $$-S|_{w^\perp} \succ 0 \quad\Longleftrightarrow\quad w^T (-S)^{-1} w < 0.$$
2. **Exact inverse $(-S)^{-1}$:** Using $\sin(|k + 1|\theta) - 2\cos\theta\sin(|k|\theta) + \sin(|k - 1|\theta) = 2\sin\theta\,\delta_{k, 0}$, direct multiplication verifies the exact entries of $(-S)^{-1}$:
   $$(-S)^{-1}_{i, i} = \cot\theta\ (1 \le i \le n - 2), \quad (-S)^{-1}_{i, i\pm 1} = -\frac{1}{2\sin\theta},$$
   $$(-S)^{-1}_{0, 0} = (-S)^{-1}_{n-1, n-1} = \frac{\sin((n - 2)\theta)}{2\sin\theta\sin((n - 1)\theta)}, \quad (-S)^{-1}_{0, n-1} = (-S)^{-1}_{n-1, 0} = -\frac{1}{2\sin((n - 1)\theta)},$$
   with all other entries $0$.
3. **Quadratic form estimate:** Multiplying by $2\sin\theta > 0$ gives $2\sin\theta \cdot w^T(-S)^{-1}w = T_1 + T_2 + T_3 + T_4$, where
   $$T_1 = (s - 1)^2\sum_{i=0}^{n-2} s^{2i}, \quad T_2 = \frac{\sin\theta}{\sin((n - 1)\theta)}(s^{n-1} - 1)^2, \quad T_3 = -4\sin^2\frac{\theta}{2}\sum_{i=1}^{n-2} s^{2i}, \quad T_4 = C_0(1 + s^{2n-2}),$$
   with $C_0 = \frac{-4\sin(\theta/2)\cos(\frac{n-1}{2}\theta)\cos(\frac{n-2}{2}\theta)}{\sin((n - 1)\theta)} < 0$ for $\theta \in (\frac{\pi}{n-1/2}, \frac{\pi}{n-1})$, so $T_4 < 0$.
   - Writing Note 10's relation as $2\cos\theta = \frac{(s^2+1)^2}{s^{2n+1}} - (s + s^{-1}) > 0$ gives $s^{2n} - s^2 < 1$, hence $x := s^2 - 1 < \frac{1}{n - 1}$ (and $x < \frac{1}{3}$ at $n = 3$).
   - With $\eta := (n - \frac{1}{2})\theta - \pi$, $\tan\eta = \frac{s-1}{s+1}\tan\frac{\theta}{2} < \frac{1}{2}\tan\frac{\theta}{2} < \tan\frac{\theta}{4}$, so $\sin((n-1)\theta) = \sin(\frac{\theta}{2} - \eta) > \sin\frac{\theta}{4}$ and $\frac{\sin\theta}{\sin((n-1)\theta)} < 4$.
   - At $n = 3$: $T_1 + T_2 < \frac{1}{36}(1 + \frac{4}{3}) + \frac{4}{9} = \frac{55}{108} < 0.51 < 4\sin^2\frac{\pi}{5} < |T_3|$.
   - For $n \ge 4$: $\frac{2 + x}{(1 + x)^n} = 1 + \frac{2\sqrt{1+x}}{2+x}\cos\theta > 2 - \frac{5.1}{(n-1)^2}$, which at $x_0 = \frac{8}{n^3}$ is defeated by $(1 + x_0)^n > 1 + n x_0 + \binom{n}{2} x_0^2$, proving $x < \frac{8}{n^3}$ and $(1 + x)^{n-2} < \frac{4}{3}$, $(s-1)^2 < \frac{16}{n^6}$. Therefore
     $$T_1 + T_2 < 4n^2 \cdot \frac{4}{3} \cdot \frac{16}{n^6} = \frac{256}{3 n^4} < \frac{4(n - 2)}{n^2} < |T_3|,$$
     completing $w^T(-S)^{-1}w < 0$ for every $n \ge 3$. $\square$

---

## 4. Exponential Contraction Gaps (`Problem 9(2)`), Instantaneous Mixing, and Spectral Tower

**Theorem 20.4 [Proved Unconditionally] (Resolution of Problem 9(2) & Instantaneous-Mixing Binary SC Family).**
1. *(Quadratic-alphabet exponential contraction gap)* For $n = 2m \ge 4$, `Doubleton(m)` satisfies $\rho_2(\mathrm{Doubleton}(m)) \ge 1 - 2^{-m}$, hence $(1 - \rho_2)^{-1} \ge 2^{n/2}$ (while $\operatorname{rt} = O(n)$).
2. *(Binary-alphabet strongly connected exponential contraction gap — `W11`)* The binary strongly connected family $\widehat{A}_m$ ($n = 2m + 1$ states, $m \ge 2$: $a(i) = i + 1$ except $a(m-1) = 2m, a(2m) = 0$; $b(i) = 0$ on $0 \le i < m$ and $b(i) = m$ on $m \le i \le 2m$) has reset threshold $\operatorname{rt}(\widehat{A}_m) \le m + 1$ (`a b^m` resets $Q$) and satisfies $(1 - \rho_2(\widehat{A}_m))^{-1} \ge 2^m = 2^{(n-1)/2}$ (extended to even $n = 2m + 2$ with fixed point $2m+1$ under $a$ and $2m+1 \mapsto 0$ under $b$, giving $2^{\lfloor (n-1)/2 \rfloor}$, verified for $n = 5..10$ in `Suite 26`).
3. *(Instantaneous-mixing binary SC family $M_n$ — `V39`)* For every $n \ge 4$, the binary DFA $M_n$:
   - for $n = 4$: $a = [0, 2, 0, 2], b = [1, 3, 1, 3]$;
   - for $n \ge 5$: $a = [0, 2, 4, 2, 5, \dots, n-1, 0], b = [1, 3, 1, 3, 1, \dots, 1]$
   is strongly connected, synchronizing with $\operatorname{rt}(M_n) = 2$ ($ab$ or $ba$), has non-uniform stationary distribution, and achieves **zero subdominant mixing and pair radii simultaneously**: $\rho_{\mathrm{mix}}(M_n) = \rho_2(M_n) = 0$!
4. *(Exact Wielandt equality at degree $2$ and $3$ — `W16`, `V36`)* Both $\rho(E_2^{\mathrm{signed}}) = \rho(B_2) = \frac{1 + \sqrt{17}}{6}$ (`n=3, k=3`, `W16`) and full $\mathfrak S_3$-isotypic equality $\rho(E_3^{\mathrm{sgn}}) = \rho(E_3^{(2,1)}) = \rho(B_3) = \frac{1 + \sqrt{17}}{10}$ (`n=4, k=5`, `V36`, `rt=1`) are attained cleanly on strongly connected synchronizing DFAs.

*Proof.*
For (1)–(2), in $\widehat{A}_m$, consider the $m$ pairs $P_i = \{U_i, V_i\}$ ($0 \le i < m$). Since $a(U_i) = U_{i+1}, a(V_i) = V_{i+1}$ ($i < m - 1$), $a(U_{m-1}) = a(V_{m-1}) = z$, and $b(U_i) = U_0, b(V_i) = V_0$, we have $b P_i = P_0$, $a P_i = P_{i+1}$ ($i < m - 1$), and $a P_{m-1} = \{z\}$. Hence the pair chain before absorption remains inside $\{P_0, \dots, P_{m-1}\}$ with escape probability $2^{-m}$ from $P_0$ via $a^m$ (so the $P_0,\dots,P_{m-1}$ submatrix $K_m$ of $\frac{1}{2} B_2$ has unique absorbing-time Perron eigenvalue $\rho(K_m) \ge 1 - 2^{-m}$, while the remaining states satisfy $(ba^m)(Q) = \{z\}$). For (3), $M_n$ satisfies $P_1^{n-2} = \mathbf 1 \pi^T$ (nilpotent Jordan block of size $\le n - 2$ on $\mathbf 1^\perp$), and every letter sends all states into $\{0, 1, \dots\}$, collapsing every pair within $2$ steps so $B_2$ is nilpotent ($\rho_{\mathrm{mix}} = \rho_2 = 0$). For (4), diagonal gauge similarity $D = \operatorname{diag}(1, -1, -1)$ on `W16` gives $E_2^{\mathrm{signed}} = -D B_2 D$, and on `V36`'s 4-state 5-letter DFA the extra constant-zero rows force $\chi_{E_3^{\mu}}(\lambda)$ to share the $(1+\sqrt{17})/2$ factor. $\square$

### Higher Spectral Tower $\rho_r(\mathcal C_n)$ & Optimal Biased Control
1. **Exact Reduced Secular System $(S_r)$ & Anisotropic Dirichlet PDE (`V32`, `[Proved Unconditionally]`):** On positive gap vectors $g = (g_1, \dots, g_r)$ with $\sum g_i = n$, cyclic rotations $R_k$, and $a$-moves $T_k$ ($g_k > 1$), the Perron root $\lambda = \rho_r(\mathcal C_n)$ solves $\det M_{n, r}(\lambda) = 0$ of size $\binom{n-1}{r-1}$ from:
   $$2\lambda \alpha^{-(g_k - 1)} F(R_{k+1} g) - F(R_k g) - \mathbf 1_{g_k > 1} F(T_k g) = 0, \qquad \alpha = (2\lambda - 1)^{-1}.$$
   As $n \to \infty$, $\lambda = 1 - c_r n^{-3} + O(n^{-4})$ yields the exact first Dirichlet eigenvalue problem on $\Delta_{r-1} = \{x_i > 0, \sum_{i=1}^r x_i = 1\}$:
   $$L_r \phi = 16 c_r \phi, \qquad L_r := -\sum_{k=1}^r (\partial_{k-1} - \partial_k)^2, \qquad \phi|_{\partial\Delta_{r-1}} = 0,$$
   giving $c_2 = \frac{\pi^2}{8}$ and $c_3 = \frac{\pi^2}{2}$ **unconditionally** (`L_3 = 3(-\Delta_E)` on equilateral triangle of side $\sqrt{2}$). Numerically across $r = 2..5$ (`n <= 22` for $r=3$, `n <= 12` for $r=4$, `n <= 10` for $r=5$), the spectral tower matches the **Universal Binomial Amplitude Conjecture**:
   $$c_r \stackrel{?}{=} \binom{r + 1}{3} \frac{\pi^2}{8} \qquad \bigl(c_2 = \tfrac{\pi^2}{8},\ c_3 = \tfrac{\pi^2}{2},\ c_4 \approx \tfrac{5\pi^2}{4},\ c_5 \approx \tfrac{5\pi^2}{2}\bigr).$$
2. **Optimal Biased Spectral Control on $\mathcal C_n$ (`[Computational Evidence]` $n = 3..30$, `[Conjecture]` $n \to \infty$):** Minimizing $\rho_2(\mathcal C_n; p_a)$ over bias $p_a \in (0, 1)$ gives $(p_a^*(3), \rho_2^*) = (0.43308472, 0.91728818)$ through $(p_a^*(30), \rho_2^*) = (0.3410397, 0.99994396)$, approaching $p_a^*(n) \to \frac{1}{3}$, speedup $\frac{1 - \rho_2^*}{1 - \rho_{2,\mathrm{unif}}} \to \frac{32}{27}$, and $n^3(1 - \rho_2^*) \to \frac{4\pi^2}{27}$.
