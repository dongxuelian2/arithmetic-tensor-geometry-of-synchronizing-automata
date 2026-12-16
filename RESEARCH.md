# Research Programme

## Target

Determine whether placed-tensor geometry, arithmetic comparison, and algebraic/spectral tensor invariants can produce new quantitative bounds or structural theorems for synchronizing finite automata, with the **Černý conjecture** as the long-term target.

---

## Round 1 Status & Milestones

### 1. Mathematical Bridge & Literature Audit — **Completed**
- Audited the four core OpenAI 2026 ETG/ATG preprints (Nov 24, Dec 11, Dec 14) and documented their independent verification status (`notes/01_atg_literature_audit.md`).
- Proved an unconditional sharpening of the integer-matrix adelic comparison inequality by $-\frac{\lambda}{2}\log q$ (Proposition 1.1).
- Constructed the automaton-to-placed-tensor dictionary and verified all integrality and restriction hypotheses.

### 2. Obstruction Analysis & Failure Preservation — **Completed**
- Diagnosed and proved why naive word-indexed tensors $\mathcal T_{\mathcal A}^{(L)}$ fail due to monotonicity polarity (`F01`, Theorem 2.1), why linear transition lattices $\mathcal L_{\le L}(\mathcal C_n)$ saturate at $2n - 3$ (`F02`, Theorem 2.2), why $H(R_{r,L})$ exhibits a border-vs-exact rank dichotomy (`F03`, Theorem 2.5), and why uniform sunflower-style word filtering hits the $\Sigma^L$ entropy barrier (`F04`).

### 3. New Algebraic & Spectral Frameworks — **Completed**
- **Tensor-Krylov Hierarchy (`notes/03_tensor_krylov_hierarchy.md`)**: Defined $\tau_r^R(\mathcal A, q)$ and $\sigma_R(\mathcal A)$; proved truncated subset-incidence descent $\mathcal I_{\le r}(Q)$, the Graph/Simplicial-Euler obstruction theorem $\Omega_{G, v}$ / $\Omega_{K, v}$, the exact spectrum of $\mathcal C_n$ ($\sigma = 3$), separation of `CPR4` ($\sigma = 4$) and `Kari6` ($\sigma = 6$), prime-specific torsion gaps, and $\mathbb Z/p^e\mathbb Z$ modular extension bounds $e(n-2)+1$.
- **Exterior-Square Positivity & Adelic Slope (`notes/04_exterior_square_and_spectral_geometry.md`)**: Eliminated exterior-power sign cancellation via $(\bigwedge^r M_a)^{\otimes 2}|_{\mathcal D_r} = B_r$, proved the Elementary Symmetric Fiber Norm Identity, and established the Adelic Slope Gap $\gamma_2(\mathcal A) \ge \frac{n-1}{n}\log(1/\rho_2(\mathcal A)) > 0$.

### 4. Computational Baselines & Exact Verification — **Completed**
- Implemented exact Rational, $\mathbb F_p$, and Smith Normal Form $\mathbb Z$ solvers in `src/` with automated 8-suite verification (`src/verify_theorems.py`).
- Generated reproducible benchmark datasets across $\mathcal C_3$–$\mathcal C_{24}$, `CPR4`, `Kari6`, exhaustive $n=3$ binary synchronizing DFAs, and seeded random $n=4,5$ surveys (`experiments/results/`).

---

## Round 2 Priorities

See [`notes/05_conjectures_and_open_problems.md`](notes/05_conjectures_and_open_problems.md) for detailed problem statements:
1. **Conic / Completely-Positive Tensor-Krylov Relaxations**: Investigate whether SDP or completely-positive bounds on $K_L^{(2), +}$ yield subcubic or quadratic subset-extension bounds.
2. **Extremal Classification via $\sigma_{\mathbb Q}(\mathcal A)$**: Test whether $\sigma_{\mathbb Q}(\mathcal A) = 3$ with $\operatorname{rt}(\mathcal A) = (n-1)^2$ characterizes Černý-type cyclic-interval automata, and check Trahtman/Ananichev–Gusev–Volkov slow families.
3. **Prime-Power Torsion Gaps**: Determine whether $\tau_r^{\mathbb Z} > \max(\tau_r^{\mathbb Q}, \sup_p \tau_r^{\mathbb F_p})$ occurs for some synchronizing DFA.
4. **Genuinely 3-Site ATG Constructions**: Construct non-uniform or state-compressed 3-site placed tensor networks bypassing `F04`'s word-entropy barrier.
5. **Analytic Asymptotics of $\rho_2(\mathcal C_n)$**: Determine $\lim_{n\to\infty} n^3(1 - \rho_2(\mathcal C_n))$ rigorously.
