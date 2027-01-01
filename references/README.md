# Sources and comparison

[Overview](../README.md) · [Model and theorem](../science/README.md) · [BibTeX](references.bib)

## Field estimation

[Naoto Kura and Masahito Ueda (2020)](https://arxiv.org/pdf/1812.10081v2) give quantum bounds for estimating a spatial function under smoothness assumptions. Here the loss concerns a single extrapolated value. Exponential attenuation at the scan height and at the target height gives a ratio of two length scales in the risk exponent.

[Timothy Qian and coauthors (2020)](https://arxiv.org/abs/2011.01259) study properties of an analytically parameterized field with sensors at fixed locations. Our field is specified by an arbitrary bounded periodic boundary function. The number of retained modes and visit positions grows as the time budget increases. The spatial weights and alias bound are derived in [the scan construction](../science/scan.md).

## Phase measurement and noise

[B. L. Higgins and coauthors (2008)](https://arxiv.org/abs/0809.3308) develop an unambiguous phase estimation scheme using different interrogation scales without an adaptive choice of measurements. The [Ramsey argument](../science/ramsey.md) uses that multiscale idea on a signed spatial sum. Its repetition counts account for both a coherence limit and a hard budget of total exposure.

The [noise-rate sensing problem](https://github.com/GoGoKo699/Noise-Rate-Activated-Sensing/tree/26c31ecf37676db9ed45d03544b27adc597a72f3) studies a separate role for noise in sensing. Here γ is a known dephasing constant. The lower bound uses the fact that the dephasing axis is also the signal axis. The [Gaussian phase simulation](../science/converse.md) and the two-point argument are included explicitly.

## Educational source

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/`watrous/TQI/), Cambridge University Press, 2018. The [study guide](../learning/README.md) connects the author's treatment of qubit measurements and discrimination to the scalar phase experiment and the adaptive lower bound.

The comparison covers these specific settings. It makes no exhaustive claim of priority.
