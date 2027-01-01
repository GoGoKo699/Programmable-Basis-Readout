# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

Compare the direct Clebsch–Gordan construction with the tridiagonal matrix over several integer and half-integer spins, including singular sectors. Check feasibility of the inverse row-sum diagonal, the one-datum optimum and nonzero low-spin rates. The final limiting value is an illustration, with convergence established by the proof.

## Example output

```text
Clebsch-Gordan and tridiagonal Gram matrices agree, including singular sectors
m/sqrt(n) -> 1, limiting success 0.35385486
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/spin-sectors.md) establishes the quantified result.
