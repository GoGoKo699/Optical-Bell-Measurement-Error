# Finite checks

[Results](../README.md) · [Optical construction](../science/analyzer.md) · [Script](check.py)

Run from the repository root with Python 3.10 or later. The standard library suffices.

```bash
python3 verification/check.py
```

Expected output, allowing rounding in the final decimal places:

```text
N=0 flat=0.250000000000 sine=0.250000000000
N=2 flat=0.125000000000 sine=0.125000000000
N=6 flat=0.062500000000 sine=0.047745751406
largest signed element=1.283988344981  imbalance variance=4
loss block identities passed
```

For each source the script expands creation operators in normalized Fock states, retaining the square-root factors for multiple occupancy. It constructs all four output distributions, checks normalization and computes the best label for each pattern directly. This tests the parity decoder independently of the formula for its error. The table entry at 14 photons in the [overview](../README.md) uses the analytical formula only.

The second check exhausts all sign patterns on a seven-mode complex Fourier array and computes the largest off-diagonal matrix element on the Bell inputs. The two-photon splitter check detects missing bosonic enhancement. The final check pulls the lost-field correction through a splitter at four transmissivities. These examples test the algebra of the [witness](../science/witness.md) and [variance calculation](../science/blocks.md). The analytical arguments cover arbitrary mode counts and supplies.

The absolute comparison tolerance is $`10^{-10}`$. The small examples discard intermediate amplitudes below $`10^{-14}`$ and final amplitudes below $`10^{-12}`$ to suppress numerical cancellation. The code is intended for these instances only.
