# A harmonic that every scan can miss

[Model and claim](README.md) · [Signed scan](scan.md) · [Ramsey schedule](ramsey.md)

Take δ as in the theorem. For sufficiently large T choose

```math
k=\left\lceil\frac{\ln(1/\delta)}{b}\right\rceil,\qquad
g_0(x)=0,\qquad g_1(x)=c\cos(kx)
```

with a small absolute constant c in (0,1). These two boundary functions are admissible. At the scanner their field values differ everywhere by at most cδ. At the target they differ by

```math
\Delta=c e^{-ak}\ge c e^{-a}\delta^{a/b}.
```

The task is to show that no adaptive receiver can separate the two inputs with nearly perfect accuracy. The field difference is uniformly small, even at the best position chosen for this particular pair.

## The coherent bound

When γT ≤ 1, δ equals 1/T. For a visit of duration t at any location, the two phase unitaries differ in operator norm by at most tcδ/2. For any joint input with an ancilla, expand the difference of the two output states into two terms by changing one unitary factor at a time. Their trace distance, using half the trace norm, is at most tcδ/2. Applying the same dephasing channel cannot increase it.

Compare protocols that use the first field for the first j visits and the second field thereafter, padding stopped branches with zero time. Consecutive protocols have a common prefix. Average the one-visit bound over that prefix, and use contraction under the common adaptive continuation, including all classical records. On summing over j the durations are averaged under the same all-first-field protocol because every prefix follows that protocol. Its total time on every branch is at most T. Thus the total variation of the final observations is at most c/2. This also explains why postselection or entanglement with stored qubits cannot evade the bound on an unconditional estimate.

## The dephased bound

When γT > 1, δ equals √(γ/T). Simulate every nonzero visit by a classical draw of a phase with normal distribution

```math
\mathcal N\big(t f_b(x),\,2\gamma t\big)
```

and apply the corresponding unitary phase rotation. Its first circular moment reproduces exactly the stipulated channel, including when the qubit is entangled. Independent draws reproduce the successive noise increments.

For an upper bound on distinguishability, keep the complete phase transcript in the simulator. Conditional on the same transcript and earlier measurement history, the remaining quantum states and all control rules are the same under both hypotheses. Given that history, the two conditional normal laws have common variance and relative entropy at most

```math
\frac{t^2(c\delta)^2}{4\gamma t}
=\frac{tc^2\delta^2}{4\gamma}.
```

Controls and simulated measurements given those phases contribute zero additional conditional divergence. A zero-time query contributes zero. By the chain rule and the hard time cap the relative entropy is at most c²/4. Pinsker's inequality bounds total variation by c/√8. Discarding the simulator's private record cannot increase this distance.

## Turn testing into squared loss

For example c = 1/4 keeps total variation below one half in both regimes. Decide which of the two target values is nearer the reported estimate. A wrong decision incurs squared error at least Δ²/4. Under equal priors the smallest testing error is half of one minus total variation. Therefore the worst squared risk is at least Δ²/16. This matches the [signed scan](scan.md) in order, including when γ varies with T.

The obstruction uses a single admissible spatial frequency. It holds even when the estimator knows in advance that only these two fields can be present.
