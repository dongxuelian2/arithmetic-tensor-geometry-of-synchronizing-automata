# 05. Conjectures, Open Problems, and Round 2 Directions

This note collects the concrete mathematical conjectures and open problems emerging directly from Round 1's theorems and computational experiments.

---

## Problem 1: Classification of Extremal Automata by Tensor-Synchronization Order $\sigma_{\mathbb Q}(\mathcal A)$

In Note 03 (Theorem 3.4) and `experiments/results/extremal_automata.json`, we found:
- $\sigma_{\mathbb Q}(\mathcal C_n) = 3$ for all $n \ge 3$ (verified unconditionally for all $n \ge 3$).
- `CPR4` ($n = 4, \operatorname{rt} = 9$) has $\sigma_{\mathbb Q}(\text{CPR4}) = 4 = n$.
- `Kari6` ($n = 6, \operatorname{rt} = 25$) has $\sigma_{\mathbb Q}(\text{Kari6}) = 6 = n$.
- Exhaustively on $n = 3$ ($51$ classes), $\sigma_{\mathbb Q} \in \{1, 2, 3\}$ with only $2$ classes reaching $\sigma_{\mathbb Q} = 3$. On $300$ random binary synchronizing DFAs at $n = 5$, $\sigma_{\mathbb Q} \in \{1, 2, 3, 4\}$.

**Conjecture 5.1 [Conjecture / Open Problem].**
For every $n \ge 4$ and every synchronizing binary DFA $\mathcal A$ on $n$ states:
1. Does $\sigma_{\mathbb Q}(\mathcal A) = 3$ together with $\operatorname{rt}(\mathcal A) = (n - 1)^2$ force $\mathcal A$ to be isomorphic to $\mathcal C_n$ (or to have a cyclic-interval backward preimage lattice)?
2. Conversely, do all known non-Černý extremal automata with $\operatorname{rt}(\mathcal A) = (n - 1)^2$ (Trahtman's $3$-, $4$-, $5$-, $6$-state slow families, Roman's families, etc.) satisfy $\sigma_{\mathbb Q}(\mathcal A) > 3$ (or even $\sigma_{\mathbb Q}(\mathcal A) = n$)?
3. More broadly, is $\tau_2^{\mathbb Q}(\mathcal A) \le \binom{n}{2}$ (or $O(n^2)$ with small constant) true for ALL synchronizing automata, or can $\tau_2^{\mathbb Q}(\mathcal A)$ approach the full Krylov bound $\binom{n+1}{2} - 1$?

---

## Problem 2: Conic / Completely-Positive Tensor-Krylov Relaxation

Notice why $\tau_2^{\mathbb Q}(\mathcal C_n, 0) = \binom{n}{2}$ falls short of $(n - 1)^2$: over $\mathbb Q$ or $\mathbb Z$, signed linear combinations can cancel non-cyclic pairs to manufacture $\mathbf 1_{\le 2}$ early. What if we replace the **linear span** $K_L^{(r)}(\mathcal A, q; \mathbb R)$ by the **conic hull**
$$K_L^{(r), +}(\mathcal A, q) := \operatorname{cone}\bigl\{\chi_{w^{-1}(q)}^{\otimes r} : |w| \le L\bigr\} \subset \mathbb R_{\ge 0}^{n^r},$$
or more generally by the **completely positive / sum-of-squares cone**?

**Observation 5.1 [Proved Unconditionally] (Conic Obstruction on $\mathcal C_n$).**
Even at degree $r = 2$, $\mathbf 1^{\otimes 2} \notin K_L^{(2), +}(\mathcal C_n, 0)$ for ALL $L < (n - 1)^2$! Indeed, for any proper subset $A \subsetneq Q$, the linear functional $\Psi_+(X) := \langle J_n - (n - 1) I_n, X \rangle$? Wait: $\Phi_{n-1}(\chi_A^{\otimes 2}) = |A|(|A| - (n - 1)) \le 0$ for ALL $|A| \le n - 1$ (since $|A| \ge 0$ and $|A| - (n - 1) \le 0$)! Meanwhile $\Phi_{n-1}(\mathbf 1^{\otimes 2}) = n(n - (n - 1)) = n > 0$!
Wait—that holds for **EVERY** synchronizing automaton on $n$ states, because any $A \subsetneq Q$ has $|A| \le n - 1$, so $\Phi_{n-1}(\chi_A^{\otimes 2}) = |A|(|A| - n + 1) \le 0$, proving $\tau_2^+(\mathcal A, q) = \operatorname{rt}_q(\mathcal A)$ trivially!
*Better question*: Define the **fractional conic hitting time** $\tau_{r, \epsilon}^+(\mathcal A, q)$ to be the smallest $L$ such that $\mathbf 1_{\le r} - \epsilon (\dots)$ lies in $K_L^{(r), +}$, OR study the **SDP / non-negative rank of the dual cone** separated by $\Phi_k$ at intermediate sizes $k$ (extending Theorem 3.5(3)). Can semidefinite / conic relaxations of $K_L^{(2), +}$ prove subcubic upper bounds on subset extension without falling back to the trivial $\binom{n+1}{2} - 1$ dimension bound?

