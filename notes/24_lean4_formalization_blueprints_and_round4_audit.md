# 24. Lean 4 Formalization Blueprints & Complete Round 4 Audit Registry

This note records (i) machine-ready **Lean 4 / Mathlib formalization blueprints** (`V71`, `V72`, `V73`, `W27`) for four core unconditional theorems of Rounds 3–4, and (ii) the **Master Round 4 Audit, Catch-and-Refute, and Errata Registry** documenting every proof repair applied to Rounds 1–3 and every erroneous worker claim caught and excluded during Round 4.

---

## 1. Lean 4 / Mathlib Formalization Blueprints (`V71`, `V72`, `V73`, `W27`)

Each blueprint isolates the exact finite data types, target theorem signature, and modular proof obligations needed to formalize the unconditional theorem in Lean 4 + Mathlib without `sorry`.

### Blueprint 1: Universal Cyclic-Gap Additivity on $\mathcal C_n$ (`Theorem 20.1` — `V71`)
- **Types & Definitions:** Represent $Q = \operatorname{Fin} n$ ($n \ge 2$) and subsets $S : \operatorname{Finset} (\operatorname{Fin} n)$ (with $|S| \ge 2$). Define `cernyA (n : Nat) : Fin n -> Fin n` (`i.val = n - 1 -> 0`) and `cernyB (n : Nat) : Fin n -> Fin n` (`+1`), the boundary/interior gap predicates on `Q \ S`, `D_int (L : Nat) : Nat := 4 * L * (L + 1) * (L + 2) / 3`, `D_bnd (L r : Nat) : Nat := E (L + 1) + 2 * r`, and `F_gap (n : Nat) (S : Finset (Fin n)) : Nat := E n - sum B in gaps S, D B`.
- **Target Theorem:**
  `theorem cerny_bellman (n : Nat) (hn : 3 <= n) (S : Finset (Fin n)) (hS : 2 <= S.card) : 2 * F_gap n S = F_gap n (S.image cernyA) + F_gap n (S.image cernyB) + 2` (with base $F(\{q\}) := 0$).
- **Modular Proof Structure:** Split by `(Fin.last n in S)` and `(0 in S)` into `Case A`, `Case B1`, `Case B2`, discharging each gap-deficit identity by `omega` / `ring` over exact integer divisibility `3 ∣ L*(L+1)*(L+2)`.

### Blueprint 2: Exponential Contraction-Gap Binary SC Family $\widehat{A}_m$ (`Theorem 20.4(2)` — `V72`)
- **Types & Definitions:** For $m \ge 2$ and $n = 2m + 1$ (or $2m + 2$), define `Ahat_a, Ahat_b : Fin n -> Fin n` (`W11`), strong connectivity predicate via explicit BFS reachability, reset witness `a b^m` collapsing $Q$ in $m + 1$ steps, and the length-$m$ pair-chain $\{P_0, \dots, P_{m-1}\}$ whose transition submatrix inside $B_2$ has row sums bounded below by $2(1 - 2^{-m})$.
- **Target Theorem:** `theorem w11_exp_gap (m : Nat) (hm : 2 <= m) : stronglyConnected (Ahat m) /\ rt (Ahat m) <= m + 1 /\ 2^m <= (1 - rho2 (Ahat m))⁻¹`.

### Blueprint 3: Ring-Lattice $\tau_r^R$, CRT & Artinian Non-Collapse (`Theorem 21.4` — `V73`)
- **Types & Definitions:** For any commutative ring $R$ with $1_R \ne 0$, define `KrylovSpan (A : DFA n k) (q : Fin n) (r L : Nat) (R : Type*) [CommRing R] [Nontrivial R] : Submodule R (Incidence r n R)`.
- **Target Theorems:**
  1. `tau_CRT`: for coprime $M_1, M_2$, $\tau_r^{\mathbb Z/(M_1 M_2)\mathbb Z}(\mathcal A, q) = \max(\tau_r^{\mathbb Z/M_1\mathbb Z}(\mathcal A, q), \tau_r^{\mathbb Z/M_2\mathbb Z}(\mathcal A, q))$ via Chinese Remainder ring isomorphism.
  2. `artinian_char0_counterexample`: `T2` over $R = \mathbb Q \times \mathbb F_2$ (`CharZero R`) obeys $\tau_1^{\mathbb Q \times \mathbb F_2}(\mathcal T_2, 0) = \max(2, 3) = 3 > 2 = \tau_1^{\mathbb Q}(\mathcal T_2, 0)$.

