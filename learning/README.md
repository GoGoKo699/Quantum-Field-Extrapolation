# Learn the extrapolation experiment

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific model](../science/README.md) · [Checks](../verification/README.md)

## Starting point

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 draft. Read §§2.1.2 and 2.3.1 on states and measurement effects, then §3.1.1 on distinguishing two quantum states. Apply the measurement rule to a qubit initially in the plus eigenstate of X. When its off-diagonal entry is multiplied by exp(−γt−iφ), the X and Y sign means become the cosine and sine of φ times the same decaying factor. The [scan](../science/scan.md) specifies what physical quantity φ should encode.

For the converse, two nearly indistinguishable experiments place a lower bound on the error of estimating any number that differs substantially between their inputs. Watrous's two-state result explains this step for quantum measurements. When a classical transcript is available the corresponding distance reduces to total variation.

## Try three positions

Set K = 1 and choose b−a = ln 2. The positions are 0, 2π/3 and 4π/3. Their weights are 5/3, −1/3 and −1/3. Check that the weights sum to one and that applying them to the first cosine gives two. The first mode therefore gains exactly its missing attenuation factor.

The absolute weights sum to 7/3. Spend 5/7 of a scan at the first point and 1/7 at each of the next two. Surround both negative contributions with sign-reversing X pulses. A signal constant across space accumulates just 3/7 of the phase it would at one point. Multiplying the inferred frequency by 7/3 restores the constant while magnifying statistical noise.

Now insert the third cosine. It is one at all three positions, so the weights amplify it by one instead of eight. The [tail bound](../science/scan.md#count-aliased-modes-once) quantifies how much this failure can cost at positive target height.

## Continue to the theorem

[Steps M01–M10](milestones.md#background) set up sensing and error. [Steps M11–M30](milestones.md#the-argument) connect signed scans, geometric time allocation and the hidden harmonic. To check the exponent, use a target halfway down and compare a constant dephasing rate with a rate below 1/T.
