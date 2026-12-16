# 02. Structural Obstructions, Polarity Barriers, and Exact Lattice Saturation

This note establishes four rigorous structural theorems explaining why naive applications of Euclidean and Arithmetic Tensor Geometry to automaton transition tensors saturate or remain trivial before synchronization, and extracts the genuine arithmetic invariants that survive.

---

## 1. The Monotonicity Polarity Obstruction

In ATG/ETG applications (such as *An exponential bound for sunflowers*), a typical lower bound shows that the target tensor cannot be built cheaply because it contains a large shared label $D_S(q)$. For synchronizing automata, however, we want an **upper bound** on the length $L$ needed to make a rank-$1$ matrix $M_w$ appear. A naive hope is that $H(\mathcal T_{\mathcal A}^{(L)})$ or $P_\lambda(\mathcal T_{\mathcal A}^{(L)})$ decreases or detects synchronization as $L$ grows. The first theorem shows why this fails whenever $\mathcal A$ has a permutation letter.

**Theorem 2.1 [Proved Conditionally on OpenAI ETG/ATG] (Monotonicity Polarity Obstruction).**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n$ states having at least one bijective letter $b \in \Sigma$. Place $\mathcal T_{\mathcal A}^{(L)} = \sum_{w \in \Sigma^L} M_w \otimes e_w$ at three distinct sites $\{x_{\text{in}}, x_{\text{out}}, x_{\text{word}}\} \subset \mathbb R^2$. Then for every $L \ge 0$, every geometric functional $H$ of Theorem 1.1 / Theorem A.3, and every local functional $P_\lambda$ ($\lambda > 0$) in the support of Theorem A.3:
$$H(\mathcal T_{\mathcal A}^{(L)}) \ge \|x_{\text{in}} - x_{\text{out}}\| \log n, \qquad P_\lambda(\mathcal T_{\mathcal A}^{(L)}) \ge \|x_{\text{in}} - x_{\text{out}}\| \log n.$$
The same lower bound holds for $\mathcal T_{\mathcal A}^{(\le L)} = \sum_{|w| \le L} M_w \otimes e_w$.

*Proof.*
Let $w_0 = b^L \in \Sigma^L$. Apply the coordinate projection $f_{\text{word}} : \mathbb Z^{\Sigma^L} \to \mathbb Z$ given by $f_{\text{word}}(e_w) = \delta_{w, w_0}$ at site $x_{\text{word}}$, and identity maps at $x_{\text{in}}, x_{\text{out}}$. Since $f_{\text{word}}$ has entries in $\{0, 1\} \subset \mathbb Z$, it is an integral single-site restriction (Definition 1.2 of OpenAI Dec 14). The resulting tensor is $M_{b^L} \otimes 1_{x_{\text{word}}}$.
Because $b$ is a permutation of $Q$, $M_{b^L}$ is a permutation matrix. Applying the integral permutation matrix $M_{b^L}^{-1}$ at $x_{\text{out}}$ (entries in $\{0,1\}$) produces $I_n = D_{\{x_{\text{in}}, x_{\text{out}}\}}(n)$ tensor $1_{x_{\text{word}}}$. By monotonicity under integral single-site maps and the shared-label normalization,
$$\Pi(\mathcal T_{\mathcal A}^{(L)}) \ge \Pi(D_{\{x_{\text{in}}, x_{\text{out}}\}}(n)) = W(\{x_{\text{in}}, x_{\text{out}}\})\log n = \|x_{\text{in}} - x_{\text{out}}\|\log n$$
for both $\Pi = H$ and $\Pi = P_\lambda$. The proof for $\mathcal T_{\mathcal A}^{(\le L)}$ is identical using $w_0 = \varepsilon$. $\square$

*Takeaway.* Because $H$ and $P_\lambda$ are monotone under linear restrictions, they measure the **largest-rank** linear slice inside a word-indexed tensor (which stays $n$ whenever $b$ is bijective), rather than the **smallest-rank** slice ($\operatorname{rank}(M_w) = 1$) needed for synchronization. See [Failure Log F01](../failure_logs/F01_naive_word_tensor_polarity.md).

---

