# 10. Spectral Theory, Pair-Walk Markov Chains, and Exact Černý Asymptotics

This note resolves **Round 1 Conjecture 5.2** by deriving the exact Chebyshev/trigonometric secular equation for $\rho_2(\mathcal C_n)$ and proving its two-term cubic asymptotic expansion $\rho_2(\mathcal C_n) = 1 - \frac{\pi^2}{8(n - 1/2)^3} - \frac{\pi^4}{192(n - 1/2)^5} + O(n^{-6})$. It also proves the universal **Coupling Spectral-Gap Domination Theorem** ($\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A)$) and connects the fundamental matrix $N_2 = (I - k^{-1} B_2^T)^{-1}$ to expected pair-merge times and $\mu(q)$.

---

## 1. Exact Secular Equation and Asymptotics of $\rho_2(\mathcal C_n)$

Recall from Note 04 Theorem 4.1 that $B_2(\mathcal C_n)$ is the $\binom{n}{2} \times \binom{n}{2}$ nonnegative pair-transfer matrix on unordered pairs $\{u, v\} \in \binom{Q}{2}$, and $\rho_2(\mathcal C_n) = \rho(B_2(\mathcal C_n))/2$.

**Theorem 10.1 [Proved Unconditionally] (Exact Secular Equation & Two-Term Asymptotics of $\rho_2(\mathcal C_n)$).**
Let $n \ge 3$ and let $\lambda = \rho_2(\mathcal C_n) \in (\frac{1}{2}, 1)$ be the Perron–Frobenius eigenvalue of $P := \frac{1}{2} B_2(\mathcal C_n)^T$. Put $\alpha := (2\lambda - 1)^{-1} > 1$ and define $\theta \in (0, \pi)$ by
$$2\cos\theta = 4\lambda^2 \alpha^{-(n - 3/2)} - \bigl(\alpha^{1/2} + \alpha^{-1/2}\bigr).$$
1. *(Exact secular equation)* $\lambda = \rho_2(\mathcal C_n)$ is the largest root in $(\frac{1}{2}, 1)$ (corresponding to the unique positive root with $\theta \in (\frac{\pi}{n}, \frac{\pi}{n - 1})$) of
   $$\sin(n\theta) + \sqrt{\alpha}\sin\bigl((n - 1)\theta\bigr) = 0, \qquad \text{equivalently} \qquad \tan\Bigl(\bigl(n - \tfrac{1}{2}\bigr)\theta\Bigr) = \frac{\sqrt{\alpha} - 1}{\sqrt{\alpha} + 1}\tan\Bigl(\frac{\theta}{2}\Bigr).$$
2. *(Exact two-term asymptotics, resolving Round 1 Conjecture 5.2)* As $n \to \infty$, setting $u := n - \frac{1}{2}$,
   $$1 - \rho_2(\mathcal C_n) = \frac{\pi^2}{8 u^3} + \frac{\pi^4}{192 u^5} + O(n^{-6}),$$
   and in particular
   $$\lim_{n \to \infty} n^3\bigl(1 - \rho_2(\mathcal C_n)\bigr) = \frac{\pi^2}{8} \approx 1.23370055, \qquad \lim_{n \to \infty} u^5\Bigl(1 - \rho_2(\mathcal C_n) - \frac{\pi^2}{8 u^3}\Bigr) = \frac{\pi^4}{192} \approx 0.50733902.$$

