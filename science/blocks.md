# Which sources can support the needed variance?

[Signed count](witness.md) · [Science](README.md) · [Verification](../verification/README.md)

The signed count pulled back through the interferometer has the form

```math
X=\mathrm d\Gamma(H)=\sum_{i,j}H_{ij}a_i^\dagger a_j,\qquad
H=U^\dagger\mathrm{diag}(w_i)U,\quad H^2=I .
```

It acts on all photons. Its fluctuations include bosonic enhancement when a photon moves into an occupied mode. Ignoring that term would predict the wrong variance even at a two-photon beam splitter.

## Independent fixed-number blocks

Take a product over the [source blocks](model.md#what-counts-as-a-small-source), treating the Bell pair as a single block of size two. Include vacuum ports as zero-size blocks. Let block $`b`$ contain $`n_b`$ photons, and let $`\gamma_b`$ be its one-particle density matrix in the convention $`(\gamma_b)_{ij}=\langle a_j^\dagger a_i\rangle`$. Its trace is $`n_b`$. Write $`H_{ab}`$ for the map from block $`b`$ to block $`a`$.

For a pure product input, apply the centered $`X`$ to the state and take the squared norm. The diagonal part preserves the vector of block photon numbers. Each transfer $`b\to a`$, $`a\ne b`$, changes that vector in a different way. These contributions are mutually orthogonal, including orthogonality to the number-preserving part.

Within a block the operator is the sum of $`n_b`$ copies of $`H_{bb}`$ acting on the individual particles in symmetric first quantization. Cauchy–Schwarz bounds its variance by its second moment and then by

```math
n_b\,\mathrm{Tr}(\gamma_b H_{bb}^2).
```

The diagonal variances add by the input product condition. For a transfer, writing $`T_{ab}=a_a^\dagger H_{ab}a_b`$ in vector notation and commuting the annihilation and creation operators of block $`a`$ gives

```math
\begin{aligned}
\langle T_{ab}^\dagger T_{ab}\rangle
 &=\mathrm{Tr}\big[\gamma_b H_{ba}(I+\gamma_a)H_{ab}\big]\\
 &\le (1+n_a)\,\mathrm{Tr}(\gamma_b H_{ba}H_{ab}).
\end{aligned}
```

The product assumption separates the expectation in the two blocks. The identity term permits transfer into vacuum, and $`\gamma_a`$ accounts for occupations already present. Two independent single photons entering a balanced splitter give output imbalance $`\pm2`$ with equal probability. The resulting variance four includes two units of enhancement.

Put $`K=\max(2,k)`$. For each column block $`b`$, the positive matrices $`H_{ba}H_{ab}`$ sum over $`a`$ to $`I_b`$. Consequently

```math
\begin{aligned}
\mathrm{Var}(X)&\le(K+1)\sum_b \mathrm{Tr}(\gamma_b)
=(K+1)(N+2),\\
e&\ge\frac{1}{72(K+1)(N+2)}.
\end{aligned}
```

The last line uses the [decision inequality](witness.md#a-variance-cost-for-accurate-decisions). For mixed products or classical mixtures one averages the error bound over pure products. The variance of the mixture itself may be larger.

A family with error $`O(N^{-2})`$ cannot be built from independent blocks each of size $`o(N)`$ followed by arbitrary passive mixing. Large block size is only a necessary condition. For example, placing all photons into one number state that entirely bypasses the detector network used for the signal adds no information.

## Loss before the analyzer

Suppose the $`N`$ auxiliary photons now undergo independent, mode-uniform pure loss with transmissivity $`0\le\eta\lt1`$ before the ideal analyzer. Keep both signal photons perfect. Every trial counts, with no access to the lost field. Arbitrary entangled supplies are allowed. Then

```math
e\ge\frac{1}{72\,[6+5\eta N+\eta N/(1-\eta)]}.
```

This additional converse gives a necessary loss tolerance. It supplies no matching protocol with loss.

To prove it, dilate the loss with a vacuum environment $`E`$. On the analyzer inputs let $`S`$ include the signal and any added vacuum ports, and $`A`$ denote the transmitted auxiliary modes. Use the signed count from the [witness proof](witness.md). Write its one-body matrix as

```math
H=\begin{pmatrix}C&B\\B^\dagger&D\end{pmatrix}
```

in the order $`S,A`$. All three blocks have operator norm at most one. The witness proof chooses its signs from the signal subrows alone. On the enlarged system subtract $`\eta\,\mathrm d\Gamma(D)/(1-\eta)`$ acting on the lost ports from the signed count. This is a mathematical observable for the proof. The actual decoder sees only the detected ports. The subtracted term commutes with every decision projector and has zero off-diagonal matrix element between distinct Bell inputs. The variance inequality still applies with the modified observable.

Let $`q=1-\eta`$. Choose the transmitted and lost rows of the loss splitter to be $`(\sqrt\eta,\sqrt q)`$ and $`(\sqrt q,-\sqrt\eta)`$. Pull the modified observable back to the input before loss. Its matrix on $`S,A,E`$ is

```math
\begin{pmatrix}
C&\sqrt\eta B&\sqrt q B\\
\sqrt\eta B^\dagger&0&\sqrt{\eta/q}D\\
\sqrt q B^\dagger&\sqrt{\eta/q}D&(q-\eta^2/q)D
\end{pmatrix}.
```

The only possible source of quadratic fluctuations within the large auxiliary block has canceled. Apply the preceding transfer calculation directly to this matrix, which need not be a contraction. The signal diagonal costs at most four. Transfers from $`S`$ to $`A,E`$ cost at most $`2\eta(1+N)+2q`$. Transfers from $`A`$ to $`S,E`$ cost at most $`3\eta N+\eta N/q`$. Nothing leaves vacuum. Their sum yields the displayed bound.

Any fixed positive fractional loss therefore excludes inverse-square error. Retaining that order requires $`1-\eta=O(1/N)`$. This model concerns the supply before mixing, so it does not describe loss of either signal photon.
