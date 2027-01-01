# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first ten steps establish the physical assumptions and the quantity being optimized. The remaining twenty build the construction and its converse in proof order. The fourth column identifies the preceding step on this reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | What defines the unknown source? | Identify the real bounded boundary function and its period. | Start | [Model](../science/README.md) |
| M02 | Why are individual Fourier coefficients bounded? | Apply the triangle inequality to the normalized integral. | M01 | [Model](../science/README.md) |
| M03 | How does height suppress a mode? | Check Laplace’s equation on a single attenuated exponential. | M02 | [Model](../science/README.md) |
| M04 | Why are all sensed values bounded? | Use the positive unit-mass Poisson kernel. | M03 | [Model](../science/README.md) |
| M05 | Which number is the goal? | Evaluate the field at a single point below the scanner. | M04 | [Model](../science/README.md) |
| M06 | What happens during a visit? | Write the phase and damping factor of the off-diagonal entry. | M05 | [Model](../science/README.md) |
| M07 | How are qubit signs observed? | Convert the off-diagonal entry into X and Y expectation values. | M06 | [Scan](../science/scan.md) |
| M08 | What is charged to the experiment? | Sum each probe duration even for simultaneous visits. | M07 | [Model](../science/README.md) |
| M09 | Where may the controls adapt? | Distinguish recorded positions from a coherent address query. | M08 | [Model](../science/README.md) |
| M10 | What is minimized? | Compare worst-case mean squared errors over all admissible boundary functions. | M09 | [Model](../science/README.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M11 | How large is the missing attenuation? | Write the ratio of the target and scan multipliers for a single mode. | M10 | [Scan](../science/scan.md) |
| M12 | Why use an odd spatial grid? | Identify a unique retained representative of every frequency residue. | M11 | [Scan](../science/scan.md) |
| M13 | How are the weights constructed? | Expand the cosine weights into paired complex exponentials. | M12 | [Scan](../science/scan.md) |
| M14 | Which frequencies are recovered exactly? | Apply discrete orthogonality to every retained index. | M13 | [Scan](../science/scan.md) |
| M15 | Why is no extra logarithm needed? | Sum the geometric sequence of absolute mode weights. | M14 | [Scan](../science/scan.md) |
| M16 | What happens to an aliased mode? | Bound its inferred multiplier by the actual target multiplier. | M15 | [Scan](../science/scan.md) |
| M17 | How is a negative weight realized? | Conjugate Z by X and check that dephasing is unchanged. | M16 | [Scan](../science/scan.md) |
| M18 | Why normalize the dwell times? | Ensure the sum of positive durations equals the chosen scan length. | M17 | [Scan](../science/scan.md) |
| M19 | What is the shortest phase measurement for? | Place the full prior frequency interval in a single angular branch. | M18 | [Ramsey](../science/ramsey.md) |
| M20 | How long may a coherent scan last? | Limit attenuation to a fixed factor by comparing duration to inverse dephasing. | M19 | [Ramsey](../science/ramsey.md) |
| M21 | How accurate is an empirical angle? | Bound vector error on the inner ball and its tail outside. | M20 | [Ramsey](../science/ramsey.md) |
| M22 | Which phase lift should be used? | Bound the previous frequency error in the next scale’s angle units. | M21 | [Ramsey](../science/ramsey.md) |
| M23 | How costly is a wrong lift? | Sum the largest possible later movements using a geometric series. | M22 | [Ramsey](../science/ramsey.md) |
| M24 | Where should repeats be spent? | Check the exponential early-failure bound against the remaining time budget. | M23 | [Ramsey](../science/ramsey.md) |
| M25 | What scalar risk follows? | Sum first-failure losses and the last angle’s second moment. | M24 | [Ramsey](../science/ramsey.md) |
| M26 | How does the optimal cutoff depend on time? | Balance amplified statistical error against omitted spatial modes. | M25 | [Scan](../science/scan.md) |
| M27 | Which input hides at the scan height? | Choose one cosine with amplitude at the scanner below scalar precision. | M26 | [Converse](../science/converse.md) |
| M28 | Why can adaptive coherent controls miss it? | Change one channel at a time and average its duration on the common prefix. | M27 | [Converse](../science/converse.md) |
| M29 | How does dephasing restrict information? | Reproduce a visit by a Gaussian phase draw and sum conditional relative entropies. | M28 | [Converse](../science/converse.md) |
| M30 | Why must some estimate be inaccurate? | Reduce estimation to a binary choice and compare the target gap with the upper rate. | M29 | [Converse](../science/converse.md) |