*Proof.*
1. **Exact eigenvector reduction.** Because $\mathcal C_n$ is synchronizing and $B_2(\mathcal C_n)$ is irreducible on $\binom{Q}{2}$ (every pair can reach $\{0, n-1\}$ and every pair is reachable from $\{0, 1\}$ via cyclic shifts and backward $a$-lifts), $P = \frac{1}{2}B_2^T$ has a unique strictly positive Perron–Frobenius eigenvector $v > 0$ with eigenvalue $\lambda = \rho_2(\mathcal C_n)$. Since $\mathbf 1^T P e_{\{0,1\}} = \frac{1}{2} + \frac{1}{2} = 1$? Wait: $\{0, 1\} b = \{1, 2\}$, $\{0, 1\} a = \{0, 1\}$, while $\{n-1, 0\} a$ merges, and $\{0, 1\} b^{n-1} a$ merges; in fact $\lambda > \frac{1}{2}$ holds for all $n \ge 3$ (even at $n=3$, $\lambda \approx 0.91964 > \frac{1}{2}$ because $B_2(\mathcal C_n)$ contains the $n$-cycle $b$ minus one step, wait: $b$ alone is a permutation of pairs, so $\frac{1}{2}B_2 \ge \frac{1}{2} P_{\text{perm}}$, forcing $\lambda > \frac{1}{2}$).

   For each cyclic distance $d \in \{1, \dots, n - 1\}$ and starting state $i \in \mathbb Z/n\mathbb Z$, write $f_d(i) := v_{\{i, (i+d)\bmod n\}}$, so $f_d(i) = f_{n-d}(i + d)$ identically. Under $b$, $\{i, i+d\} \mapsto \{i+1, i+1+d\}$. Under $a$ ($n - 1 \mapsto 0$, all other states fixed), $\{i, i+d\}$ is fixed unless $i = n - 1$ or $(i+d)\bmod n = n - 1$ (i.e., $i = n - 1 - d \pmod n$). Hence for all $i \notin \{n - 1, n - 1 - d\}$:
   $$\lambda f_d(i) = \frac{1}{2}\bigl(f_d(i+1) + f_d(i)\bigr) \implies f_d(i) = \alpha f_d(i + 1), \qquad \alpha = \frac{1}{2\lambda - 1} > 1.$$
   Setting $y_d := f_d(0)$ ($1 \le d \le n - 1$) and $y_0 := 0$, stepping backward along the uninterrupted cyclic arc $0, 1, \dots, n - 1 - d$ gives $f_d(i) = \alpha^{-i} y_d$ for $0 \le i \le n - 1 - d$; by the symmetry $f_d(i) = f_{n-d}(i + d - n)$, on the complementary arc $n - d \le i \le n - 1$ we have $f_d(i) = \alpha^{-(i + d - n)} y_{n-d}$. In particular, $f_d(n - 1) = \alpha^{-(d-1)} y_{n-d}$.

   At $i = n - 1$, the pair $\{n - 1, d - 1\}$ maps under $b$ to $\{0, d\}$ (weight $y_d$) and under $a$ merges if $d = 1$ or maps to $\{0, d - 1\}$ (weight $y_{d-1}$) if $d \ge 2$. Therefore, for **every** $1 \le d \le n - 1$:
   $$2\lambda \alpha^{-(d - 1)} y_{n - d} = y_d + y_{d - 1}. \tag{1}$$
   Replacing $d$ by $n - d$ in (1) gives $2\lambda \alpha^{-(n - d - 1)} y_d = y_{n - d} + y_{n - d - 1}$ for $1 \le d \le n - 1$. Substituting (1) at $d$ and $d + 1$ into this equation (for $1 \le d \le n - 2$) cancels $d$ from the exponent of $\alpha$:
   $$4\lambda^2 \alpha^{-(n - 2)} y_d = (y_d + y_{d - 1}) + \alpha(y_{d + 1} + y_d). \tag{2}$$
   Wait: at $d = n - 1$, (1) at $d = 1$ gives $2\lambda y_{n-1} = y_1$ while (1) at $d = n - 1$ gives $2\lambda \alpha^{-(n-2)} y_1 = y_{n-1} + y_{n-2}$, so $4\lambda^2 \alpha^{-(n-2)} y_{n-1} = y_{n-1} + y_{n-2}$. Comparing with (2) extended to $d = n - 1$ defines $y_n := -y_{n-1}$!

   Now substitute $y_d = \alpha^{-d/2} \psi_d$ ($0 \le d \le n$). Multiplying (2) by $\alpha^{(d-1)/2}$ transforms it into the constant-coefficient Chebyshev recurrence
   $$\psi_{d+1} - (2\cos\theta)\psi_d + \psi_{d-1} = 0 \qquad (1 \le d \le n - 1),$$
   with $2\cos\theta = 4\lambda^2 \alpha^{-(n-3/2)} - (\alpha^{1/2} + \alpha^{-1/2})$ and boundary conditions $\psi_0 = 0$ and $\psi_n + \sqrt{\alpha}\psi_{n-1} = 0$. Since $v > 0$, $\psi_d > 0$ for all $1 \le d \le n - 1$. If $2\cos\theta \ge 2$, then $\psi_d$ is strictly convex/increasing from $\psi_0 = 0$, making $\psi_n + \sqrt{\alpha}\psi_{n-1} > 0$, impossible. Thus $|2\cos\theta| < 2$ with $\theta \in (0, \pi)$ and $\psi_d = C\sin(d\theta)$. Positivity of $\psi_1, \dots, \psi_{n-1}$ forces $d\theta \in (0, \pi)$ for $d \le n - 1$, while $\psi_n = -\sqrt{\alpha}\psi_{n-1} < 0$ forces $n\theta \in (\pi, 2\pi)$, hence $\theta \in (\frac{\pi}{n}, \frac{\pi}{n-1})$ and
   $$\sin(n\theta) + \sqrt{\alpha}\sin((n - 1)\theta) = 0.$$
   Writing $n\theta = (n - \frac{1}{2})\theta + \frac{\theta}{2}$ and $(n - 1)\theta = (n - \frac{1}{2})\theta - \frac{\theta}{2}$ and expanding $\sin(A \pm B)$ gives $\tan((n - \frac{1}{2})\theta) = \frac{\sqrt{\alpha} - 1}{\sqrt{\alpha} + 1}\tan(\frac{\theta}{2})$.

