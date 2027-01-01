# Estimate a frequency without knowing its phase wrap

[Model](README.md) · [Signed scan](scan.md) · [Converse](converse.md)

Each scan of duration τ produces an X or Y sign with the [specified expectation](scan.md). We show that the normalized signal θ anywhere in [−1,1] can be estimated with mean squared error

```math
O\left(\max\{T^{-2},\gamma/T\}\right).
```

The method uses geometric interrogation times in the spirit of [Higgins and coauthors](https://arxiv.org/abs/0809.3308). Short times resolve the aliases of long times. Repetitions are weighted so that errors on the earliest decisions are rare.

## A single angle

Choose τ with γτ ≤ 1. Use m independent scans in each of the X and Y bases. The two sample means approximate a planar vector of length at least exp(−1). Estimate its argument, choosing zero if the observed vector vanishes. For the fixed angular tolerance α = π/8, the probability of circular error exceeding α is at most C exp(−cm), uniformly over θ. Indeed the required Euclidean error is at least exp(−1) sin α, so a union bound and Hoeffding's inequality on the coordinates suffice.

The expected squared circular error is at most C/m. On the ball of half the true vector length, the argument error is bounded by a constant times the vector error, whose mean square is O(1/m). Outside the ball the error is at most π and the probability is exponentially small.

## Resolve the aliases

Take times τⱼ = 2ʲ/4 for j from zero to J. At level zero use the principal measured argument divided by τ₀. At each later level choose the lift of the observed argument divided by τⱼ nearest the previous frequency estimate. Break any tie deterministically. Clip to [−1,1] only at the end.

If all angle errors through level j are at most α, the frequency error there is at most α/τⱼ. The first phase lies in [−1/4,1/4]. At each lift the previous error in the new phase units is at most 2α. Including the new angular error gives 3α < π, so the true local lift wins.

If the first error above α occurs at j, the final frequency error is at most C/τⱼ even if every later estimate is wrong. For j positive the previous error is bounded by 2α/τⱼ and each subsequent displacement is at most π divided by its current time. These distances sum geometrically. At j = 0 the same estimate follows from the initial principal range.

## Allocate a hard budget

Let H = min(T,1/γ), interpreting 1/γ as infinity for zero dephasing. Choose a sufficiently small fixed c₀ positive. Let U be the largest time on the ladder at most c₀H. Its index is J. Write R = T/U. Then γU ≤ 1 and R ≥ 1/c₀.

For each j below J take

```math
m_j=\left\lceil A(J-j+\ln R)\right\rceil
```

scans per axis, where A is a sufficiently large absolute constant. This makes the chance of an angle failure at most C times 8 raised to j−J divided by R. The total coarse time, including both axes, is at most C₁ U(1+ln R), by summing the weighted geometric series. First fix A. Then choose c₀ small enough that this coarse time fits within T/2 for every R ≥ 1/c₀. Allocate the remaining time equally between the two axes at U, rounding down to complete pairs of scans. There are order R scans per axis there.

If c₀H is below 1/4, use only τ₀ and as many pairs as fit. The first-angle bound after clipping yields O(1/T) squared error for sufficiently large T. Since H is bounded by a fixed constant in this case, this is also O(1/(TH)).

## Sum the losses

For the multiscale case, the contribution of first failures before J is bounded by

```math
\frac{C}{R U^2}\sum_{j=0}^{J-1}8^{j-J}4^{J-j}
=O\left(\frac{1}{R U^2}\right).
```

On success of all coarse levels, the final angle contributes O(1/(R U²)) by its second moment whenever the correct lift is chosen. A final error above α costs at most C/U² and has probability exponentially small in R. These bounds also cover a ladder with only its first level. Since U lies within a fixed factor of H, the total is O(1/(TH)), as claimed.

[Return to the cutoff calculation](scan.md#choose-the-cutoff)
