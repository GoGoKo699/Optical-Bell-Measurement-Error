# From an optical record to a Bell label

[Overview](../README.md) · [Reading guide](../learning/ANCHOR.md) · [Numerical checks](../verification/README.md)

Two photons carry two bits in their joint Bell label. A balanced beam splitter already resolves the sign for one family. For the other family, the two contributions to the signal can have different total polarizations and hence never interfere. Auxiliary photons can erase this distinction. The price of a wrong answer determines how to allocate their amplitudes.

1. [Experiment and score](model.md) specifies the decision problem and the resources.
2. [Walsh analyzer](analyzer.md) constructs an optical record whose parity compares neighboring amplitudes. The same family exhibits the difference between wrong guesses and inconclusive results.
3. [Rail-preserving optimum](sectors.md) shows why a sine profile is optimal in a restricted optical class at a sequence of budgets.
4. [A witness from the counts](witness.md) removes the rail restriction. A small probability of mistakes requires a large variance in a signed sum of detector counts.
5. [Sources and loss](blocks.md) bounds that variance by the size of an independently prepared block and tests the effect of losing auxiliary photons.

The [literature comparison](../references/RELATED_WORK.md) traces the unambiguous analyzer, the first-moment obstruction and the smooth-amplitude idea. The combination here yields a mandatory-label error law and a test of which preparations can reach it.