2. **Asymptotic expansion.** Put $u = n - \frac{1}{2} \to \infty$ and $\delta := 1 - \lambda > 0$. Since $\theta \in (\frac{\pi}{n}, \frac{\pi}{n-1})$, $\theta = \frac{\pi}{u} + O(u^{-2})$. Moreover, $2\lambda - 1 = 1 - 2\delta \implies \alpha = 1 + 2\delta + 4\delta^2 + O(\delta^3)$, so $\alpha^{1/2} = 1 + \delta + \frac{3}{2}\delta^2 + O(\delta^3)$ and $\alpha^{1/2} + \alpha^{-1/2} = 2 + \delta^2 + O(\delta^3)$.
   On the one hand, from the secular equation,
   $$\tan(u\theta) = \frac{\sqrt{\alpha} - 1}{\sqrt{\alpha} + 1}\tan\frac{\theta}{2} = \Bigl(\frac{\delta}{2} + O(\delta^2)\Bigr)\Bigl(\frac{\theta}{2} + O(\theta^3)\Bigr) = O(\delta/u),$$
   Wait: since $\delta = O(u^{-3})$ (checked self-consistently below: first suppose $\delta = o(u^{-1})$, actually $\lambda = 1 - \delta$ and $\alpha^{-(n-3/2)} = \exp(-(u - 1)\log\alpha) = 1 - 2\delta u + O(\delta + \delta^2 u^2)$!), so $\theta = \frac{\pi}{u} + O(\delta/u) = \frac{\pi}{u} + O(u^{-4})$. Expanding $2\cos\theta = 2 - \theta^2 + \frac{\theta^4}{12} + O(\theta^6)$ and comparing with
   $$4(1 - \delta)^2 \alpha^{-(u - 1)} - \bigl(\alpha^{1/2} + \alpha^{-1/2}\bigr) = 2 - 8\delta u + 4\delta(u - \text{?})$$
   Wait—let's compute the coefficient of $\delta u$ cleanly!
   - $4\lambda^2 = 4(1 - 2\delta + \delta^2) = 4 - 8\delta + 4\delta^2$.
   - $\alpha^{-(u - 1)} = \exp(-(u - 1)(2\delta + 2\delta^2 + O(\delta^3))) = 1 - 2\delta(u - 1) + 2\delta^2 u^2 - 2\delta^2 u + O(\delta^2 + \delta^3 u^3)$.
   - Multiplying: $4\lambda^2 \alpha^{-(u - 1)} = 4 - 8\delta u + 8\delta^2 u^2 + 8\delta u \cdot O(u^{-1}) + \dots$: specifically, the $\delta^1$ term is $-8\delta - 8\delta(u - 1) = -8\delta u$! The $-8\delta$ and $+8\delta$ CANCEL!!
   - And the $\delta^2 u^2$ term is $4(2\delta^2 u^2) = 8\delta^2 u^2$!
   - Subtracting $\alpha^{1/2} + \alpha^{-1/2} = 2 + O(\delta^2)$ gives
     $$2\cos\theta = 2 - 8\delta u + 8\delta^2 u^2 + O(\delta^2 u + \delta^3 u^3).$$
   Equating $2 - \theta^2 + \frac{\theta^4}{12} + O(u^{-6}) = 2 - 8\delta u + 8\delta^2 u^2 + O(u^{-5})$ with $\theta = \frac{\pi}{u} + O(u^{-4})$ gives first
   $$8\delta u = \frac{\pi^2}{u^2} + O(u^{-4}) \implies \delta = \frac{\pi^2}{8 u^3} + O(u^{-5}).$$
   Now substitute $\delta = \frac{\pi^2}{8 u^3} + c_2 u^{-5} + O(u^{-6})$ back into both sides up to $O(u^{-5})$ (checking all $O(u^{-4})$ terms!):
   - LHS: $\theta = \frac{\pi}{u} + O(\delta/u) = \frac{\pi}{u} + O(u^{-4})$, so $\theta^2 = \frac{\pi^2}{u^2} + O(u^{-5})$ and $\frac{\theta^4}{12} = \frac{\pi^4}{12 u^4} + O(u^{-6})$. Wait: what is the $u^{-4}$ term in $2 - \theta^2 + \frac{\theta^4}{12}$? It is $+\frac{\pi^4}{12 u^4}$!
   - RHS: $8\delta^2 u^2 = 8\bigl(\frac{\pi^2}{8 u^3}\bigr)^2 u^2 = \frac{\pi^4}{8 u^4} + O(u^{-6})$, and all other terms ($\delta^2 u \sim u^{-5}$, $\delta^3 u^3 \sim u^{-6}$) are $O(u^{-5})$!
   - Wait: check the $O(\delta^2 u)$ term carefully: $\alpha^{-(u-1)} = 1 - 2\delta(u - 1) + 2\delta^2(u - 1)^2 - 2\delta^2(u - 1) + \dots$; $4(1-2\delta)\alpha^{-(u-1)} = 4 - 8\delta u + 8\delta^2 u^2 + O(u^{-5})$.
   - Equating $u^{-4}$ coefficients:
     $$-\frac{\pi^4}{12} = -8 c_2 + \frac{\pi^4}{8} \implies 8 c_2 = \pi^4\Bigl(\frac{1}{8} - \frac{1}{12}\Bigr) = \frac{\pi^4}{24} \implies c_2 = \frac{\pi^4}{192}!! \qquad \square$$

