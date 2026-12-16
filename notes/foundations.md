# Algebraic foundations

## Conventions

Let \(\mathcal A=(Q,\Sigma,\delta)\) be a complete deterministic finite automaton, with \(Q=\{1,\ldots,n\}\), \(n\ge 1\), and a nonempty finite alphabet. Work over a field \(K\) unless a counting identity requires integers. On \(V=K^n\), set \(M_a e_i=e_{\delta(i,a)}\). For \(w=a_1\cdots a_L\), define \(M_w=M_{a_L}\cdots M_{a_1}\).

## 1. Rank and synchronization

**Proposition.** \(\operatorname{rank}_K M_w=|Qw|\) over every field.

**Proof.** Each column is a standard basis vector, and the distinct columns form a linearly independent set indexed by \(Qw\). In particular, all ranks are independent of the characteristic. Every square minor is \(0\), \(1\), or \(-1\), by the same column structure.

A word resets the automaton exactly when \(\operatorname{rank} M_w=1\). Since \(Q\) is nonempty, this is equivalent to \(\bigwedge^2 M_w=0\).

## 2. Exterior powers and avoid-or-compress

For an \(r\)-element subset \(S=\{s_1<\cdots<s_r\}\), let \(e_S=e_{s_1}\wedge\cdots\wedge e_{s_r}\). Then

$$
(\bigwedge^r M_w)e_S=
\begin{cases}
0 & |Sw|<r,\\
\pm e_{Sw} & |Sw|=r.
\end{cases}
$$

This follows immediately from multilinearity and alternation. In characteristic two the sign disappears without affecting the zero criterion.

For a fixed \(q\in Q\), define \(P_q e_T=e_T\) if \(q\in T\), and \(P_q e_T=0\) otherwise. Hence

$$
P_q(\bigwedge^r M_w)e_S=0
\quad\Longleftrightarrow\quad
|Sw|<r\ \text{or}\ q\notin Sw.
$$

This identity provides an exact algebraic representation of an avoid-or-compress objective.

## 3. Shared-word tensor transfer

Work over \(\mathbb Z\). Put

$$
A_r=\sum_{a\in\Sigma} M_a^{\otimes r}.
$$

By multiplication of tensor products and expansion of the power,

$$
A_r^L=\sum_{w\in\Sigma^L} M_w^{\otimes r}.
$$

For an ordered tuple of \(r\) distinct states \(S=(s_1,\ldots,s_r)\), define \(v_S=e_{s_1}\otimes\cdots\otimes e_{s_r}\) and \(d_r=\sum_{j\in Q}e_j^{\otimes r}\). Then

$$
N_L(S)=d_r^\mathsf{T}A_r^L v_S
$$

counts length-\(L\) words mapping all states of \(S\) to a single state, including the empty word at \(L=0\). Each summand contributes exactly zero or one.

With \(S=Q\), the Černý bound is equivalent to \(N_{(n-1)^2}(Q)>0\) for every synchronizing automaton: a shorter reset word can be extended to the prescribed length because the alphabet is nonempty and transitions preserve singleton images.

The permutation group on tensor positions commutes with \(A_r\). For reset counting the ordered tuple representation can also be replaced by an image-subset Markov counting system: a letter maps \(S\) to \(Sa\), regardless of multiplicities. This reduces the relevant state space to at most \(2^n-1\) nonempty subsets; it does not make the general problem polynomial.

## 4. Limits of these reductions

The exterior-power identities concern individual words; sums of signed exterior-power matrices may cancel, so vanishing of an aggregate is not a certificate of a reset word.

The counting formulation is positive over the integers, but modular vanishing does not imply integer vanishing. Nonzero reduction modulo an integer does certify nonzero integer count. Conversely, if an integer count is divisible by an integer modulus greater than the known bound \(|\Sigma|^L\), it must be zero.

The identities above are elementary consequences of standard linear algebra. They establish the common notation for the project; any stronger result requires additional estimates rather than a change of representation.
