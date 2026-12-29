# Thirty milestones for optical Bell identification

[Review bridge](ANCHOR.md) · [Proof map](../science/README.md) · [Reproduction](../verification/README.md)

The first ten milestones connect the optical degrees of freedom to two different decision costs. The next twenty build the analyzer and the independent obstruction, then combine them into a statement about the source. Section numbers in the first table refer to the [selected review](ANCHOR.md).

## Background and preliminaries

| ID | Question | Understanding target and connection | Depends on | Reading |
| --- | --- | --- | --- | --- |
| M01 | What carries a bit of quantum information? | Identify two orthogonal rails of one photon and distinguish the empty state from the logical zero. | — | [§II](ANCHOR.md#from-modes-to-hypotheses) |
| M02 | Which two-photon terms interfere? | Translate equal and different rails into the four Bell kets and keep the relative sign. | M01 | [§I–II and labels](../science/model.md#one-signal) |
| M03 | Why does one photon hide the label? | Trace either slot out of every Bell ket to obtain the same single-slot state. This will fix the common mean. | M02 | [Means](../science/witness.md#choose-detector-signs) |
| M04 | How does light propagate? | Expand an input creation operator in output modes and identify the conserved total number. | M01 | [§II and optics](../science/model.md) |
| M05 | Why count multiplicities? | Explain how two indistinguishable photons can leave together and how an extra occupation affects the amplitude. | M04 | [§III and bunching](../science/blocks.md) |
| M06 | When is a record conclusive? | Compare the supports of four conditional count laws. A common record precludes a guaranteed label. | M02, M05 | [§III](ANCHOR.md#from-distinguishability-to-a-cost) |
| M07 | How much does a forced guess cost? | Weight the three smaller likelihoods by their priors and recover the 25% baseline. | M06 | [Bayes score](../science/model.md#which-error-counts) |
| M08 | What can an auxiliary photon supply? | Recognize a possible compensation for a difference in signal polarization and identify the need for coherent branches. | M04, M06 | [§III.A.1](ANCHOR.md#from-distinguishability-to-a-cost) |
| M09 | What preparation is charged? | Separate vacuum modes, independently prepared photons and a correlated optical supply before global mixing. | M05, M08 | [Blocks](../science/model.md#what-counts-as-a-small-source) |
| M10 | Which comparisons are fair? | State the full apparatus, score, input distribution and resource budget needed to compare two claimed error rates. | M03, M07, M09 | [Model](../science/model.md) |

## Narrative and innovation

| ID | Question | Understanding target and connection | Depends on | Reading |
| --- | --- | --- | --- | --- |
| M11 | What must neighboring patterns share? | Match total H counts of the two equal-rail signal branches by exchanging one auxiliary pair. | M08, M10 | [Pair layout](../science/analyzer.md#arrange-the-pairs) |
| M12 | How can both rail patterns move together? | Use the vacant binary label to translate an entire set and its complement while keeping the signal slot free. | M11 | [Recursion](../science/analyzer.md#arrange-the-pairs) |
| M13 | Why a real transform? | Derive a row sign from binary translation and distinguish it from an arbitrary complex phase. | M04, M12 | [Walsh matrix](../science/analyzer.md#read-a-translation) |
| M14 | How does one row sign become a measured parity? | Multiply signs with each occupation as multiplicity, including collisions. | M05, M13 | [Translation](../science/analyzer.md#read-a-translation) |
| M15 | What does odd H count reveal? | Use the global slot swap to recover the sign for the different-rail family. | M02, M14 | [Decoder](../science/analyzer.md#assign-the-four-labels) |
| M16 | Where can the decoder be wrong? | Identify the smaller even-sector amplitude and account for both single-branch ties. | M07, M12, M14 | [Decoder](../science/analyzer.md#assign-the-four-labels) |
| M17 | Why taper the amplitudes? | Add the tie and interior losses into one path with zero endpoints and compare against a flat profile. | M16 | [Error functional](../science/analyzer.md#allocate-the-amplitudes) |
| M18 | Which profile minimizes the error? | Find the largest eigenvalue on the path and explain why its eigenvector has one sign. | M17 | [Path spectrum](../science/analyzer.md#allocate-the-amplitudes) |
| M19 | What happens with six extra photons? | Relate the two four-H arrangements by a bit flip and check the error by full Fock counting. | M15, M18 | [Example](../science/analyzer.md#six-auxiliary-photons) and [checks](../verification/README.md) |
| M20 | What does preserving the rails forbid? | Reveal the family and resolve H count to bound discrimination by an optimal binary test. | M10, M16 | [Sector test](../science/sectors.md) |
| M21 | Why do two paths appear? | Split the resource count by parity, recover the optimal finite-budget value at powers of two and locate the remaining gap. | M18, M20 | [Optimum](../science/sectors.md) |
| M22 | What survives arbitrary rail mixing? | Compress each pulled-back detector observable to two local rank-one terms and a scalar. | M03, M04, M21 | [Compression](../science/witness.md#choose-detector-signs) |
| M23 | Which signs reveal an obstruction? | Use Pauli transitions to choose a Bell pair of hypotheses and align its off-diagonal elements across detectors. | M22 | [Pauli table](../science/witness.md#choose-detector-signs) |
| M24 | How does error constrain an overlap? | Split a centered count by one decision projector, move that projector and apply Cauchy–Schwarz. | M07, M23 | [Variance cost](../science/witness.md#a-variance-cost-for-accurate-decisions) |
| M25 | Why does abstention change the exponent? | Restrict a common matrix element to rejected records, then compare with the flat construction. | M17, M24 | [Rejection](../science/witness.md#if-errors-are-forbidden) |
| M26 | How does the source enter the variance? | Resolve diagonal fluctuations and photon transfers into orthogonal occupation sectors. | M09, M24 | [Transfers](../science/blocks.md#independent-fixed-number-blocks) |
| M27 | Can interference evade a block budget? | Retain the occupation enhancement and sum squared transfers by matrix column. | M05, M26 | [Block bound](../science/blocks.md) |
| M28 | Why introduce a lost field? | Distinguish a commuting observable in the proof from information available to the decoder. | M24, M27 | [Loss](../science/blocks.md#loss-before-the-analyzer) |
| M29 | Which fluctuations survive loss? | Cancel the large diagonal block in the dilation and bound the remaining transfers. | M26, M28 | [Loss proof](../science/blocks.md#loss-before-the-analyzer) |
| M30 | What makes the quadratic improvement possible? | Combine the supplied-state design, unrestricted witness, block obstruction and necessary loss tolerance. Separate proven orders from unknown optimal constants and preparation costs. | M19, M21, M25, M27, M29 | [Results](../README.md) and [context](../references/RELATED_WORK.md) |