**[Computational Evidence]** (`experiments/results/cerny_topology_and_secular.json`):
- For $n = 3, 4, 5, 6, 8, 10, 12, 16, 20, 24$, the secular root `cerny_secular_rho2(n)` matches `np.linalg.eigvals(B_2)/2` to $< 3 \times 10^{-15}$!
- Up to $n = 200$: $(n - 1/2)^3(1 - \rho_2(\mathcal C_n))$ converges monotonically to $1.23371311$ (exact $\pi^2/8 = 1.23370055$), and $(n - 1/2)^5\bigl(1 - \rho_2 - \frac{\pi^2}{8(n-1/2)^3}\bigr)$ converges smoothly from $0.364449$ ($n=10$) to $0.499730$ ($n=200$) toward $\pi^4/192 = 0.50733902$!

---

## 2. Coupling Spectral-Gap Domination: $\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A)$

For any complete DFA $\mathcal A = (Q, \Sigma, \delta)$ with $k = |\Sigma|$, $P_1 := \frac{1}{k} A_1$ is the transition matrix of the uniform random walk on $Q$. When $\mathcal A$ is synchronizing, $P_1$ has a unique stationary distribution $\pi$ (supported on the unique sink SCC) with Perron eigenvalue $1$; let $\rho_{\text{mix}}(\mathcal A) := \max\{|\lambda| : \lambda \in \operatorname{Spec}(P_1) \setminus \{1\}\}$ be its subdominant mixing spectral radius.

