# F03: Exact vs. Border Rank Dichotomy for $R_{r, L}$ and $C_{2, L}$

**Status:** Invalidated for the geometric functional $H$; partially revived via the **Adelic Slope Gap $\gamma_2$**.  
**Related Theorems:** [Theorem 2.5](../notes/02_obstructions_and_polarity.md#4-border-vs-exact-rank-dichotomy-for-r_rl) (`notes/02_obstructions_and_polarity.md`) and [Theorem 4.3](../notes/04_exterior_square_and_spectral_geometry.md#3-the-adelic-slope-gap-of-c_2l) (`notes/04_exterior_square_and_spectral_geometry.md`).

---

## 1. Original Idea & Mathematical Motivation
Consider the averaged state-output tensor $R_{r, L} = \sum_{w \in \Sigma^L}\sum_{q \in Q} \chi_{w^{-1}(q)}^{\otimes r} \otimes e_q$ and its $r = 2$ contraction $C_{2, L} = \sum_{|w|=L} M_w^T M_w$. As $L \to \infty$, $k^{-L} R_{r, L} \to \mathbf 1^{\otimes r} \otimes \pi$ (a rank-$1$ simple tensor!). The hope was that $H(R_{r, L})$ would reflect this collapse toward $0$, allowing ATG comparison bounds on $R_{r, L}$ to bound the convergence rate or reset threshold.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Proposition:* For large $L$ (specifically $L \ge \operatorname{rt}(\mathcal A)$ or $L = \Theta(n^2)$), $H(R_{r, L})$ decreases or drops below $\|x_i - x_j\| \log n$, approaching $0$ as $k^{-L} R_{r, L}$ approaches rank $1$.

## 3. Concrete Mathematical Obstacles Encountered
For any synchronizing automaton with a permutation letter $b$, $M_{b^L}^T M_{b^L} = I_n$ contributes an identity matrix inside $C_{2, L} \succeq I_n \succ 0$. Hence $C_{2, L}$ has **exact rank $n$ over $\mathbb Q$** for ALL $L \ge 0$, even though $k^{-L} C_{2, L} \to J_n$ (rank $1$) exponentially fast! Because the geometric functional $H$ of OpenAI ETG/ATG uses the trivial valuation and is **not** lower-semicontinuous in the border limit, $H(R_{r, L}) \ge \max_{i<j}\|x_i - x_j\|\log n$ stays frozen for all $L \ge 0$, while $H(k^{-L} R_{r, L}) \to 0$.

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
- **Theorem 2.5** proves $C_{2, L} \succeq I_n \succ 0$ unconditionally for all $L \ge 0$ whenever $\Sigma$ contains a permutation letter.
- In `experiments/results/cerny_spectrum.json`, for $\mathcal C_3, \mathcal C_4, \mathcal C_5$ ($L = 1, \dots, 8$), $\operatorname{rank}_{\mathbb Q}(C_{2, L}) = n$ at every length, while the eigenvalues collapse exponentially toward $(n k^L, 0, \dots, 0)$, producing huge last Smith invariant factors (e.g. $d_4 = 2098353513$ at $n = 4, L = 8$).

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
Border rank collapse (exponentially small singular values $\lambda_2, \dots, \lambda_n = O((k\rho_2)^L)$) is **invisible** to the geometric rank functional $H$, which treats all nonzero singular values equally. However, it IS visible in the **ratio between $\|C_{2, L}\|_F$ and $|\det C_{2, L}|^{1/n}$**, which measures the **Adelic Height / Smith Factor Gap**! This insight led directly to Theorem 4.3 (`gamma_2(A) >= ((n-1)/n) log(1/rho_2(A)) > 0`), turning a failure of $H$ into a quantitative spectral-adelic invariant.

## 6. Additional Conditions Under Which the Route May Revive
- Using **approximate / two-error ATG** (`Theorem 1.1` of Dec 11, 2026: $Y = Z + G + L$ with small Euclidean error $L$) at scale $L$ normalized by $k^{-L}$: the border error $\|k^{-L} C_{2, L} - J_n\|_F$ becomes small once $L \gg (1 - \rho_2)^{-1}$, which matches the mixing time $\Theta(n^3)$ on $\mathcal C_n$ rather than $\operatorname{rt}(\mathcal C_n) = (n-1)^2$.
- Tracking the **local $p$-adic / Smith loss** $H(C_{2, L}) - P_\lambda(C_{2, L})$ instead of $H$ alone directly detects synchronization speed (Theorem 4.3).
