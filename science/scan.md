# Write a spatial inverse into one phase

[Model](README.md) · [Read the phase](ramsey.md) · [Hidden mode](converse.md)

A mode with integer frequency k is smaller at the scanner by exp(−(b−a) times the absolute frequency). Exact inversion would multiply each mode by the reciprocal of that factor. Stop at frequency K to limit amplification.

## An exact formula on the retained modes

Take a nonnegative integer K and N = 2K+1. At positions xⱼ = 2πj/N for j from zero through N−1 form real weights

```math
w_j=\frac1N
\left(1+2\sum_{k=1}^K e^{(b-a)k}\cos(kx_j)\right).
```

Let S be the sum of wⱼ $`f_b(x_j)`$, and W the sum of the absolute weights. Discrete orthogonality gives

```math
\sum_j w_j e^{i\ell x_j}=e^{(b-a)|r(\ell)|},
```

where r(ℓ) is the unique integer in [−K,K] congruent to ℓ modulo N. Expand each cosine into its two exponentials. Only the index congruent to −ℓ remains after summing over the grid. This proves the identity, including the constant response one. In particular,

```math
1\le W\le 1+2\sum_{k=1}^K e^{(b-a)k}
\le C_{a,b} e^{(b-a)K}.
```

An extra factor K would worsen the statistical rate. The geometric growth at fixed b−a is what avoids it.

## Count aliased modes once

Every frequency through K contributes exactly its desired coefficient to S. Higher modes alias to the retained indices. For any such ℓ the contribution per unit coefficient obeys

```math
0\le e^{-b|\ell|+(b-a)|r(\ell)|}\le e^{-a|\ell|}.
```

Subtracting the desired multiplier therefore costs at most exp(−a times the absolute frequency). Using the coefficient bound and summing both signs gives

```math
|S-f_a(0)|\le 2\sum_{k=K+1}^{\infty}e^{-ak}
\le C_a e^{-aK}.
```

For example the mode N equals one on every grid point. Its inferred contribution from a unit cosine is exp(−bN), whereas its actual contribution is exp(−aN). Finite sampling cannot separate it from a constant of the same sensed amplitude. The bound above includes this error.

## Signed dwell times

Put θ = S/W, which lies in [−1,1]. Prepare the plus eigenstate of X. To accumulate a phase for time τ, visit xⱼ for the positive duration τ times the absolute weight divided by W. Skip zero weights. Surround a negative-weight visit with X pulses. Conjugation reverses the sign of Z and preserves its dephasing channel. All resulting phase rotations commute and the elapsed sensing times add to τ. The final X and Y expectations are

```math
e^{-\gamma\tau}\cos(\tau\theta),\qquad
e^{-\gamma\tau}\sin(\tau\theta).
```

The qubit stays coherent across the positions within a scan. A single sign measured in one basis is the only data needed from that scan. The [readout argument](ramsey.md) explains how to choose multiple scan lengths without assuming that the accumulated phase is small.

## Choose the cutoff

Use the scalar estimator of θ with expected squared error at most Cδ² proved on the [next page](ramsey.md). Multiply it by W and clip the answer to [−1,1], which cannot increase the error. The mean squared error is at most

```math
2C W^2\delta^2+2|S-f_a(0)|^2
\le C_{a,b}\left(e^{2(b-a)K}\delta^2+e^{-2aK}\right).
```

Take K = floor(ln(1/δ)/b). Each summand is at most a constant times δ raised to 2a/b. Only order ln(1/δ) positions are required, though they may be revisited many times. The result charges all dwell times and assumes free travel between them.
