# Arithmetic Tensor Geometry of Synchronizing Automata

A mathematical research project on the geometry of shared information, tensor representations of finite automata, and the length of synchronizing words.

Our initial target is the **Černý conjecture**:

> Every synchronizing complete deterministic automaton on \(n\) states admits a reset word of length at most \((n-1)^2\).

## Mathematical framework

Let \(M_a\) be the transition matrix of a letter \(a\), acting by \(M_a e_i=e_{\delta(i,a)}\). For a word \(w\), write \(M_w\) for the composed transition matrix. Synchronization is exactly the condition

$$
\operatorname{rank}(M_w)=1
\quad\Longleftrightarrow\quad
\bigwedge^2 M_w=0.
$$

The joint evolution of \(r\) states under a common word is encoded by the tensor transfer operator

$$
A_r=\sum_{a\in\Sigma}M_a^{\otimes r},
\qquad
A_r^L=\sum_{w\in\Sigma^L}M_w^{\otimes r}.
$$

This connects reset-word enumeration to nonnegative integer tensors and rank compression to exterior powers. The central question is whether geometric or arithmetic tensor invariants yield effective bounds on the time required for synchronization.

## Research directions

| Direction | Objective |
| --- | --- |
| Joint-state tensors | Extract common-word constraints while reducing the size of the tensor representation. |
| Exterior powers | Study rank loss, subset compression, and avoid-or-compress bounds. |
| Placed tensors and spectral geometry | Identify a meaningful geometry of transition-dependent information flow and derive quantitative inequalities. |
| Arithmetic comparison | Investigate real and non-Archimedean information in aggregated transition tensors. |
| Extremal automata | Test candidate invariants on the Černý family and other slow synchronizing automata. |

## Research notes

- [Algebraic foundations](notes/foundations.md) — exact tensor and exterior-power formulations.
- [Research programme](RESEARCH.md) — mathematical objectives, obstructions, and experimental criteria.

Current stage: foundational formulations and research design. An improved synchronization bound or an application of an arithmetic tensor geometry theorem remains to be established.

## References

- OpenAI, [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), December 2026 preprint.
- OpenAI, [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026), December 2026 preprint.
- OpenAI, [Research release history](https://github.com/openai/math/blob/main/history.md), including the December 14 follow-up on simultaneous adelic comparison.
- M. V. Volkov, [Synchronization of finite automata](https://www.mathnet.ru/php/archive.phtml?jrnid=rm&option_lang=eng&paperid=10005&wshow=paper), Russian Mathematical Surveys **77** (2022), 819–891.

## License

See [LICENSE](LICENSE).
