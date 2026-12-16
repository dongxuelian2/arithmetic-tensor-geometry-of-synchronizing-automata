# Experimental Results Summary

Reproduced via `python experiments/run_all_experiments.py`.

## 1. Černý Family Spectrum (`cerny_spectrum.json`)

| $n$ | $\operatorname{rt}(\mathcal C_n)$ | $L_{\mathbb Q}$ | $L_{\mathbb Z}$ | $\tau_1^{\mathbb Q}$ | $\tau_2^{\mathbb Q}$ | $\tau_3^{\mathbb Q}$ | $\sigma_{\mathbb Q}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 4 | 3 | 3 | 2 | 3 | 4 | 3 |
| 4 | 9 | 5 | 5 | 3 | 6 | 9 | 3 |
| 5 | 16 | 7 | 7 | 4 | 10 | 16 | 3 |
| 6 | 25 | 9 | — | 5 | 15 | 25 | 3 |

### Pair-Contraction Spectral Gap $1 - \rho_2(\mathcal C_n)$

| $n$ | $\rho_2(\mathcal C_n)$ | $1 - \rho_2(\mathcal C_n)$ | $n^3(1 - \rho_2(\mathcal C_n))$ |
| --- | --- | --- | --- |
| 3 | 0.919643 | 0.080357 | 2.1696 |
| 4 | 0.970857 | 0.029143 | 1.8652 |
| 5 | 0.986330 | 0.013670 | 1.7088 |
| 6 | 0.992529 | 0.007471 | 1.6137 |
| 8 | 0.997062 | 0.002938 | 1.5044 |
| 10 | 0.998556 | 0.001444 | 1.4436 |
| 12 | 0.999187 | 0.000813 | 1.4050 |
| 16 | 0.999668 | 0.000332 | 1.3589 |
| 20 | 0.999833 | 0.000167 | 1.3323 |
| 24 | 0.999905 | 0.000095 | 1.3150 |

## 2. Extremal Benchmarks & Surveys (`extremal_automata.json`)

| Automaton | $n$ | $\operatorname{rt}$ | $\sigma_{\mathbb Q}$ | $L_{\mathbb Q}$ | $\rho_2$ | $\tau_r^{\mathbb Q}$ |
| --- | --- | --- | --- | --- | --- | --- |
| `Cerny_3` | 3 | 4 | 3 | 3 | 0.919643 | `{1: 2, 2: 3, 3: 4}` |
| `Cerny_4` | 4 | 9 | 3 | 5 | 0.970857 | `{1: 3, 2: 6, 3: 9, 4: 9}` |
| `CPR4` | 4 | 9 | 4 | 3 | 0.978767 | `{1: 2, 2: 6, 3: 8, 4: 9}` |
| `Cerny_5` | 5 | 16 | 3 | 7 | 0.986330 | `{1: 4, 2: 10, 3: 16, 4: 16, 5: 16}` |
| `Cerny_6` | 6 | 25 | 3 | 9 | 0.992529 | `{1: 5, 2: 15, 3: 25, 4: 25, 5: 25, 6: 25}` |
| `Kari6` | 6 | 25 | 6 | 7 | 0.995067 | `{1: 3, 2: 11, 3: 17, 4: 22, 5: 24, 6: 25}` |

- Exhaustive binary synchronizing DFAs on $n=3$: **51** isomorphism classes; $\sigma_{\mathbb Q}$ distribution: `{'1': 25, '2': 24, '3': 2}`.
- Random binary synchronizing DFAs (n=4, 300 samples, max $\operatorname{rt}=8$): $\sigma_{\mathbb Q}$ distribution `{'1': 127, '2': 137, '3': 36}`.
- Random binary synchronizing DFAs (n=5, 300 samples, max $\operatorname{rt}=10$): $\sigma_{\mathbb Q}$ distribution `{'1': 81, '2': 157, '3': 55, '4': 7}`.

## 3. Arithmetic Torsion Gaps (`arithmetic_torsion_gaps.json`)

- n=4 (234 synchronizing samples with $\operatorname{rt} \ge n$): $\mathbb F_p > \mathbb Q$ gaps by degree `{1: 0, 2: 0, 3: 0}`.
- n=5 (232 synchronizing samples with $\operatorname{rt} \ge n$): $\mathbb F_p > \mathbb Q$ gaps by degree `{1: 0, 2: 1, 3: 0}`.

Sample verified gaps ($\tau_r^{\mathbb F_p} > \tau_r^{\mathbb Q}$):

- $n=5$, `trans=[[0, 3, 1, 4, 2], [4, 3, 0, 0, 0]]`, $q=0$, $\operatorname{rt}=6$, $r=2$: $\tau^{\mathbb Q}=5$, $\tau^{\mathbb Z}=6$, $\tau^{\mathbb F_p}={2: 6, 3: 5, 5: 5, 7: 5}$
