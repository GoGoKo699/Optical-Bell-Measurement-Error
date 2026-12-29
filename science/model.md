# Experiment and score

[Science](README.md) · [Next — the analyzer](analyzer.md)

## One signal

Each of two spatial slots contains one photon, with logical rails $`H,V`$. They can represent two polarizations. The four equally likely inputs are

```math
\begin{aligned}
|\Phi_\pm\rangle &= (|HH\rangle\pm |VV\rangle)/\sqrt{2},\\
|\Psi_\pm\rangle &= (|HV\rangle\pm |VH\rangle)/\sqrt{2}.
\end{aligned}
```

All photons are indistinguishable except for the designated modes. The auxiliary state, independent of the label, occupies disjoint input modes and contains exactly $`N`$ photons. It can be mixed and can be entangled across its modes. Additional vacuum modes are free. All arrays are finite, with no common cap on the mode count.

A passive unitary $`U`$ maps each input creation operator at $`j`$ to $`\sum_i U_{ij}a_i^\dagger`$. The analyzer applies one such transformation and measures the occupation of every output mode with ideal counters. It has no squeezing, adaptive optical control or access to another copy. All loss is absent except in the [separate auxiliary-loss model](blocks.md#loss-before-the-analyzer).

## Which error counts?

For label $`s`$ let $`p_s(r)`$ be the probability of count pattern $`r`$. To minimize average error assign each pattern a maximizing label, breaking ties in any fixed way. Randomization cannot improve a linear score. The resulting error is

```math
e=1-\frac14\sum_r\max_s p_s(r).
```

Let $`e_N^\star`$ be the infimum over the source and analyzer. The [construction](analyzer.md) and [unrestricted bound](witness.md) imply

```math
\frac{1}{72(N+2)^2}\le e_N^\star
\le\frac{1-\cos(\pi/(M+1))}{4},
\qquad M=2^{\lfloor\log_2(1+N/2)\rfloor}.
```

Thus achieving error $`\epsilon`$ costs order $`1/\sqrt{\epsilon}`$ supplied auxiliary photons as $`\epsilon\to0`$. There is no bound here on the cost of preparing that supply from elementary sources.

In unambiguous discrimination a reported label must be correct. A record compatible with more than one input must be rejected. If two inputs give the record with probabilities 0.09 and 0.01 and the others never do, its contribution to rejection under equal priors is 0.025. A mandatory guess contributes only 0.0025 to error. Conventional success percentages need this distinction before comparison.

## What counts as a small source?

Partition the auxiliary one-particle space into mutually orthogonal subspaces. Independent blocks mean a product across the corresponding mode Fock spaces, each factor supported on a fixed photon number $`n_a\le k`$. Internal entanglement within a block is unrestricted. A global passive transformation before the analyzer can be folded into $`U`$. The bound also holds for classical mixtures of such preparations, including partitions varying by trial.

A block is defined by its preparation. Counting photons per **output** mode, or grouping detectors after interference, gives no such constraint. This distinction matters when bunching is possible.