### Blueprint 4: Universal Prefix-Deletion Linear Bound $\tau_1^{\mathbb F}(\mathcal A, q) \le n - 1$ (`Theorem 21.3` — `W27`)
- **Types & Definitions:** Over `[Field F]`, define `Phi (f : Fin n -> F) (w : List (Fin k)) : F := (M w f) q` and hyperplane `H := {x : Fin n -> F // x q = 0}` with `Module.finrank F H = n - 1`.
- **Target Theorem:** `theorem tau1_le_n_sub_1 (F : Type*) [Field F] (A : DFA n k) (q : Fin n) (h : Finset.univ \in ... finite) : tau1 F A q <= n - 1` (by well-founded induction on `w.length`, replacing minimal linearly dependent prefix `u_j` in `H` by $\sum_{i<j} c_i u_i$!).

---

## 2. Master Rounds 1–3 Errata Ledger (Applied & Verified)

| Tracked File | Audited Issue & Fix Applied | Audit Source |
|---|---|---|
| `notes/02` | Weakened `Thm 2.2(2)` false `iff` + extended domain of $\psi_n(E_{n-3,0})$; fixed `Thm 2.5(3)` trivial-valuation & $P_\lambda$ gap | `W06` |
| `notes/03` | Required $1_R \ne 0$, explicit projection $\pi_{\le r}$ in `Thm 3.1`, cyclic-interval potential $h(I_{i,k})$ in `Thm 3.4`, and $\nu_p(0) = +\infty$ | `W06` |
| `notes/06` | Restored empty face $\varnothing$ in $\Delta_h/\mathcal B_h$ & $(-1)$-homology; repaired `Thm 6.2` cone-vertex condition; removed false `Cerny_5` $\Delta_4=\Delta_5$ claim | `W07` |
| `notes/07` | Clarified $\operatorname{rt}_q$ vs $\operatorname{rt}$ in `Thm 7.1(3)`, minimal-support wedge step in `Thm 7.2`, and synchronizing hypothesis in `Thm 7.3(3)` | `W07` |
| `notes/08` | Homogenized cone dual $\widehat{\mathcal C}_h$ in `Thm 8.1(2)`; fixed `Cor 8.3` ($r - 2$ intermediate sizes + Krylov no-stall lemma) | `W07` |
| `notes/09` | Specified standard symmetric bilinear form in `Thm 9.1`; weakened `Thm 9.2` to $\le$; added `RV26` hypotheses & removed false $(\mathbb Q^n)^{\otimes r}$ in `Thm 9.3`; generalized `Thm 9.4(3)` to $1_R \ne 0$ and fixed L78 remark | `W07` |
| `notes/14` | Completely repaired `Thm 14.1(3)` SNF criterion ($s_i=0, U\mathbf 1, \nu_p$, $D_{\min}=\infty$); tightened `Thm 14.2` ($\operatorname{char}(\mathbb K) > r$ & $0^{1/L}=0$), `Thm 14.3` ($\rho_2<1$), `Thm 14.4(2)` ($\ge$), and `Thm 14.5` ($\pi_*$ vs $\pi^*$ & $\rho_{\mathrm{mix}}$ subspace) | `W03` |
| `notes/15`, `F08` | Fixed `Thm 15.1(2)` generalized diagonal tensor of diagonal subrank $s$, added `ENT1–CP1` in `Thm 15.4(1)`, and integrated three `F08` bypasses | `W04`, `W34` |
| `notes/16` | Replaced false depth-2 "unit columns $I_{m+1}$" & unproved synchronizability in `Thm 16.2` with exact intersection derivation & length-4 reset word `a_{2m+1} a_m a_{2m+1} a_m`; guarded $d \ge 2$; tightened `Thm 16.4` via `Thm 21.3` | `W01`, `W27` |
| `notes/17` | Upgraded `Lem 17.1` / `Thm 17.1` with explicit circular-arc nerve proof & Kozlov/Adamaszek–Adams attribution; upgraded `Thm 17.3(2)` to unconditional via `Thm 20.3` | `Phase 2` |
| `notes/18` | Replaced erroneous $P = \frac{1}{2} B_2^T$ subset-reset explanation with `Thm 20.1` & `Thm 20.2`; repaired `Prop 18.1(2)–(3)` Hypothesis (H) & deleted garbled `?`; fixed inverted $\mathcal L_{h-t}$ direction and degree-1 saturation overclaim | `W04`, `V23` |

