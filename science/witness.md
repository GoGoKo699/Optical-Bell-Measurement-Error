# A count that cannot be diagonal in the Bell basis

[Experiment](model.md) · [Next — independent sources](blocks.md)

A perfect analyzer would put the four inputs on disjoint sets of records. Then every function of the detector counts would have zero matrix elements between distinct Bell inputs. We quantify this [first-moment test](../references/RELATED_WORK.md) in two steps. First choose a count function with a fixed off-diagonal element, irrespective of the number of modes. Then bound that element in terms of the error and the variance of the function.

## Choose detector signs

Take a pure auxiliary state. We use Bell kets below to include that same state and all vacuum ports. Pull back the number operator $`n_i`$ of output mode $`i`$ to the input. Between these kets it acts as

```math
A_i\otimes I+I\otimes B_i+\alpha_i I .
```

Indeed the operator is a sum of single-photon transfers with coefficients $`\overline{U_{ij}}U_{ik}`$. A transfer between the two signal slots or between signal and auxiliary changes a fixed signal occupation, so its compression vanishes. Terms acting on the supply alone give a scalar. The two signal matrices are the outer products of the respective two-entry subrows of $`U`$ with conjugation on the first entry.

Each matrix is positive of rank at most one, and $`\sum_i A_i=\sum_i B_i=I`$. Write

```math
A_i=(a_i I+r_i\cdot\sigma)/2,\qquad
B_i=(b_i I+s_i\cdot\sigma)/2
```

using the three Pauli matrices. Rank implies $`|r_i|=a_i`$ and $`\sum_i a_i=2`$. Some component $`u`$ therefore satisfies $`\sum_i|r_{iu}|\ge2/3`$.

Acting with that Pauli on either slot couples two disjoint pairs of Bell labels. The following table gives the unordered pairs. The sign in the column heading is the relative sign of acting on the second slot instead of the first.

| Component | Same sign | Opposite signs |
| --- | --- | --- |
| X | Φ+, Ψ+ | Φ−, Ψ− |
| Y | Φ−, Ψ+ | Φ+, Ψ− |
| Z | Φ+, Φ− | Ψ+, Ψ− |

For example, $`Y\otimes Y`$ has eigenvalue $`-1`$ on $`\Phi_+`$ and $`\Psi_-`$, so the two local Y operations differ by a minus sign there. Each pair in the table occurs just once. Within a fixed pair and orientation, the off-diagonal element of $`n_i`$ is a fixed unit phase times $`(r_{iu}\pm s_{iu})/2`$. The phase is independent of $`i`$ even for Y.

The sum of these two magnitudes for each $`i`$ is at least $`|r_{iu}|`$. Thus some pair $`s,t`$ has total magnitude at least $`1/3`$ over detectors. Choose $`w_i=\pm1`$ to align the real coefficients for this pair. Define

```math
X=\sum_i w_i n_i,\qquad
|\langle s|X|t\rangle|\ge1/3 .
```

Here $`X`$ denotes the signed count, distinct from the Pauli label in the table. It can depend on the apparatus. The proof only needs its existence. The expectation $`\mu`$ is common to the four inputs since both reduced signal states are maximally mixed on a single slot.

## A variance cost for accurate decisions

Let $`P_s`$ project onto records assigned label $`s`$. Let $`\epsilon_s`$ be the probability of a wrong answer on $`s`$, and $`V_s`$ the variance of $`X`$ there. Both $`P_s`$ and $`X`$ are diagonal in the detected basis. Split the matrix element of $`X-\mu I`$ according to $`P_s`$ and $`I-P_s`$. Commute the first projection onto $`t`$ and the second onto $`s`$. Cauchy–Schwarz gives

```math
\begin{aligned}
1/3 &\le \sqrt{V_s}\,\|P_s|t\rangle\|
         +\sqrt{V_t}\,\|(I-P_s)|s\rangle\|\\
&\le\sqrt{V_s\epsilon_t}+\sqrt{V_t\epsilon_s}.
\end{aligned}
```

Since $`\epsilon_s+\epsilon_t\le4e`$, squaring implies

```math
e\ge\frac{1}{72\max_j V_j}.
```

Every count has absolute value at most $`N+2`$, so $`e\ge1/[72(N+2)^2]`$. This covers arbitrary rail mixing. For a mixed supply apply the pure-state bound to each term of a decomposition while keeping the analyzer and decoder fixed. No uniform choice of signs across terms is needed.

## If errors are forbidden

If the analyzer may reject but must never give a wrong label, only rejected records can contribute to this off-diagonal element. With rejection probabilities $`f_s,f_t`$,

```math
1/3\le (N+2)\sqrt{f_sf_t}.
```

The mean rejection across the four inputs is at least $`1/[6(N+2)]`$. For mixed sources, zero error on acceptance forces zero error in every component of positive weight. The [flat profile](analyzer.md#allocate-the-amplitudes) matches the order. Thus rejection with guaranteed correctness and error under mandatory labeling have different resource exponents. This coarse comparison makes no claim to the best rejection constant.
