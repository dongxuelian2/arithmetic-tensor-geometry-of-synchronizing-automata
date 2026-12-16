# Failure Logs & Dead-End Index

This directory systematically preserves failed mathematical routes, invalidated hypotheses, and structural obstructions encountered during Round 1, so future research can inherit every negative lesson without repeating identical dead ends.

| ID | Route | Status | Core Obstruction | Revival Condition | Record |
| --- | --- | --- | --- | --- | --- |
| `F01` | Direct ATG/ETG bounds on $\mathcal T_{\mathcal A}^{(L)}$ | Invalidated | Monotonicity polarity: $H, P_\lambda$ detect max-rank ($n$ via $b^L$), not min-rank ($1$) | Quotient/filter away bijective slices or invert optimization polarity | [F01](F01_naive_word_tensor_polarity.md) |
| `F02` | Linear transition lattice $\mathcal L_{\le L}(\mathcal A)$ & $p$-adic torsion | Invalidated for $\operatorname{rt}$ | Saturates at $2n - 3 \ll (n-1)^2$ with zero torsion on $\mathcal C_n$ | Pass to nonlinear/degree-$r$ Tensor-Krylov modules $\mathcal I_{\le r}(Q)$ | [F02](F02_linear_lattice_saturation.md) |
| `F03` | Exact vs border price of $R_{r, L}$ / $C_{2, L}$ | Invalidated for $H$; partially revived | Exact $H(R_{r, L}) \ge \max\|x_i-x_j\|\log n$ while border $k^{-L}R_{r,L} \to$ rank $1$ | Track local $p$-adic Smith loss & adelic slope gap $\gamma_2(\mathcal A)$ | [F03](F03_border_vs_exact_rank_R_L.md) |
| `F04` | Triangle / sunflower-style word filtering on $\Sigma^L$ | Blocked | Word-count entropy $L\log|\Sigma|$ overwhelms geometric margin $O(\log n)$ | Compress word labels to bounded-state / finite-memory summaries | [F04](F04_triangle_sunflower_filtering.md) |
