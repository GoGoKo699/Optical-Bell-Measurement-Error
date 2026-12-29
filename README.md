# Optical Bell measurement with a guess on every trial

**How often must a passive optical Bell analyzer be wrong if it always gives an answer?** With $`N`$ auxiliary photons, the smallest average error is of order $`N^{-2}`$. The preparation of those photons matters. Sending in independent single photons forces error at least of order $`N^{-1}`$, even if all photons interfere in one device.

The input is one uniformly chosen dual-rail Bell state. The analyzer uses a fixed passive interferometer, any number of vacuum ports and ideal photon-number-resolving detectors. Each count record must receive one of the four labels. A device allowed to say “inconclusive” and required never to give a wrong label has a different cost.

## What six auxiliary photons buy

The optics can stay fixed. Changing the amplitudes in a superposition of four auxiliary patterns changes the probability of an incorrect label.

| Auxiliary photons | Flat amplitudes with ties guessed | Sine amplitudes |
| ---: | ---: | ---: |
| 0 | 25% | 25% |
| 2 | 12.5% | 12.5% |
| 6 | 6.25% | 4.775% |
| 14 | 3.125% | 1.508% |

The last column is optimal among analyzers preserving the two rail types at these budgets. The order is optimal even when the analyzer can mix the rail types freely.

## How the analyzer works

Supply two photons per auxiliary pair, both in the same rail type within each term of a coherent superposition. Place the pairs so that neighboring terms, after adding the signal, are translations of each other. A real Walsh interferometer turns each translation into a parity of the measured counts. That parity reveals which Bell sign had constructive interference. Tapering the amplitudes toward both ends reduces mistakes on the boundary records while keeping neighboring amplitudes close.

For $`M`$ a power of two, the [construction](science/analyzer.md) uses $`N=2(M-1)`$ supplied auxiliary photons, $`4M`$ modes and $`2M\log_2(2M)`$ balanced two-mode transforms. Its average error is

```math
\frac{1-\cos(\pi/(M+1))}{4}.
```

The photon budget counts the supplied state. The probability and cost of synthesizing it depend on the source.

## What limits other designs

| Question | Result and proof |
| --- | --- |
| Can polarization mixing beat the exponent? | [A signed sum of counts](science/witness.md) forces error at least $`1/[72(N+2)^2]`$. |
| Can many small independent sources attain it? | [The variance bound](science/blocks.md) gives error $`\Omega(1/(Nk))`$ for independent fixed-number blocks of at most $`k`$ photons each. |
| What if only the auxiliaries suffer loss? | [The loss bound](science/blocks.md#loss-before-the-analyzer) rules out inverse-square error at any fixed nonzero loss fraction. |
| Where is the finite-budget optimum known here? | [The rail-preserving bound](science/sectors.md) matches the sine construction at the tabulated budgets. |

The best constant for unrestricted passive optics and the attainable error for small independent blocks remain open in this account.

## Read and reproduce

- Follow the [scientific argument](science/README.md) or start with the [six-photon example](science/analyzer.md#six-auxiliary-photons).
- Use the [review bridge](learning/ANCHOR.md) and [30 milestones](learning/MILESTONES.md) for a guided reading.
- Compare the result with [unambiguous Bell measurements and high-fidelity teleportation](references/RELATED_WORK.md). The [file guide](llms.txt) points to each proof.

From the repository root, run the standard-library [verification](verification/README.md) with Python 3.10 or later.

```bash
python3 verification/check.py
```

This enumerates the small optical experiments independently of the parity formula and checks the count and variance arguments on finite examples.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