---

## 3. Round 4 Refutation & Hallucination Prevention Ledger (`W01–W48` & `V01–V80`)

Independent Python/SymPy scripts in `.round4_workspace/verify_wave1/` and `.round4_workspace/verify_wave2/` checked all 128 Step 5 research worker outputs (`48` Wave 1 + `80` Wave 2) prior to admitting any claim into formal theory:
- **Wave 1 Refuted / Repaired (`8` `[REFUTED-BY-CHECK]` + `2` partial caveats):** `W02` (`-\Delta_*|_V` indefinite claim false; strictly positive definite on $\mathcal C_3..\mathcal C_7$), `W05` (3 bogus `C(n,k)` topology CEs), `W08` (6 arithmetic/spectral errors), `W13` (`C_4 = 438/11` bug), `W19` (hallucinated `rt(Kari6)=10`, bogus $\sigma_{\mathbb Q}$ table), `W22` (non-congruences), `W23` ($\tau_2^{\mathbb Q} = \infty$ false), `W45` (nonlinear $(l-k)/\sqrt{n}$ algebraic bug), plus `W01` Sec 2 intersection typo (repaired with `(a_0 a_{m+3})^{-1}(0) = \{m+2\}`) and `W27` Lemma 1 literal equality (repaired with linear dependence in $\dim H = n - 1$).
- **Wave 2 Refuted / Partial Caveats (`22` `[REFUTED-BY-CHECK]`):** Caught false `AGV_W_n` / `Kari6` / `reducible_e2_binary` hallucinations (`V26`, `V28` witness failure on $n=5, 6$, `V29`, `V30`, `V33`), bogus `TRANS_5`/`TRANS_6` pure-torsion claim (`V42`), un-normalized Kraus/2-letter `1/3` factor bugs (`V75` Sec 7, `V77`), false $(r-1)$-marginal non-drop on `X_{r,p}` (`V51`), reversed Sinkhorn/Ingleton signs (`V57`), non-SC DFAs claimed SC (`V35`, `V40`), false Phase 2 `(-S)^{-1}` rejection (`V69` Sec 3), `V21` Lemma counterexamples, `V12` closed-form `TwoBlock` mismatch, `V14` 4-shadow mismatch, `V15` disjoint-$C_3$ failure, and unverified/buggy snippets (`V01`, `V34`, `V37`, `V45`, `V74`, `V79`). **Zero refuted claims were incorporated into any theorem.**
- **Round 4 Next Audit Milestone (Wave 3 Queued):** Wave 1 (`48` workers) & Wave 2 (`80` workers) = `128` parallel Step 5 research workers have been independently verified in Python/SymPy (`98/128` valid/audited/promising outcomes synthesized across `notes/19–24`; all `30` caught hallucinations excluded). A 24-worker Wave 3 adversarial audit directly checking every new theorem in `notes/19–24` and all patched Round 1–3 notes is queued as the immediate verification milestone upon resuming.
