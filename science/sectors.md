# Optimality when the rails stay separate

[Analyzer](analyzer.md) · [Next — arbitrary mixing](witness.md)

Suppose the optical unitary never mixes $`H`$ and $`V`$. Give the decoder the additional information of whether the signal is in the $`\Psi`$ or $`\Phi`$ family. Allow perfect identification on $`\Psi`$ and even an arbitrary quantum measurement within each fixed total $`H`$ sector on $`\Phi`$. This relaxation can only help. The sector decomposition follows [Olivo and Grosshans](../references/RELATED_WORK.md), with the decision criterion changed to minimum error.

For a pure input supply, let $`p_j`$ be its probability of $`j`$ photons of type $`H`$, extended by zero outside $`0,\ldots,N`$. In sector $`h`$ the two subnormalized states have the form

```math
|v_\pm\rangle=
\big(\sqrt{p_{h-2}}\,|u\rangle\pm\sqrt{p_h}\,|w\rangle\big)/\sqrt2 ,
```

where $`u,w`$ are orthonormal because of the two distinct signal terms. Zero-weight terms can be dropped. Even coherent superpositions across sectors cannot help these optics, because each count record resolves $`h`$.

The difference of the two rank-one operators has eigenvalues $`\pm\sqrt{p_{h-2}p_h}`$ on their span. For a binary test, assigning the positive eigenspace to the first state maximizes the trace of its effect against this difference. With original priors $`1/4`$, the contribution to error is therefore at least

```math
\frac{p_{h-2}+p_h-2\sqrt{p_{h-2}p_h}}8 .
```

Summing gives $`e\ge (1-\sum_h\sqrt{p_{h-2}p_h})/4`$. The neighboring sum separates into even and odd paths on the entries of $`\sqrt p`$. The longest has $`\lfloor N/2\rfloor+1`$ vertices. Applying the [path spectrum](analyzer.md#allocate-the-amplitudes) to each path and summing their squared norms yields

```math
e\ge\frac14\left(1-\cos\frac{\pi}{\lfloor N/2\rfloor+2}\right).
```

A convex mixture of sources obeys the same bound by linearity for each fixed receiver. At $`N=2(M-1)`$ with $`M`$ a power of two, the Walsh analyzer attains the bound. One additional bypass photon also preserves equality. The lower bound is valid for all budgets in this class. The construction does not assert equality at every intermediate budget.

If the interferometer mixes rails, there is no reason that the output should resolve the original $`H`$ count. The [next argument](witness.md) builds a witness adapted to the detector basis instead.
