# From optical Bell measurements to mandatory decisions

[Overview](../README.md) · [Milestones](MILESTONES.md) · [Science](../science/README.md)

Read Luca Bianchi, Carlo Marconi and Davide Bacco, [*Bell state measurements in quantum optics: a review of recent progress and open challenges*](https://arxiv.org/abs/2509.18756v2), arXiv:2509.18756v2, April 2026. Section labels below refer to the [second preprint version](https://arxiv.org/pdf/2509.18756v2).

## From modes to hypotheses

Start with §I, Eq. (1), and §II, Eqs. (2)–(3). Two orthogonal optical modes carry one qubit. A creation operator fills one rail, and a product of two creation operators supplies the signal. The review and this project reverse two names, so translate the occupations before tracking the sign.

| Occupied rails | Review Eqs. (1)–(3) | [Our labels](../science/model.md) |
| --- | --- | --- |
| Equal | Ψ± | Φ± |
| Different | Φ± | Ψ± |

A photon in a new input slot increases the photon count. An unoccupied port increases only the dimension of the optical unitary. The distinction underlies the budget in [the experiment](../science/model.md).

## From distinguishability to a cost

Section III describes the balanced splitter and the standard 50% success ceiling for unambiguous discrimination without extra photons. In the usual analyzer two inputs are resolved and the two equal-rail signs are tied. With a uniform prior, guessing the tied sign adds an error on half of those trials. The mandatory-label error of that device is consequently 25%.

Section III.A.1 introduces auxiliary states. In this project $`N`$ always counts **photons in the supply**. If $`M=4`$, there are three extra pairs and six auxiliary photons. Look at [the table of four patterns](../science/analyzer.md#six-auxiliary-photons). One term supplies two more H photons than its neighbor. Only the signal can compensate that difference. The review's number resolution matters because the parity rule counts every photon, including multiple photons in one mode.

## What the new calculation needs

The [translation rule](../science/analyzer.md#read-a-translation) applies the creation-operator representation to an entire translated pattern. It connects an amplitude sign to a parity of observed counts. The [path calculation](../science/analyzer.md#allocate-the-amplitudes) then turns error into the sum of squared changes of amplitudes. Tapering is worthwhile because the ends of the path count as well.

The [witness](../science/witness.md) starts instead from the conditional-state viewpoint of §III. Removing one photon at detector $`i`$ from two possible output states leaves vectors with inner product $`\langle s|n_i|t\rangle`$. We combine these overlaps across detectors with signs. The [source bound](../science/blocks.md) uses the commutator from §II to account for transfers between occupied modes. These last two arguments establish how the preparation constrains the decision error.