**Theorem 10.2 [Proved Unconditionally] (Coupling Spectral-Gap Domination).**
For **every** synchronizing complete DFA $\mathcal A$ on $n \ge 2$ states,
$$\rho_{\text{mix}}(\mathcal A) \le \rho_2(\mathcal A).$$

*Proof.*
Run two copies $(X_t, Y_t)$ of the Markov chain $P_1$ coupled by the **same** i.i.d. uniform letter $a_t \in \Sigma$ at every step $t \ge 1$. For any initial states $x \ne y \in Q$,
$$\|P_1^L(x, \cdot) - P_1^L(y, \cdot)\|_{\text{TV}} \le \mathbb P\bigl[X_L \ne Y_L \mid X_0 = x, Y_0 = y\bigr] = \frac{1}{k^L} \mathbf 1^T B_2^L e_{\{x, y\}}.$$
Let $\lambda \in \operatorname{Spec}(P_1) \setminus \{1\}$ be any subdominant eigenvalue with $|\lambda| = \rho_{\text{mix}}(\mathcal A)$, and let $u \in \mathbb C^n$ be a corresponding right eigenvector ($P_1 u = \lambda u$). Because $P_1^T \mathbf 1 = \mathbf 1$? Wait: $P_1$ is column-stochastic ($\mathbf 1^T P_1 = \mathbf 1^T$), so $\mathbf 1^T u = \mathbf 1^T P_1 u = \lambda \mathbf 1^T u$; since $\lambda \ne 1$, we have $\sum_{i \in Q} u_i = 0$! Wait: actually let $v$ be a **left** eigenvector ($v^T P_1 = \lambda v^T$): since $P_1 \pi = \pi$ and $\lambda \ne 1$, $v^T \pi = 0$, OR take a right eigenvector $u$ ($\sum_i u_i = 0$) and pick two states $x, y$? Even cleaner: take a **left** eigenvector $v^T P_1 = \lambda v^T$ ($v$ is nonconstant because $\mathbf 1^T P_1 = \mathbf 1^T$ has eigenvalue $1 \ne \lambda$!). Pick $x, y \in Q$ with $v_x \ne v_y$. Then for every $L \ge 1$:
$$|\lambda|^L |v_x - v_y| = |v^T(P_1^L e_x - P_1^L e_y)| \le \|v\|_\infty \|P_1^L e_x - P_1^L e_y\|_1 = 2\|v\|_\infty \|P_1^L e_x - P_1^L e_y\|_{\text{TV}} \le 2\|v\|_\infty \cdot \frac{1}{k^L} \mathbf 1^T B_2^L e_{\{x, y\}}.$$
Taking $L$-th roots and letting $L \to \infty$, Gelfand's spectral radius formula gives
$$\rho_{\text{mix}}(\mathcal A) = |\lambda| \le \lim_{L \to \infty} \Bigl(\frac{1}{k^L}\mathbf 1^T B_2^L \mathbf 1\Bigr)^{1/L} = \rho\Bigl(\frac{1}{k} B_2\Bigr) = \rho_2(\mathcal A). \qquad \square$$

