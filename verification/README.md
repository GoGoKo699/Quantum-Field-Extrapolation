# Reproduce the signed scan

[Overview](../README.md) · [Spatial construction](../science/scan.md) · [Python source](check.py)

Use Python 3.10 or newer with NumPy installed. From the repository root run

```bash
python3 verification/check.py
```

Expected output

```text
Signed dwell times, alias obstruction and tail controls passed.
```

The script uses a fixed random seed of 531, two height pairs and four cutoff values from 2 to 16. It constructs cosine sums out to six times each cutoff, evaluates the scanner on the discrete grid and compares the signed reconstruction with a direct calculation at the target. It also checks the absolute weight bound with numerical slack 10⁻⁶.

A separate tone with frequency equal to the number of positions looks constant on the whole grid. The code verifies this alias and the discrepancy in the two heights' amplitudes. Finally it multiplies diagonal qubit rotations and checks their accumulated relative phase against the signed sum to absolute tolerance 10⁻⁷. The diagonal convention removes an irrelevant global phase.

The random coefficients test the coefficient-wise tail estimate, which only uses a bound on each cosine coefficient. Their sum need not have boundary supremum one. Dividing each test field by the larger of one and its absolute coefficient sum gives an admissible example with all linear errors scaled down. The single-tone example already meets the boundary bound.

The finite calculations check the spatial inverse and its unitary implementation. The [Ramsey risk](../science/ramsey.md) and [lower bound](../science/converse.md) follow from separate probability arguments.
