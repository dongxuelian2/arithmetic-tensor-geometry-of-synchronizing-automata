# Round 4 Experimental Summary

Generated reproducibly by `experiments/run_round4_experiments.py`.

## 1. Exact Cerny & AGV Reset Moments + Schoenberg -Delta_*|_V > 0

| n | E[T_reset(C_n)] | Var(T_reset(C_n)) | E[T_reset(AGV_W_n)] | 1^T N_2(C_n) 1 |
|---:|---:|---:|---:|---:|
| 2 | 2 | 2.00 | — | 2 |
| 3 | 16 | 144.00 | 9 | 34 |
| 4 | 50 | 1202.00 | 26 | 192 |
| 5 | 112 | 5616.00 | 57 | 680 |
| 6 | 210 | 19026.00 | 106 | 1850 |

## 2. Arithmetic Torsion 2.0 Highlights
- Global F_7 vs Q at n=7 (< 9 = |G_7|): `A_7` rt=2, tau_Q=1, tau_F7=2.
- Minimal n=5, r=2 Global Pure 2-Power: `deg2_pure_pp_n5` SNF=[4], D_min=2, tau_Q=1 < tau_Z=2.
- First Binary (k=2) SC Pure 2-Power (`n=8`, q=2): tau_Q=tau_F2=tau_F3=3 < 4=tau_Z.

## 3. Multi-Site ATG 2.0 & Problem 4 Degree-2 Decomposition
- Binary SC 3-way mod-2 rank drop (`n=6`): SNF(F_1)=[1, 1, 4], pairwise=[1, 1].
- 4-word Ingleton violation (`n=4` SC): Ing = -0.122556 < 0.
- Weighted n=9 Renyi-2 Shearer slack = -0.342630 < 0.
- TwoBlock(4,2,1) size_rank=9, resid=[0, 0, 0, 0, 1, 4, 7, 9].
- Round 4 Extended Atlas size: 45 DFAs.
