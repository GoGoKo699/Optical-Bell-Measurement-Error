# A sign from a translation

[Experiment](model.md) · [Next — the rail-preserving bound](sectors.md) · [Verification](../verification/README.md)

The crucial operation compares a signal containing two $`H`$ photons with one containing two $`V`$ photons. For them to interfere, the auxiliary light has to supply two fewer $`H`$ photons in the first case. Matching total polarization is only the first step. The spatial arrangements must also produce amplitudes whose relative sign can be read.

## Arrange the pairs

Take $`M=2^m`$ and label pairs by $`x\in G=\mathbb F_2^m`$. Addition in $`G`$ is bitwise XOR. Pair $`x`$ contains two slots $`(x,0),(x,1)`$, each with rails $`H,V`$. The signal fills pair zero. There is one photon per slot.

Construct sets $`S_j`$ of nonzero pair labels, starting at $`S_0=\varnothing`$. For $`1\le j\le M-1`$ choose a label $`g_j`$ outside $`S_{j-1}\cup\{0\}`$ and set

```math
S_j=\{x+g_j : x\in S_{j-1}\cup\{0\}\}.
```

There is always a vacant label since the set being moved has $`j`$ elements. Translation is bijective and the choice of $`g_j`$ excludes zero from its image. Thus $`S_j`$ has size $`j`$.

In auxiliary pattern $`|A_j\rangle`$, each pair in $`S_j`$ is $`HH`$ and every other nonzero pair is $`VV`$. Supply the pure state

```math
|A\rangle=\sum_{j=0}^{M-1}a_j|A_j\rangle,
\qquad a_j\ge0,\quad \sum_j a_j^2=1.
```

Its patterns are orthogonal by total $`H`$ count. Dephasing the superposition into a lottery over patterns would remove the interference between neighbors.

## Read a translation

On each rail separately use the real Walsh matrix on the spatial labels,

```math
U_{(y,c),(x,b)}=\frac{(-1)^{y\cdot x+cb}}{\sqrt{2M}},
\qquad y,x\in G,\quad c,b\in\mathbb F_2 .
```

The dot product is binary. Translating every input slot by $`(g,d)`$ multiplies each entry of output row $`(y,c)`$ by $`(-1)^{y\cdot g+cd}`$. In a term of the creation-operator expansion with record $`r`$, that factor occurs once per photon in the row. Hence translation multiplies the **entire** amplitude by

```math
\chi_r(g,d)=(-1)^{\sum_{y,c}(y\cdot g+cd)(r_{ycH}+r_{ycV})}.
```

The identity holds with collisions because the multiplicities are in the exponent. For orthogonal input patterns related by this translation, write one output amplitude as $`u_r`$ and the other as $`\chi_r u_r`$. Orthogonality and normalization give $`\sum_r\chi_r |u_r|^2=0`$ and $`\sum_r|u_r|^2=1`$. Thus each sign carries half of the one-pattern probability.

## Assign the four labels

Let $`h`$ count all $`H`$ detections.

- **Odd** $`h=2j+1`$. Only $`\Psi_\pm`$ is possible. Exchanging the two slots of every pair translates by $`(0,1)`$, fixes the auxiliary pattern and exchanges the two signal terms. The detected parity $`\chi_r(0,1)`$ gives the sign exactly.
- **Even** $`h=2j`$, with $`1\le j\le M-1`$. Only $`\Phi_\pm`$ is possible. The $`HH`$ signal uses pattern $`A_{j-1}`$ and the $`VV`$ signal uses $`A_j`$. The full sets of $`HH`$ pairs are $`S_{j-1}\cup\{0\}`$ and $`S_j`$. Translation by $`(g_j,0)`$ maps one configuration onto the other, including the complementary $`VV`$ pairs. The amplitudes are
  $`u_r(a_{j-1}\pm\chi_r(g_j,0)a_j)/\sqrt2`$.
  Choose the sign $`\chi_r(g_j,0)`$ to maximize likelihood.
- **Endpoints** $`h=0,2M`$. Only one of the two terms survives. Both signs are equally likely, so report $`\Phi_+`$.

A decoder can accumulate $`h`$ and the bitwise sum of all occupied output labels with multiplicity and then take one binary dot product. It needs no table of all count patterns.

## Allocate the amplitudes

Set $`a_{-1}=a_M=0`$. In even sector $`j`$, summing the smaller likelihood with prior $`1/4`$ gives $`(a_j-a_{j-1})^2/8`$, including the endpoint ties. The total is

```math
e=\frac18\sum_{j=0}^{M}(a_j-a_{j-1})^2
=\frac14\left(1-\sum_{j=1}^{M-1}a_{j-1}a_j\right).
```

The matrix with entries $`1/2`$ just above and below the diagonal and zero elsewhere has this neighboring product sum as its quadratic form. Substituting the sine vectors with angles $`\ell\pi/(M+1)`$ for $`1\le\ell\le M`$ gives the distinct eigenvalues $`\cos(\ell\pi/(M+1))`$. The largest is achieved by

```math
a_j=\sqrt{\frac{2}{M+1}}\sin\frac{(j+1)\pi}{M+1},
\qquad
e=\frac{1-\cos(\pi/(M+1))}{4}.
```

Flat amplitudes remove every interior error but leave $`e=1/(4M)`$ at the two ends. Rejecting those ends instead recovers the unambiguous failure $`1/(2M)`$ of the [Grice benchmark](../references/RELATED_WORK.md). The tapered state permits occasional wrong labels inside the chain and improves the total order to $`1/M^2`$.

## Six auxiliary photons

For $`M=4`$ write two-bit labels as integers. Choose the least available translation each time.

| Pattern | Pairs containing HH | Translation from the previous pattern with zero added | Squared amplitude |
| --- | --- | --- | ---: |
| 0 | none | — | 0.138197 |
| 1 | 1 | 1 | 0.361803 |
| 2 | 2, 3 | 2 | 0.361803 |
| 3 | 1, 2, 3 | 1 | 0.138197 |

For four detected $`H`$ photons, the pair sets are $`\{0,1\}`$ and $`\{2,3\}`$. Flipping the high bit exchanges them. The parity of photons in output pairs 2 and 3 gives the sign perfectly here because $`a_1=a_2`$. The other even sectors still contribute error. The total is $`(3-\sqrt5)/16`$.

## Cost

Each of two rail networks uses $`m+1`$ layers of $`M`$ balanced two-mode transformations, one layer per spatial bit. The full analyzer has $`4M`$ modes, $`2M(m+1)`$ such transformations and ideal number resolution up to the full photon count. Its coherent supply cost is $`2(M-1)`$ auxiliary photons. For other budgets choose the largest fitting power of two and route any spare photons directly to separate counters. The active budget remains proportional to $`N`$ for large $`N`$.
