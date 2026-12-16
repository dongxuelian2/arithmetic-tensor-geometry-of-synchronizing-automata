# F06: Non-Universality of $\mathcal B_{\operatorname{rt}-1}(\mathcal A, q)$ Simplicial Homology

**Status:** Invalidated as a universal lower-bound witness for $\operatorname{rt}(\mathcal A)$.  
**Related Theorem:** [Theorem 6.3](../notes/06_algebraic_topology_and_simplicial_complexes.md#3-backward-preimage-complex-mathcal-b_lmathcal-a-q-and-černý-sphere-transitions) (`notes/06_algebraic_topology_and_simplicial_complexes.md`) and [Note 13 §2](../notes/13_bridge_to_prior_cerny_research.md).

---

## 1. Original Idea & Mathematical Motivation
On the Černý family $\mathcal C_n$, Theorem 6.3 proves that the backward preimage simplicial complex $\mathcal B_L(\mathcal C_n, 0)$ undergoes crisp topological phase transitions, culminating in $\mathcal B_{(n-1)^2 - 1}(\mathcal C_n, 0) = \partial\Delta^{n-1} \simeq S^{n-2}$ ($\tilde\beta_{n-2} = 1$) right before collapsing to the contractible simplex $\Delta^{n-1}$ at $L = (n - 1)^2$. Moreover, `CPR4` ($\tilde\beta_2(\mathcal B_8) = 1$) and `Kari6` ($\tilde\beta_4(\mathcal B_{24}) = 1$) exhibit the exact same top-dimensional $(n - 2)$-sphere homology at $L = \operatorname{rt} - 1$!
A natural conjecture was that **every** slowly synchronizing DFA (or every DFA with $\sigma_{\mathbb Q}(\mathcal A) \ge 3$) must possess nontrivial reduced homology $\tilde H_*(\mathcal B_{\operatorname{rt}-1}(\mathcal A, q_{\min}); \mathbb Q) \ne 0$ immediately before $\operatorname{rt}(\mathcal A)$.

## 2. Attempted Propositions & Proof Sketches
- *Attempted Proposition:* For any synchronizing DFA on $n \ge 3$ states with $\operatorname{rt}(\mathcal A) \ge n$ (or $\sigma_{\mathbb Q}(\mathcal A) \ge 3$), $\mathcal B_{\operatorname{rt}-1}(\mathcal A, q)$ has $\tilde\beta_k^{\mathbb Q}(\mathcal B_{\operatorname{rt}-1}) > 0$ for some $k \ge 1$ (specifically $k = n - 2$ when $\operatorname{rt}$ is large).

## 3. Concrete Mathematical Obstacles Encountered
Simplicial homology of $\mathcal B_L(\mathcal A, q)$ depends only on the **downward closure** of $\{w^{-1}(q) : |w| \le L\}$, not on the linear span of the exact indicator vectors $\phi_{\le r}(\chi_{w^{-1}(q)})$:
- If the maximal facets of $\mathcal B_{\operatorname{rt}-1}$ cover all $(n - 1)$-subsets of $Q$ (as in $\mathcal C_n$, `CPR4`, `Kari6`), $\mathcal B_{\operatorname{rt}-1} = \partial\Delta^{n-1} \simeq S^{n-2}$.
- However, if even a **single** $(n - 1)$-subset $Q \setminus \{v\}$ is omitted from $\{w^{-1}(q) : |w| \le \operatorname{rt} - 1\}$ (or if the missing facets leave a cone vertex $v$ or a collapsible shellable subcomplex of $\partial\Delta^{n-1}$), then $\mathcal B_{\operatorname{rt}-1}$ can be **contractible** ($\tilde\beta_k = 0$ for all $k$), even while $\phi_{\le 3}(\mathbf 1)$ remains linearly independent of $K_{\operatorname{rt}-1}^{(3)}$!

## 4. Counterexamples / Computational Evidence / Invalidated Hypotheses
Verified in `experiments/results/extremal_cross_theory_atlas.json` and `src/verify_theorems.py` (Suite 10):
- `AGV_W4` ($n = 4, \operatorname{rt} = 7, \sigma_{\mathbb Q} = 3$): $\tilde\beta^{\mathbb Q}(\mathcal B_6(\text{AGV\_W4}, q_{\min})) = [0, 0, 0]$ (contractible!).
- `AGV_W5` ($n = 5, \operatorname{rt} = 13, \sigma_{\mathbb Q} = 3$): $\tilde\beta^{\mathbb Q}(\mathcal B_{12}(\text{AGV\_W5}, q_{\min})) = [0, 0, 0, 0]$ (contractible!).
- `AGV_W6` ($n = 6, \operatorname{rt} = 21, \sigma_{\mathbb Q} = 3$): $\tilde\beta^{\mathbb Q}(\mathcal B_{20}(\text{AGV\_W6}, q_{\min})) = [0, 0, 0, 0, 0]$ (contractible!).
- `RedE2_Binary6` ($n = 6, \operatorname{rt} = 11, \sigma_{\mathbb Q} = 3$): $\tilde\beta^{\mathbb Q}(\mathcal B_{10}) = [0, 0, 0, 0, 0]$.
- `Rystsov_h1_6` ($n = 6, \operatorname{rt} = 5, \sigma_{\mathbb Q} = 3$) and `ShortRet_Irred6` ($n = 6, \operatorname{rt} = 10, \sigma_{\mathbb Q} = 3$) are also contractible at $\operatorname{rt} - 1$.

## 5. Diagnosis of Failure & New Mathematical Insights Extracted
Homology of the downward-closed preimage complex $\mathcal B_L$ forgets **which** subsets are absent among smaller faces once a bigger face contains them, whereas $\mathcal I_{\le r}(Q)$ preserves the exact linear incidence of all reached subsets. That explains why `AGV_W4..W6` still achieve $\sigma_{\mathbb Q} = 3$ (a degree-3 linear separator exists in $\mathcal I_{\le 3}$) even though $\mathcal B_{\operatorname{rt}-1}$ is contractible! Conversely, $\partial\Delta^{n-1}$ homology at $\operatorname{rt} - 1$ appears to be a refined signature of **maximal-threshold** ($\operatorname{rt} = (n - 1)^2$) automata (`Cerny_n`, `CPR4`, `Kari6`).

## 6. Additional Conditions Under Which the Route May Revive
- Replace the downward-closed complex $\mathcal B_L$ by the **poset / order complex of reached preimages** (without downward closure) or by **relative homology** $H_*(\Delta^{n-1}, \mathcal B_L)$, or restrict the $\tilde\beta_{n-2} = 1$ conjecture specifically to extremal automata attaining $\operatorname{rt}(\mathcal A) = (n - 1)^2$ (where every $(n - 1)$-subset must appear prior to $\operatorname{rt}$ if $\operatorname{rt}_q$ is tight).
