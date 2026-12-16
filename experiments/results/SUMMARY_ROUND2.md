# Round 2 Experimental Results Summary

Reproduced via `py experiments/run_round2_experiments.py`.

## 1. Cross-Theory Extremal Atlas (`extremal_cross_theory_atlas.json`)

| Automaton | Family | $n$ | $k$ | $\operatorname{rt}$ | $\sigma_{\mathbb Q}$ | $\rho_2$ | $\rho_{\text{mix}}$ | $h_{\text{rad}}$ | $\operatorname{diam}_{\text{pair}}$ | $\tilde\beta(\mathcal B_{\operatorname{rt}-1})$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Cerny_3` | Cerny | 3 | 2 | 4 | 3 | 0.91964 | 0.50000 | 0 | 3 | `[0, 1]` |
| `CernyPartner_3` | Slow-Binary | 3 | 2 | 4 | 3 | 0.91964 | 0.50000 | 0 | 3 | `[0, 1]` |
| `Cerny_4` | Cerny | 4 | 2 | 9 | 3 | 0.97086 | 0.67810 | 0 | 6 | `[0, 0, 1]` |
| `CPR4` | Slow-Binary | 4 | 2 | 9 | 4 | 0.97877 | 0.00000 | 0 | 6 | `[0, 0, 1]` |
| `AGV_W4` | AGV-Wielandt | 4 | 2 | 7 | 3 | 0.94249 | 0.87855 | 0 | 5 | `[0, 0, 0]` |
| `RedE2_Ternary4` | Reducible-E2 | 4 | 3 | 3 | 2 | 0.91068 | 0.33333 | 1 | 3 | `[0, 1]` |
| `ShortRet_Irred4` | Irred-E2-ShortReturn | 4 | 2 | 3 | 2 | 0.91964 | 0.50000 | 0 | 3 | `[0, 0, 0]` |
| `Doubleton_4` | Doubleton-Stable | 4 | 2 | 5 | 3 | 0.96064 | 0.60530 | 0 | 4 | `[0, 1, 0]` |
| `TorsionDeg1_p2` | Arithmetic-Torsion | 4 | 3 | 2 | 2 | 0.85385 | 0.33333 | 0 | 2 | `[2, 0]` |
| `Cerny_5` | Cerny | 5 | 2 | 16 | 3 | 0.98633 | 0.79117 | 0 | 10 | `[0, 0, 0, 1]` |
| `AGV_W5` | AGV-Wielandt | 5 | 2 | 13 | 3 | 0.97279 | 0.94312 | 0 | 9 | `[0, 0, 0, 0]` |
| `RedE2_Ternary5` | Reducible-E2 | 5 | 3 | 7 | 3 | 0.97633 | 0.56521 | 1 | 5 | `[0, 0, 1, 0]` |
| `TorsionDeg2_F2_5` | Arithmetic-Torsion | 5 | 2 | 9 | 3 | 0.97704 | 0.57548 | 0 | 6 | `[0, 0, 0, 0]` |
| `TorsionDeg2_F3_5` | Arithmetic-Torsion | 5 | 2 | 6 | 3 | 0.93717 | 0.50000 | 0 | 5 | `[0, 0, 2, 0]` |
| `TorsionDeg1_p3` | Arithmetic-Torsion | 5 | 4 | 2 | 2 | 0.91144 | 0.50000 | 0 | 2 | `[3, 0]` |
| `Cerny_6` | Cerny | 6 | 2 | 25 | 3 | 0.99253 | 0.85517 | 0 | 15 | `[0, 0, 0, 0, 1]` |
| `Kari6` | Kari | 6 | 2 | 25 | 6 | 0.99507 | 0.69014 | 0 | 11 | `[0, 0, 0, 0, 1]` |
| `AGV_W6` | AGV-Wielandt | 6 | 2 | 21 | 3 | 0.98509 | 0.96919 | 0 | 13 | `[0, 0, 0, 0, 0]` |
| `RedE2_Ternary6` | Reducible-E2 | 6 | 3 | 13 | 3 | 0.99047 | 0.74229 | 1 | 9 | `[0, 0, 0, 1, 0]` |
| `RedE2_Binary6` | Reducible-E2 | 6 | 2 | 11 | 3 | 0.97691 | 0.62996 | 1 | 8 | `[0, 0, 0, 0, 0]` |
| `Rystsov_h1_6` | Reducible-E2 | 6 | 4 | 5 | 3 | 0.96176 | 0.85355 | 1 | 4 | `[0, 0, 0, 0, 0]` |
| `ShortRet_Irred6` | Irred-E2-ShortReturn | 6 | 2 | 10 | 3 | 0.98913 | 0.61313 | 0 | 6 | `[0, 0, 0, 0, 0]` |
| `Doubleton_6` | Doubleton-Stable | 6 | 2 | 13 | 3 | 0.99201 | 0.66769 | 0 | 9 | `[0, 0, 0, 1, 0]` |
| `LogCounter_7` | Optimal-History | 7 | 4 | 6 | — | 0.96200 | 0.90451 | 3 | 5 | `—` |
| `TwoBlock_9` | Two-Block | 9 | 2 | 40 | — | 0.99732 | 0.74713 | 0 | 12 | `—` |
| `Figure3_9` | Dzyga-Figure3 | 9 | 2 | 38 | — | 0.99901 | 0.84514 | 0 | 21 | `—` |

## 2. Černý Secular Equation & Asymptotics (`cerny_topology_and_secular.json`)

| $n$ | $1 - \rho_2(\mathcal C_n)$ | $(n - 1/2)^3 (1 - \rho_2)$ | $(n - 1/2)^5 \bigl((1-\rho_2) - \frac{\pi^2}{8(n-1/2)^3}\bigr)$ |
| --- | --- | --- | --- |
| 10 | 0.0014436376 | 1.23773877 | 0.364449 |
| 20 | 0.0001665356 | 1.23484064 | 0.433518 |
| 30 | 0.0000480761 | 1.23422639 | 0.457614 |
| 50 | 0.0000101733 | 1.23389533 | 0.477261 |
| 75 | 0.0000029838 | 1.23378833 | 0.487206 |
| 100 | 0.0000012524 | 1.23375027 | 0.492209 |
| 150 | 0.0000003692 | 1.23372280 | 0.497231 |
| 200 | 0.0000001554 | 1.23371311 | 0.499730 |

Exact theoretical limits: $\pi^2/8 = 1.23370055$, $\pi^4/192 = 0.50733902$.

## 3. Arithmetic Torsion & Prime-Power Atlas (`torsion_and_padic_atlas.json`)

### Degree-1 Prime Torsion Family (`torsion_deg1_prime(p)`)

| $p$ | $n=p+2$ | $\operatorname{rt}$ | $\tau_1^{\mathbb Q}(0)$ | $\tau_1^{\mathbb F_p}(0)$ | $\tau_1^{\mathbb Z}(0)$ |
| --- | --- | --- | --- | --- | --- |
| 2 | 4 | 2 | 2 | 3 | 3 |
| 3 | 5 | 2 | 2 | 3 | 3 |
| 5 | 7 | 2 | 2 | 3 | 3 |
| 7 | 9 | 2 | 2 | 3 | — |

- Pure prime-power ($\mathbb Z_p$ vs $\mathbb F_p$) search (120 synchronizing samples at $n=4,5$): witnesses found = `0`, max minimal denominator = `2`, denominator histogram = `{1: 937, 2: 7}`.

## 4. Conic $\ell_2$ Margin & Rényi-2 Fiber Entropy (`conic_margin_and_entropy.json`)

- `Cerny_4` $\ell_2$-margin $\operatorname{dist}_2(\mathbf 1, \Pi_L)$ by $L$: `[(0, 1.7321), (1, 1.4142), (2, 1.2247), (3, 1.0), (4, 1.0), (5, 0.7746), (6, 0.6325), (7, 0.5774), (8, 0.5), (9, 0.0)]`
- `CPR4` $\ell_2$-margin $\operatorname{dist}_2(\mathbf 1, \Pi_L)$ by $L$: `[(0, 1.7321), (1, 1.5811), (2, 1.5), (3, 1.2649), (4, 1.1832), (5, 1.1339), (6, 1.0), (7, 0.7746), (8, 0.6325), (9, 0.5774), (10, 0.5), (11, 0.0)]`
