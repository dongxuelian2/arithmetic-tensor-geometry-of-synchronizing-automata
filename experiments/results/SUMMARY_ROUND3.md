# Round 3 Experimental Results Summary

Reproduced via `py experiments/run_round3_experiments.py`.

## 1. Unified Spectral Tower & Expected Reset Sandwich (`unified_spectral_and_resolvent.json`)

| Automaton | $n$ | $k$ | $\operatorname{rt}$ | $\mathbb E[T_{\text{reset}}]$ | $\mathbf 1^T N_2 \mathbf 1$ | $\rho_{\text{mix}}$ | $\rho_2$ | $\rho_3$ | $\rho_4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Cerny_3` | 3 | 2 | 4 | 16.00 | 34.00 | 0.50000 | 0.91964 | 0.50000 | — |
| `CernyPartner_3` | 3 | 2 | 4 | 16.00 | 34.00 | 0.50000 | 0.91964 | 0.50000 | — |
| `Cerny_4` | 4 | 2 | 9 | 50.00 | 192.00 | 0.67810 | 0.97086 | 0.87744 | 0.50000 |
| `CPR4` | 4 | 2 | 9 | 67.00 | 256.00 | 0.00000 | 0.97877 | 0.91964 | 0.50000 |
| `AGV_W4` | 4 | 2 | 7 | 26.00 | 102.00 | 0.87855 | 0.94249 | 0.77184 | 0.50000 |
| `Cerny_5` | 5 | 2 | 16 | 112.00 | 680.00 | 0.79117 | 0.98633 | 0.94348 | 0.85245 |
| `AGV_W5` | 5 | 2 | 13 | 57.00 | 350.00 | 0.94312 | 0.97279 | 0.88948 | 0.72554 |
| `Cerny_6` | 6 | 2 | 25 | 210.00 | 1850.00 | 0.85517 | 0.99253 | 0.96938 | 0.92111 |
| `Kari6` | 6 | 2 | 25 | 328.63 | 2858.00 | 0.69014 | 0.99507 | 0.98382 | 0.96247 |
| `PurePP_n6` | 6 | 5 | 4 | 10.85 | 98.14 | 0.51841 | 0.84907 | 0.48211 | 0.20000 |
| `CoupledRankDrop_n6` | 6 | 3 | 7 | 62.17 | 541.83 | 0.47887 | 0.97781 | 0.91068 | 0.33333 |
| `BinaryTorsion_n7` | 7 | 2 | 7 | 30.23 | 374.06 | 0.67660 | 0.94669 | 0.85816 | 0.50000 |

## 2. $p$-Adic Depth Hierarchy & Unbounded Torsion Gaps (`padic_depth_and_torsion_gaps.json`)

| Family | $n$ | $\tau_1^{\mathbb Q}$ | $\tau_1^{\mathbb F_p}$ | $\tau_1^{\mathbb Z}$ | $D_{\min}$ ($L=1$) | Smith Factors |
| --- | --- | --- | --- | --- | --- | --- |
| `PurePP_n6` | 6 | 1 | 1 (all $p$) | 2 | 2 | `[1, 1, 1, 1, 4]` |
| `PadicDepth(p=2, k=1)` | 7 | 1 | 1 | 2 | 2 | `[4]` |
| `PadicDepth(p=2, k=2)` | 11 | 1 | 1 | 2 | 4 | `[16]` |
| `PadicDepth(p=3, k=1)` | 9 | 1 | 1 | 2 | 3 | `[9]` |

### Phase-Subdivision Unbounded Gap Family $\mathcal T_p^{[d]}$ ($q_0 = (0, 0)$)

| $(p, d)$ | $N = (p+2)d$ | $\tau_1^{\mathbb Q}$ | $\tau_1^{\mathbb F_p}$ | Gap |
| --- | --- | --- | --- | --- |
| $(2, 1)$ | 4 | 2 | 3 | 1 |
| $(2, 2)$ | 8 | 4 | 6 | 2 |
| $(2, 3)$ | 12 | 6 | 9 | 3 |
| $(2, 4)$ | 16 | 8 | 12 | 4 |
| $(3, 1)$ | 5 | 2 | 3 | 1 |
| $(3, 2)$ | 10 | 4 | 6 | 2 |
| $(3, 3)$ | 15 | 6 | 9 | 3 |
| $(3, 4)$ | 20 | 8 | 12 | 4 |

## 3. Černý $\rho_{\text{mix}}(\mathcal C_n)$ Two-Term Asymptotics (`cerny_homotopy_and_mixing.json`)

| $n$ | $1 - \rho_{\text{mix}}(\mathcal C_n)$ | $(n - 1/2)^2(1 - \rho_{\text{mix}})$ | $(n - 1/2)^3\bigl((1-\rho_{\text{mix}}) - \frac{\pi^2}{2(n-1/2)^2}\bigr)$ |
| --- | --- | --- | --- |
| 6 | 0.1448326089 | 4.38118642 | -3.04488680 |
| 10 | 0.0513850101 | 4.63749716 | -2.82439789 |
| 20 | 0.0126195241 | 4.79857403 | -2.65644929 |
| 50 | 0.0019930062 | 4.88336339 | -2.54622101 |
| 100 | 0.0004959069 | 4.90960231 | -2.50738938 |
| 200 | 0.0001236759 | 4.92233331 | -2.48754370 |
| 500 | 0.0000197589 | 4.92984626 | -2.47549426 |
| 1000 | 0.0000049373 | 4.93232951 | -2.47145380 |

Theoretical limits: $\pi^2/2 = 4.93480220$, $-\pi^2/4 = -2.46740110$.

## 4. Degree-1 vs. Degree-2 Safe-Set Forward Krylov Ranks (`extremal_round3_atlas.json`)

| Benchmark | $t$ | $|R_t|$ | $\operatorname{rank}_{\deg 1}$ | $\operatorname{rank}_{\deg 2}$ | $\dim \mathcal L_{h-t}$ |
| --- | --- | --- | --- | --- | --- |
| `TwoBlock(4,2,1)` ($h=7$) | 0 | 1 | 1 | 1 | 32 |
| `TwoBlock(4,2,1)` ($h=7$) | 1 | 2 | 2 | 2 | 36 |
| `TwoBlock(4,2,1)` ($h=7$) | 2 | 3 | 3 | 3 | 38 |
| `TwoBlock(4,2,1)` ($h=7$) | 3 | 4 | 4 | 4 | 40 |
| `TwoBlock(4,2,1)` ($h=7$) | 4 | 6 | 5 | 6 | 42 |
| `TwoBlock(4,2,1)` ($h=7$) | 5 | 9 | 6 | 9 | 43 |
| `TwoBlock(4,2,1)` ($h=7$) | 6 | 13 | 7 | 13 | 44 |
| `TwoBlock(4,2,1)` ($h=7$) | 7 | 20 | 8 | 19 | 45 |