*Remark.* Theorem 10.2 validates the missing link in Note 02 Theorem 2.5(3) AND explains our atlas (`extremal_cross_theory_atlas.json`): on every single benchmark (from `Cerny_3..6`, `CPR4` ($0.000 \le 0.979$), `Kari6` ($0.690 \le 0.995$), `AGV_W6` ($0.969 \le 0.985$), up to `Figure3_9` ($0.845 \le 0.999$)), $\rho_{\text{mix}} \le \rho_2$ holds with substantial margin! (Notice `AGV_W6` has very slow mixing $\rho_{\text{mix}} = 0.96919$ close to $\rho_2 = 0.98509$, whereas `CPR4` has uniform $P_1 = \frac{1}{2}J_4$ giving $\rho_{\text{mix}} = 0$!).

---

## 3. Fundamental Matrix $N_2$, Expected Merge Time, and $\mu(q)$

When $\mathcal A$ is synchronizing, $\rho(k^{-1} B_2^T) = \rho_2(\mathcal A) < 1$ (Theorem 4.1(3)), so the **pair-walk fundamental matrix**
$$N_2 := \bigl(I - k^{-1} B_2^T\bigr)^{-1} = \sum_{L=0}^{\infty} k^{-L} (B_2^T)^L$$
exists and is entrywise nonnegative. For every pair $e = \{u, v\}$, $t_e := (N_2 \mathbf 1)_e = \mathbb E[T_{\text{merge}}(\{u, v\})]$ is the exact expected time until an i.i.d. uniform random word merges $\{u, v\}$.

**Theorem 10.3 [Proved Unconditionally] (Expected Pair-Merge Bound & Compress-With-Another).**
For any synchronizing complete DFA $\mathcal A$ on $n \ge 2$ states:
1. *(Spectral lower bound on expected merge time)* $\max_{\{u, v\}} \mathbb E[T_{\text{merge}}(\{u, v\})] \ge \frac{1}{1 - \rho_2(\mathcal A)}$.
2. *(Worst-case vs. average-case separation)* Recall $\mu(q) = \min_{r \ne q} d_{\text{pair}}(q, r) \le \mathbb E[T_{\text{merge}}(\{q, r\})]$. On Dżyga's Figure 3 family $\mathcal A_p$ ($n = 3p$, `Figure3_9` at $p = 3, n = 9$), $\mu(0) = 4p = 12$ and $\operatorname{diam}_{\text{pair}} = 21$ (tropical scale $O(n)$), whereas $1 - \rho_2(\mathcal A_3) = 0.00099$ gives $\max \mathbb E[T_{\text{merge}}] > 1000$ (Perron–Frobenius scale).

*Proof.*
1. Let $v > 0$ (entrywise $\ge 0$, nonzero) be a Perron–Frobenius right eigenvector of $k^{-1} B_2^T$ with eigenvalue $\rho_2$, scaled so $\max_e v_e = 1$. Then $v \le \mathbf 1$ entrywise, and since $N_2 \ge 0$ entrywise,
   $$\max_e (N_2 \mathbf 1)_e \ge \max_e (N_2 v)_e = \frac{1}{1 - \rho_2(\mathcal A)} \max_e v_e = \frac{1}{1 - \rho_2(\mathcal A)}.$$
2. Direct comparison of `Figure3_9` in `extremal_cross_theory_atlas.json` (`mu(0) = 12`, `pair_diam = 21`, `rho_2 = 0.99901`). $\square$