---

## Problem 3: Arithmetic Torsion Gaps $\tau_r^{\mathbb F_p} - \tau_r^{\mathbb Q}$ and $\tau_r^{\mathbb Z} - \tau_r^{\mathbb Q}$

In Note 03 and `experiments/results/arithmetic_torsion_gaps.json`, we exhibited 5-state automata with $\tau_2^{\mathbb F_2} = \tau_2^{\mathbb Q} + 1$ and $\tau_2^{\mathbb F_3} = \tau_2^{\mathbb Q} + 1$.

**Open Questions:**
1. Can an arithmetic torsion gap occur already at $r = 1$ ($\tau_1^{\mathbb F_p}(\mathcal A, q) > \tau_1^{\mathbb Q}(\mathcal A, q)$)? (In our random samples on $n = 4, 5$, none were seen for $r = 1$, though $r = 1$ torsion is theoretically possible when a $\{0,1\}$ matrix has a nontrivial $\det = \pm p$ before saturating.)
2. Does there exist a synchronizing automaton where $\tau_r^{\mathbb Z}(\mathcal A, q) > \max\bigl(\tau_r^{\mathbb Q}(\mathcal A, q), \sup_{p \text{ prime}} \tau_r^{\mathbb F_p}(\mathcal A, q)\bigr)$ (meaning the obstruction comes from a higher prime power $p^e$, $e \ge 2$, detected by $\mathbb Z_p$ rather than $\mathbb F_p$)?
3. How large can $\tau_r^{\mathbb Z}(\mathcal A, q) - \tau_r^{\mathbb Q}(\mathcal A, q)$ be as a function of $n$ and $r$?

---

## Problem 4: Genuinely Multi-Site ($r \ge 3$) Placed Tensors and the Half-Perimeter Advantage

As shown in [Failure Log F01](../failure_logs/F01_naive_word_tensor_polarity.md) and [Failure Log F03](../failure_logs/F03_border_vs_exact_rank_R_L.md), 2-site matrices cannot distinguish genuine tensor entanglement from cut-rank (and their adelic comparison reduces to Smith Normal Form, Proposition 1.1). In the OpenAI ETG/ATG papers, the key geometric phenomenon only appears at **$r \ge 3$ sites**: for an equilateral triangle of unit sides, sharing a single bit among $3$ vertices costs $3/2$, whereas each pairwise cut only sees rank $2$ (cost $1$).

**Open Direction:**
Construct a **3-site or $r$-site word-filtering tensor network** for a synchronizing automaton $\mathcal A$ (analogous to the column-filter construction of *An exponential bound for sunflowers*, Nov 24, 2026) in which:
- $r$ copies of an unknown word $w \in \Sigma^L$ (or a state tuple $(q_1, \dots, q_r)$) are fed into sites placed on a triangle/polygon;
- Non-synchronizing tuples are filtered out (killed or bounded in local norm / divisibility), while synchronizing words contribute a shared diagonal;
- The **half-perimeter excess** $W(S) - \sum \text{cut widths}$ yields a nontrivial upper bound on $\operatorname{rt}(\mathcal A)$ or a lower bound on the number of non-synchronizing words.

See [Failure Log F04](../failure_logs/F04_triangle_sunflower_filtering.md) for our first Round 1 attempt along these lines and the exact obstruction encountered (word-count growth $k^L$ swamps the geometric gap unless words are compressed to states).

---

## Problem 5: Exact Continuum Limit of $n^3(1 - \rho_2(\mathcal C_n))$

In Note 04 (§4), exact eigenvalues of $B_2(\mathcal C_n)$ up to $n = 24$ show $n^3(1 - \rho_2(\mathcal C_n))$ decreasing smoothly to $1.314994$ at $n = 24$.

**Conjecture 5.2 [Conjecture / Open Problem].**
Prove analytically that $\lim_{n \to \infty} n^3\bigl(1 - \rho_2(\mathcal C_n)\bigr) = c_*$ exists and determine its exact closed form (for instance comparing against $\pi^2 / 8 \approx 1.23370$ or solving the exact secular equation of the rank-2 boundary perturbation of the cyclic shift on unordered pairs).