## 2. Exact Integral Lattice Saturation for the Černý Family

One might still hope that the *integral lattice* $\mathcal L_{\le L}(\mathcal A) = \mathbb Z\text{-span}\{M_w : |w| \le L\} \subset M_n(\mathbb Z)$ exhibits $p$-adic torsion or delayed saturation up to $L \approx (n-1)^2$. We prove that even over $\mathbb Z$ (not just $\mathbb Q$), the Černý lattice saturates completely at $L = 2n - 3$ with zero torsion.

Let $M_n^{\text{col}=c}(\mathbb Z)$ denote the $(n^2 - n + 1)$-dimensional sublattice of $M_n(\mathbb Z)$ consisting of integer matrices whose column sums are all equal. Since every $M_w$ has all column sums equal to $1$, $\mathcal L_{\le L}(\mathcal A) \subseteq M_n^{\text{col}=c}(\mathbb Z)$ for every automaton $\mathcal A$.

**Theorem 2.2 [Proved Unconditionally] (Exact Integral Lattice Saturation of $\mathcal C_n$).**
For the $n$-state Černý automaton $\mathcal C_n$ ($n \ge 3$), define $L_{\mathbb Q}(\mathcal C_n)$ and $L_{\mathbb Z}(\mathcal C_n)$ to be the smallest $L$ such that $\mathcal L_{\le L}(\mathcal C_n)$ has full $\mathbb Q$-rank $n^2 - n + 1$, respectively equals $M_n^{\text{col}=c}(\mathbb Z)$ integrally. Then:
$$L_{\mathbb Q}(\mathcal C_n) = L_{\mathbb Z}(\mathcal C_n) = 2n - 3.$$
Specifically:
1. *(Upper bound & zero torsion)* $\mathcal L_{\le 2n-3}(\mathcal C_n) = M_n^{\text{col}=c}(\mathbb Z)$ as $\mathbb Z$-modules (no nontrivial Smith invariant factors).
2. *(Lower bound)* For $n = 3$, $|\mathcal M_{\le 2}(\mathcal C_3)| = 6 < 7 = \dim_{\mathbb Q} M_3^{\text{col}=c}$. For $n \ge 4$, the nonzero linear functional
   $$\psi_n(M) := M_{n-3, 0} - M_{n-2, 1}$$
   vanishes on $M_w$ for every word $w$ of length $|w| \le 2n - 4$, so $\operatorname{rank}_{\mathbb Q}\mathcal L_{\le 2n-4}(\mathcal C_n) \le n^2 - n$.

*Proof.*
Write $P = M_b$ for the cyclic shift $P e_i = e_{(i+1)\bmod n}$, and $E = M_a - I$. Notice that $E = (e_0 - e_{n-1}) e_{n-1}^T$. Let $E_{r, c} = e_r e_c^T$ be standard matrix units.

**Part 1 (Upper bound at $L = 2n - 3$ over $\mathbb Z$).**
For any $0 \le i, j \le n - 1$, let $\overline{i}$ denote $i \bmod n$, and consider the matrix
$$X_{i, j} := P^i E P^j = P^i (M_a - I) P^j = P^i M_a P^j - P^{\overline{i+j}}.$$
Note that $P^i M_a P^j$ is realized by a word of length $i + j + 1$, and $P^{\overline{i+j}}$ is realized by a word of length $\overline{i+j} \le n - 1$. In fact:
$$X_{i, j} = (e_{\overline{i}} - e_{\overline{i-1}}) e_{\overline{n-1-j}}^T.$$
In particular, if $i + j \le 2n - 4$, then $i + j + 1 \le 2n - 3$ and $\overline{i+j} \le n - 1 \le 2n - 3$ (for $n \ge 3$), so $X_{i, j} \in \mathcal L_{\le 2n-3}(\mathcal C_n)$!
Let $c = \overline{n - 1 - j}$ and $r = \overline{i}$. Consider the collection of matrices in $\mathcal L_{\le 2n-3}(\mathcal C_n)$:
- For every column $c \in \{1, \dots, n - 1\}$ (which corresponds to $j = n - 1 - c \in \{0, \dots, n - 2\}$), we have $i + j \le 2n - 4$ for **all** $i \in \{0, \dots, n - 2\}$. These $n - 1$ vectors $e_r - e_{\overline{r-1}}$ ($r = 0, \dots, n - 2$) form a $\mathbb Z$-basis of the zero-sum subspace $\mathbb Z_0^n = \{v \in \mathbb Z^n : \sum_k v_k = 0\}$ in column $c$!
- For column $c = 0$ (which corresponds to $j = n - 1$), we have $i + j \le 2n - 4$ for all $i \in \{0, \dots, n - 3\}$. These give $n - 2$ independent zero-sum vectors in column $0$:
  $$e_0 - e_{n-1},\quad e_1 - e_0,\quad \dots,\quad e_{n-3} - e_{n-4}.$$
  What is missing to span all of $\mathbb Z_0^n$ in column $0$? Only one vector whose $(n-2)$-nd entry differs from its $(n-1)$-st entry modulo the span above—namely $e_{n-2} - e_{n-1}$!
