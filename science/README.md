# Extrapolating a periodic harmonic field

[Overview](../README.md) · [Spatial scan](scan.md) · [Ramsey readout](ramsey.md) · [Lower bound](converse.md)

## Which fields are allowed?

Use angular position x on a circle of length 2π and a perpendicular height h. At height zero let g be any real measurable periodic function with magnitude at most one almost everywhere. Write

```math
c_k=\frac{1}{2\pi}\int_0^{2\pi}g(x)e^{-ikx}\,dx,\qquad
f_h(x)=\sum_{k\in\mathbb Z} c_k e^{-h|k|} e^{ikx},\quad h\gt0.
```

The Fourier coefficients have magnitude at most one, and the series at positive height converges absolutely. Each term solves Laplace's equation. Summing the geometric series gives a convolution against the Poisson kernel

```math
\frac{1-e^{-2h}}{1-2e^{-h}\cos x+e^{-2h}},
```

which is positive with mean one. Hence every sensed value lies in [−1,1]. The quantity to estimate is the single real number $`f_a(0)`$ at fixed heights 0 < a < b. Translation gives the same result for any specified lateral coordinate.

## What can the sensor do?

One visit to a chosen x at height b lasts time t and acts on a qubit with Hamiltonian $`f_b(x)`$ Z/2 in units with ℏ = 1. Independent Markov dephasing leaves populations unchanged and multiplies the upper off-diagonal entry by

```math
\exp\{-\gamma t-it f_b(x)\}.
```

The known rate γ lies in [0,1]. Distinct visits use independent noise increments. A visit acts on its qubit even when that qubit is entangled with other registers.

A protocol may use a finite sequence of visits interleaved with arbitrary field-independent preparations, controls, noiseless memory and measurements. It may use private randomness and adapt positions and durations to earlier classical results. Every branch has total exposure at most T, summing durations over all probes. Parallel exposures add in this budget and can be ordered because their channels act on different registers. There is no charge for control pulses, travel, preparation or measurement. The model supplies classically selected position queries. A coherent position oracle or access to a noise record would require a different converse.

## Minimax theorem

Let the risk be the infimum over these protocols and estimators of their worst expected squared error over all admissible g. With constants depending only on a and b, uniformly over γ in [0,1] and all sufficiently large T,

```math
\mathcal R(T,\gamma)=
\Theta_{a,b}\!\left(\delta^{2a/b}\right),
\qquad
\delta=\max\{T^{-1},\sqrt{\gamma/T}\}.
```

The rate δ is a scalar root-mean-square precision. The height ratio acts on that precision before squaring. For example, for a/b = 1/2 and γ = 0 the optimal root-mean-square error has order T to power −1/2.

## Why these powers appear

A [signed spatial sum](scan.md) with spatial cutoff K has bias at most a constant times exp(−aK). Normalizing the sum to fit a single qubit's phase costs a factor at most a constant times exp((b−a)K) in standard error. A [multiscale measurement](ramsey.md) estimates the normalized quantity with mean squared error of order at most δ². Balancing the two contributions near exp(−bK) = δ proves the upper bound. A [single cosine](converse.md) at this same scale has a signal hidden by the sensing limit but a larger amplitude at the target.

The constants need not remain bounded when the target approaches either endpoint. At the boundary itself, point values of merely bounded data are not even determined by their harmonic extension. This explains the restriction to positive a.
