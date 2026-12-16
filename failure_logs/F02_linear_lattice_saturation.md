# F02: Transition Lattice $\mathcal L_{\le L}(\mathcal A)$ Saturation and Degree-1 $p$-Adic Torsion

**Status:** Invalidated as a bound on $\operatorname{rt}(\mathcal A)$.  
**Related Theorems:** [Theorem 2.2 & Corollary 2.3](../notes/02_obstructions_and_polarity.md#2-exact-integral-lattice-saturation-for-the-cerny-family) (`notes/02_obstructions_and_polarity.md`).

---

## 1. Original Idea & Mathematical Motivation
Individual matrices $M_w$ have field-independent rank $|Qw|$, so arithmetic geometry over $\mathbb Z$ and $\mathbb F_p$ must come from **combinations** of matrices. A natural candidate is the transition lattice
$$\mathcal L_{\le L}(\mathcal A) := \mathbb Z\text{-span}\{M_w : |w| \le L\} \subset M_n^{\text{col}=c}(\mathbb Z).$$
The hope was that either (a) $\dim_{\mathbb Q} \mathcal L_{\le L}(\mathcal C_n)$ would grow slowly up to $\Theta(n^2)$, or (b) $\mathcal L_{\le L}(\mathcal C_n)$ would carry nontrivial Smith Normal Form torsion (missing primes $p$) until $L = (n - 1)^2$.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Proposition A:* $L_{\mathbb Q}(\mathcal C_n)$ or $L_{\mathbb Z}(\mathcal C_n)$ is $\Omega(n^2)$, or at least nontrivial Smith invariant factors persist beyond $L = O(n)$ and vanish only when reset words enter $\mathcal L_{\le L}$.

## 3. Concrete Mathematical Obstacles Encountered
Because $M_n^{\text{col}=c}(\mathbb Z)$ has dimension $n^2 - n + 1$ and $\mathcal C_n$ generates it rapidly using short cyclic shifts $P^i (M_a - I) P^j$ with $i + j \le 2n - 4$, both rational rank and integral Smith Normal Form saturate completely in **linear** word length $2n - 3$.

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- **Theorem 2.2 [Proved Unconditionally]** proves $L_{\mathbb Q}(\mathcal C_n) = L_{\mathbb Z}(\mathcal C_n) = 2n - 3$ for all $n \ge 3$, with **zero** nontrivial Smith torsion at every $L \ge 0$!
- Verified in `experiments/results/cerny_spectrum.json` and `src/verify_theorems.py`:
  - $n = 3$: $L_{\mathbb Q} = L_{\mathbb Z} = 3$ ($\operatorname{rt} = 4$).
  - $n = 4$: $L_{\mathbb Q} = L_{\mathbb Z} = 5$ ($\operatorname{rt} = 9$).
  - $n = 5$: $L_{\mathbb Q} = L_{\mathbb Z} = 7$ ($\operatorname{rt} = 16$).
  - $n = 6$: $L_{\mathbb Q} = 9$ ($\operatorname{rt} = 25$).
- Worse still, on `CPR4` ($n = 4, \operatorname{rt} = 9$) we measured $L_{\mathbb Q} = 3$, and on `Kari6` ($n = 6, \operatorname{rt} = 25$) we measured $L_{\mathbb Q} = 7$.

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
Degree-$1$ matrix span only sees **pairwise/pointwise reachability** ($O(n)$ depth), never **subset-size or topological obstructions** ($\Theta(n^2)$ depth). However, the exact dual annihilator $\psi_n(M) = M_{n-3, 0} - M_{n-2, 1}$ revealed how clean dual linear functionals witness exact lower bounds on saturation—directly inspiring the **Graph-Euler degree-3 functional** $\Omega_{G, v}$ and the **Tensor-Krylov hierarchy** $\mathcal I_{\le r}(Q)$ in Note 03, where $\tau_3(\mathcal C_n)$ jumps to $(n - 1)^2$!

## 6. Additional Conditions Under Which the Route May Revive
- Replacing the linear span of $M_w$ by the **nonnegative cone** $\operatorname{cone}\{M_w : |w| \le L\}$ or by **higher-degree tensor powers** $\chi_{w^{-1}(q)}^{\otimes r}$ ($r \ge 2$) avoids premature linear cancellation and restores exact sensitivity up to $(n - 1)^2$ (Theorem 3.4, Problem 2 of Note 05).
