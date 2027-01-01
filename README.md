# How close can a distant quantum sensor see?

A qubit can scan a periodic field only at height b. We want the field at one point at a lower height a. Fine spatial variations decay with distance, so estimating that value requires amplifying the least visible part of the data.

**The height ratio sets the precision exponent.** With total sensing time T and known Markov dephasing rate γ, the optimal worst-case squared error is of order

```math
\left(\max\{T^{-2},\gamma/T\}\right)^{a/b}.
```

For a target halfway between the boundary and the scan, the squared error scales as 1/T during coherent sensing and as √(γ/T) once dephasing dominates.

| Target height | Coherent squared error | Squared error for fixed positive γ at long times |
| --- | ---: | ---: |
| b/4 | $`T^{-1/2}`$ | $`T^{-1/4}`$ |
| b/2 | $`T^{-1}`$ | $`T^{-1/2}`$ |
| 3b/4 | $`T^{-3/2}`$ | $`T^{-3/4}`$ |

A signed scan writes the useful combination of field values into a single Ramsey phase. A high-frequency cosine makes any more accurate extrapolation impossible, even with adaptive visits.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Prior work](references/README.md) · [Checks](verification/README.md)

## Follow the signal

- [Construct the signed spatial weights](science/scan.md) and account for modes above the cutoff.
- [Read the phase without a local prior](science/ramsey.md) under a hard time limit.
- [Test the receiver against a hidden harmonic](science/converse.md) for both coherent and noisy interrogation.

## Assumptions and checks

The boundary data are real, periodic and bounded by one in magnitude. The field is their harmonic extension. Heights are fixed with 0 < a < b. Switching position and applying ideal controls cost no sensing time. Visits are made at classically specified positions, and each sensor's exposure counts toward T.

Run `python3 verification/check.py` from the repository root with NumPy installed. The [verification guide](verification/README.md) explains the signed evolution and alias tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