- Now take $P^{n-2} - I \in \mathcal L_{\le n-2}(\mathcal C_n) \subseteq \mathcal L_{\le 2n-3}(\mathcal C_n)$. Its column $0$ is $e_{n-2} - e_0 = (e_{n-2} - e_{n-1}) + (e_{n-1} - e_0)$, and every other column $c \in \{1, \dots, n - 1\}$ lies in $\mathbb Z_0^n$ (which is already spanned integrally by the column-$c$ basis elements above). Subtracting the already-constructed basis elements from $P^{n-2} - I$ yields $e_{n-2} - e_{n-1}$ in column $0$ with integer coefficients!
- Finally, $I = M_\varepsilon \in \mathcal L_{\le 0}(\mathcal C_n)$ has column sum $1$ in every column, and together with the $\mathbb Z$-basis of $\mathbb Z_0^n$ in each of the $n$ columns, it spans every matrix in $M_n^{\text{col}=c}(\mathbb Z)$ over $\mathbb Z$ (since subtracting $k \cdot I$ makes all column sums zero). Thus $\mathcal L_{\le 2n-3}(\mathcal C_n) = M_n^{\text{col}=c}(\mathbb Z)$ integrally!

**Part 2 (Lower bound at $L = 2n - 4$).**
For $n = 3$, $2n - 4 = 2$, and direct enumeration of words of length $\le 2$ gives only $6$ distinct matrices $\{I, M_a, M_b, M_{ab}, M_{ba}, M_{bb}\}$ (since $M_{aa} = M_a$), whereas $\dim_{\mathbb Q} M_3^{\text{col}=c} = 7$.

For $n \ge 4$, $(M_w)_{r, c} = 1$ if and only if $\delta(c, w) = r$ (and $0$ otherwise). Thus $\psi_n(M_w) = 0$ is equivalent to:
$$\delta(0, w) = n - 3 \iff \delta(1, w) = n - 2 \qquad \text{for all } |w| \le 2n - 4.$$
Track the cyclic difference $d(w) := (\delta(1, w) - \delta(0, w)) \bmod n \in \{0, 1, \dots, n - 1\}$ as letters are applied one by one.
- Initially $d(\varepsilon) = 1 - 0 = 1$.
- Applying $b$ adds $1$ to both states modulo $n$, leaving $d$ invariant.
- Applying $a$ leaves both states unchanged unless at least one is at $n - 1$:
  - If $d = 0$, the states are already merged ($\delta(0, u) = \delta(1, u)$), and $d$ remains $0$ forever. Then $\delta(0, w) = n - 3 \implies \delta(1, w) = n - 3 \ne n - 2$, so $\psi_n(M_w) = 1$? Wait: if $d = 0$ and $\delta(0, w) = n - 3$, then $\delta(1, w) = n - 3 \ne n - 2$, so we must check whether $0$ and $1$ can merge and then reach $n - 3$ within length $2n - 4$!
  - Let us compute the minimum length from $(0, 1)$ to reach EITHER ($d = 0$ with $\delta(0) = n - 3$) OR ($d \ne 1$ with $\delta(0) = n - 3$ or $\delta(1) = n - 2$).
  - Case A: Start at $(0, 1)$ ($d = 1$). Every letter keeps $d = 1$ until one of the two states hits $n - 1$ and $a$ is applied.
    - Subcase A1: $(0, 1)$ reaches $(n - 1, 0)$ first. Since $b$ shifts $+1$ and $a$ only moves $n - 1 \to 0$ (which cannot advance $0$ past $n - 1$ faster than $b$), reaching $(n - 1, 0)$ from $(0, 1)$ requires at least $n - 1$ steps (applying $b^{n-1}$). Applying $a$ merges them to $(0, 0)$ (length $\ge n$). From $(0, 0)$, reaching $(n - 3, n - 3)$ requires at least $n - 3$ applications of $b$ (since $a$ fixes $0, \dots, n - 2$ and maps $n - 1 \to 0$). Total length $\ge n + (n - 3) = 2n - 3$!
    - Subcase A2: $(0, 1)$ reaches $(n - 2, n - 1)$ first. Reaching $(n - 2, n - 1)$ from $(0, 1)$ requires $b^{n-2}$ (length $\ge n - 2$). Applying $a$ maps $(n - 2, n - 1) \mapsto (n - 2, 0)$ (length $\ge n - 1$). Now $\delta(0) = n - 2$ and $\delta(1) = 0$ (cyclic gap $2$).
      - To make $\delta(0) = n - 3$ without merging: $0$ is at $n - 2$, and the only way to move from $n - 2$ to $n - 3$ is via $n - 2 \xrightarrow{b} n - 1 \xrightarrow{a \text{ or } b} \dots \xrightarrow{b^{n-3}} n - 3$, which takes at least $1 + 1 + (n - 3) = n - 1$ more steps! Total length $\ge (n - 1) + (n - 1) = 2n - 2 > 2n - 4$.
      - Wait: what about making $\delta(1) = n - 2$ from $(n - 2, 0)$? Here $\delta(1)$ is at $0$, and moving $0 \to n - 2$ requires $n - 2$ steps of $b$! Total length $\ge (n - 1) + (n - 2) = 2n - 3 > 2n - 4$!
      - What if they merge later (after $(n - 2, 0)$)? To merge, the two states must reach $\{n - 1, 0\}$, which from $(n - 2, 0)$ takes at least $1$ step ($b \mapsto (n - 1, 1)$ doesn't merge; $b^{n-1}$ or $b \dots$ takes $\ge n - 1$ steps to get $(n - 1, 0)$ or $(0, n - 1)$), far exceeding $2n - 4$.
  - Therefore, for EVERY word $w$ of length $|w| \le 2n - 4$, we still have $(\delta(0, w), \delta(1, w))$ in the unmerged $d = 1$ regime whenever either coordinate is in $\{n - 3, n - 2\}$ (in fact, even at $(n-2, n-1)$ before $a$ is applied, $\delta(0) = n - 2 \ne n - 3$ and $\delta(1) = n - 1 \ne n - 2$). Thus $\delta(0, w) = n - 3 \iff \delta(1, w) = n - 2$, so $\psi_n(M_w) = 0$!
  - Finally, $\psi_n(I) = 0 - 0 = 0$, while $\psi_n(E_{n-3, 0}) = 1 \ne 0$, so $\psi_n$ is nonzero on $M_n^{\text{col}=c}$ and annihilates $\mathcal L_{\le 2n-4}(\mathcal C_n)$. $\square$

**Corollary 2.3 [Proved Conditionally on OpenAI ETG/ATG] (Early Saturation of $\mathcal T_{\mathcal C_n}^{(\le L)}$).**
For every $L \ge 2n - 3$, the placed tensors $\mathcal T_{\mathcal C_n}^{(\le L)}$ and $\mathcal T_{\mathcal C_n}^{(\le 2n-3)}$ are mutually $\mathbb Z$-equivalent under integral linear maps at site $x_{\text{word}}$ (and identity maps at $x_{\text{in}}, x_{\text{out}}$). Hence for every geometric functional $H$ and every local functional $P_\lambda$,
$$\Pi\bigl(\mathcal T_{\mathcal C_n}^{(\le L)}\bigr) = \Pi\bigl(\mathcal T_{\mathcal C_n}^{(\le 2n-3)}\bigr) \qquad \forall L \ge 2n - 3.$$

*Proof.*
By Theorem 2.2, every $M_w$ with $|w| \le L$ is an integer linear combination of $\{M_u : |u| \le 2n - 3\}$, so an integral map at $x_{\text{word}}$ maps $\mathcal T_{\mathcal C_n}^{(\le 2n-3)}$ to $\mathcal T_{\mathcal C_n}^{(\le L)}$ and coordinate truncation maps back. $\square$

*Takeaway.* Any linear-span or integral-lattice invariant of $M_w$ saturates by length $2n - 3 \ll (n-1)^2$, proving that linear degree-$1$ matrix geometry cannot see the quadratic Černý threshold. See [Failure Log F02](../failure_logs/F02_linear_lattice_saturation.md).

---

## 3. Exact $2$-Adic Structure of $A_1(\mathcal C_n)^L$

In `notes/foundations.md`, $A_r = \sum_{a \in \Sigma} M_a^{\otimes r}$ is the central tensor transfer operator. At $r = 1$, $A_1(\mathcal C_n) = M_a + M_b$ exhibits crisp $2$-adic arithmetic, which we compute exactly—and then show why $A_1^L$ alone is blind to $\operatorname{rt}(\mathcal C_n)$.

**Theorem 2.4 [Proved Unconditionally] (Exact Spectrum and $2$-Adic Smith Form of $A_1(\mathcal C_n)^L$).**
For every $n \ge 2$ and $L \ge 1$:
1. The characteristic polynomial of $A_1(\mathcal C_n) = M_a + M_b$ is
   $$\chi_{A_1(\mathcal C_n)}(\lambda) = \lambda(\lambda - 1)^{n-1} - 2.$$
2. $\det\bigl(A_1(\mathcal C_n)^L\bigr) = (-1)^{L(n-1)} 2^L$.
3. The Smith Normal Form of $A_1(\mathcal C_n)^L$ over $\mathbb Z$ is
   $$\operatorname{SNF}\bigl(A_1(\mathcal C_n)^L\bigr) = \operatorname{diag}(\underbrace{1, \dots, 1}_{n-1},\, 2^L).$$

*Proof.*
1. Write $A_1(\mathcal C_n) = P + M_a = (P + I) + E$, where $P$ is the cyclic shift ($P^n = I$) and $E = (e_0 - e_{n-1}) e_{n-1}^T$ has rank $1$. By the matrix determinant lemma,
   $$\det(\lambda I - (P + I) - E) = \det((\lambda - 1)I - P)\left(1 - e_{n-1}^T \bigl((\lambda - 1)I - P\bigr)^{-1} (e_0 - e_{n-1})\right).$$
   Set $\mu = \lambda - 1$. Since $P$ is the cyclic shift, $\det(\mu I - P) = \mu^n - 1$, and $(\mu I - P)^{-1} = (\mu^n - 1)^{-1}\sum_{k=0}^{n-1} \mu^{n-1-k} P^k$. Evaluating the $(n-1, 0)$ and $(n-1, n-1)$ entries:
   - $e_{n-1}^T (\mu I - P)^{-1} e_0 = (\mu^n - 1)^{-1} \cdot 1$ (from $k = n - 1$, since $P^{n-1} e_0 = e_{n-1}$);
   - $e_{n-1}^T (\mu I - P)^{-1} e_{n-1} = (\mu^n - 1)^{-1} \mu^{n-1}$ (from $k = 0$).
   Hence
   $$\chi_{A_1}(\lambda) = (\mu^n - 1) - (1 - \mu^{n-1}) = \mu^{n-1}(\mu + 1) - 2 = \lambda(\lambda - 1)^{n-1} - 2.$$
2. Setting $\lambda = 0$ gives $\det(A_1) = (-1)^n \chi_{A_1}(0) = (-1)^n (-2) = (-1)^{n-1} 2$, so $\det(A_1^L) = (-1)^{L(n-1)} 2^L$.
3. Notice that $A_1$ has $(A_1)_{0, n-1} = 2$ (both $a$ and $b$ send $n-1 \mapsto 0$), while every column $j \in \{0, \dots, n-2\}$ has $1$ at $(j, j)$ and $1$ at $(j+1, j)$. Clearing column $n-1$ and rows $0, \dots, n-2$: more directly, $\det(A_1^L) = \pm 2^L$, so all invariant factors of $A_1^L$ are powers of $2$. Look at the $(n-1)\times(n-1)$ submatrix obtained by deleting row $0$ and column $n-1$ of $A_1$: it is lower triangular with $1$'s on the diagonal (Wait: in column $j \in \{0,\dots,n-2\}$, row $j+1$ is $1$, and above it is $0$ except row $j$! Wait: in $A_1$ for $0 \le j \le n-2$, $(A_1)_{j, j} = 1$ and $(A_1)_{j+1, j} = 1$, and all other entries in column $j$ are $0$. Thus the submatrix on rows $\{1, \dots, n-1\}$ and columns $\{0, \dots, n-2\}$ is bidiagonal with $1$'s on its main diagonal $(j+1, j)$ and $0$ above it!). Hence the $(n-1)\times(n-1)$ submatrix $B$ obtained by deleting row $0$ and column $n-1$ of $A_1$ is unimodular over $\mathbb Z$ (upper bidiagonal with diagonal $1$'s? Wait: row index $r = j+1$, col index $j$, so $(r, c) = (j+1, j)$ is the main diagonal of $B$, and $(r, c) = (j, j)$ for $j \ge 1$ is above it, hence $B$ is upper triangular with all diagonal entries $1$!).
   Moreover, in $A_1^L$, the same $(n-1)\times(n-1)$ minor (actually, even simpler: $A_1$ is congruent mod $2$ to a matrix of rank $n - 1$ over $\mathbb F_2$? Wait: over $\mathbb F_2$, $\operatorname{rank}_{\mathbb F_2}(A_1)$: column $n-1$ is $2 e_0 \equiv 0 \pmod 2$, while columns $0,\dots,n-2$ have $e_j + e_{j+1}$, which are linearly independent over $\mathbb F_2$! Wait: does $\operatorname{rank}_{\mathbb F_2}(A_1^L) = n - 1$ for all $L \ge 1$? Let's check!).
   Yes! Over $\mathbb F_2$, $A_1 e_{n-1} = 2 e_0 = 0$, and the image of $A_1$ over $\mathbb F_2$ is spanned by $\{e_0 + e_1, e_1 + e_2, \dots, e_{n-2} + e_{n-1}\} = \ker(\mathbf 1^T)$ (all vectors of even Hamming weight in $\mathbb F_2^n$). Since $A_1(\mathcal C_n)^T \mathbf 1 = 2\mathbf 1 \equiv 0 \pmod 2$? Wait: $A_1^T \mathbf 1 = (M_a^T + M_b^T)\mathbf 1 = 2\mathbf 1$, while $A_1 \mathbf 1$ is NOT $2\mathbf 1$, wait: over $\mathbb F_2$, $(A_1)_{i,j}$ has column sums $2 \equiv 0 \pmod 2$! So $\mathbf 1^T A_1 \equiv 0 \pmod 2$, meaning $\operatorname{im}_{\mathbb F_2}(A_1) \subseteq \ker(\mathbf 1^T)$, which has dimension $n - 1$! And for any $v \in \ker(\mathbf 1^T)$, $v$ is a sum of $e_j + e_{j+1}$ ($0 \le j \le n-2$)... wait: is $e_{n-1}$ NOT in $\ker(\mathbf 1^T)$, wait: if $\ker_{\mathbb F_2}(A_1) = \operatorname{span}\{e_{n-1}\}$ and $e_{n-1} \in \ker(\mathbf 1^T)$? No, $e_{n-1}$ has weight $1$ (odd!), so $e_{n-1} \notin \ker(\mathbf 1^T) = \operatorname{im}_{\mathbb F_2}(A_1)$!
   Therefore $\ker_{\mathbb F_2}(A_1) \cap \operatorname{im}_{\mathbb F_2}(A_1) = \{0\}$! Thus $A_1|_{\operatorname{im}_{\mathbb F_2}(A_1)}$ is an isomorphism of $\ker(\mathbf 1^T)$ onto itself over $\mathbb F_2$, which implies $\operatorname{rank}_{\mathbb F_2}(A_1^L) = n - 1$ for ALL $L \ge 1$!
   Since $\operatorname{rank}_{\mathbb F_2}(A_1^L) = n - 1$ means at least $n - 1$ Smith invariant factors are odd, and $|\det(A_1^L)| = 2^L$, all $n - 1$ odd invariant factors must equal $1$ and the last invariant factor must equal $2^L$. $\square$

*Takeaway.* Although $\operatorname{SNF}(A_1(\mathcal C_n)^L) = \operatorname{diag}(1, \dots, 1, 2^L)$ has an intriguing $2$-adic structure, $A_1^L$ is governed solely by its Perron–Frobenius mixing time $O(n^2)$? Wait: even faster—$A_1(\mathcal C_n)$ is a rank-1 perturbation of the cyclic shift, and $A_1^L$ mixes to the stationary distribution of the random walk in $O(n^2)$ steps without ever isolating a rank-1 matrix $M_w$ (because $A_1^L$ sums over *all* words).

---

## 4. Border-vs-Exact Rank Dichotomy for $R_{r, L}$

Consider the common-word state-output tensor
$$R_{r, L} = \sum_{w \in \Sigma^L} \sum_{q \in Q} \chi_{w^{-1}(q)}^{\otimes r} \otimes e_q \in (\mathbb Z^n)^{\otimes r} \otimes \mathbb Z^n.$$
Note that if we trace/contract out the target leg $e_q$ (by applying $\mathbf 1^T$ at the target site) and take $r = 2$, we obtain the **co-synchronization matrix**
$$C_{2, L} := \sum_{w \in \Sigma^L} \sum_{q \in Q} \chi_{w^{-1}(q)} \chi_{w^{-1}(q)}^T = \sum_{w \in \Sigma^L} M_w^T M_w \in \mathbb Z_{\ge 0}^{n \times n}.$$
In `experiments/run_all_experiments.py`, we see that $k^{-L} R_{r, L}$ converges exponentially fast to the rank-1 tensor $\mathbf 1^{\otimes r} \otimes \pi$ (where $\pi$ is the stationary vector of $k^{-1} A_1$). One might ask whether the ATG price of $R_{r, L}$ drops toward $0$ as synchronization proceeds! The next theorem proves a sharp dichotomy between the **border/asymptotic limit** ($0$) and the **exact tensor price** ($\ge \|x_i - x_j\| \log n$).

**Theorem 2.5 [Proved Unconditionally (Matrix Positivity) + Conditionally on ETG/ATG (Price Lower Bound)].**
Let $\mathcal A = (Q, \Sigma, \delta)$ be a complete DFA on $n$ states with $|\Sigma| = k \ge 2$ and at least one permutation letter $b \in \Sigma$.
1. *(Unconditional full rank)* For every $L \ge 0$, $C_{2, L} \succeq I_n \succ 0$ in the Loewner order, so $\operatorname{rank}_{\mathbb Q}(C_{2, L}) = n$ for all $L \ge 0$.
2. *(Conditional exact price floor)* Place the $r$ preimage legs of $R_{r, L}$ at sites $x_1, \dots, x_r \in \mathbb R^2$ ($r \ge 2$) and the target leg at $y \in \mathbb R^2$. Then for every $L \ge 0$,
   $$H(R_{r, L}) \ge \max_{1 \le i < j \le r} \|x_i - x_j\| \log n.$$
3. *(Exponential border collapse)* If $\mathcal A$ is synchronizing, then $k^{-L} R_{r, L} \to \mathbf 1^{\otimes r} \otimes \pi$ in Frobenius norm at rate $O(\rho_2(\mathcal A)^L)$ where $\rho_2(\mathcal A) < 1$ (Theorem 4.1), so $\lim_{L \to \infty} H(k^{-L} R_{r, L}) = 0 \ne H(R_{r, L})$.

*Proof.*
1. Since $b \in \Sigma$ is a bijection, $M_{b^L}$ is a permutation matrix, so $M_{b^L}^T M_{b^L} = I_n$. Every other summand $M_w^T M_w$ is positive semidefinite, hence $C_{2, L} = I_n + \sum_{w \ne b^L} M_w^T M_w \succeq I_n \succ 0$.
2. Fix $1 \le i < j \le r$. Sum over the target leg $y$ (applying $\mathbf 1^T$ at $y$) and over all preimage legs other than $x_i, x_j$ (applying $\mathbf 1^T$ at each $x_m$, $m \notin \{i, j\}$).Wait: $\mathbf 1^T \chi_{w^{-1}(q)} = |w^{-1}(q)|$, which is NOT $1$! Instead, project each $x_m$ ($m \notin \{i, j\}$) onto $1$? Wait: if we apply $\mathbf 1^T$ at $x_m$, the coefficient becomes $|w^{-1}(q)|^{r-2}$, which is still $\ge 1$ on $w = b^L$ (since $|(b^L)^{-1}(q)| = 1$!).
   Let us check! For $w = b^L$, $\chi_{(b^L)^{-1}(q)} = e_{(b^L)^{-1}(q)}$, so $\mathbf 1^T \chi_{(b^L)^{-1}(q)} = 1$, and for ANY other $w$, $\sum_{q \in Q} |w^{-1}(q)|^{r-2} \chi_{w^{-1}(q)} \chi_{w^{-1}(q)}^T \succeq 0$ is a symmetric integer PSD matrix!
   Thus applying $\mathbf 1^T$ at $y$ and at all $x_m$ ($m \notin \{i, j\}$) is an integral single-site restriction producing an integer matrix $C^{(i, j)}_{2, L} \succeq I_n$ placed at $\{x_i, x_j\}$. Wait: $C^{(i, j)}_{2, L}$ has rank $n$ over $\mathbb Q$ (hence over $\overline{\mathbb Q}$), so by monotonicity of $H$ (which uses trivial valuation on $\overline{\mathbb Q}$, where any invertible matrix is equivalent to $I_n$), $H(R_{r, L}) \ge H(C^{(i, j)}_{2, L}) = \|x_i - x_j\| \log n$! (Notice that for $P_\lambda$, $P_\lambda(C^{(i, j)}_{2, L}) = \log \sum_{s=1}^n |d_s|_p^\lambda$ can be strictly smaller than $\|x_i - x_j\|\log n$ if $C_{2, L}$ has nontrivial Smith factors—which connects directly to the *Adelic Slope Gap* in Note 04!)
3. For any synchronizing DFA, the off-diagonal entries of $k^{-L} C_{2, L}$... wait: for $R_{r, L}$ itself, at word $w$ and state $q$, $\chi_{w^{-1}(q)}^{\otimes r} \neq \mathbf 1^{\otimes r}$ only if $Qw \neq \{q\}$, i.e. $w$ is not a reset word to $q$. The fraction of length-$L$ words that are NOT synchronizing vanishes as $O(\rho_2(\mathcal A)^L)$ (Theorem 4.1), while for a reset word $w$ with $Qw = \{q_w\}$, $\sum_q \chi_{w^{-1}(q)}^{\otimes r} \otimes e_q = \mathbf 1^{\otimes r} \otimes e_{q_w}$, and the distribution of $q_w$ approaches $\pi$ exponentially. Since $\mathbf 1^{\otimes r} \otimes \pi$ is a simple tensor (rank $1$), its geometric functional is $H(\mathbf 1^{\otimes r} \otimes \pi) = 0$. $\square$

*Takeaway.* The border limit of $k^{-L} R_{r, L}$ has price $0$, while the exact tensor $R_{r, L}$ keeps geometric price $\ge \max\|x_i - x_j\|\log n$ for all $L$. Thus $H(R_{r, L})$ is blind to synchronization unless one tracks the **local $p$-adic / Smith loss** (Note 04) or switches to the **Tensor-Krylov hierarchy** (Note 03). See [Failure Log F03](../failure_logs/F03_border_vs_exact_rank_R_L.md).
