# NumPy Vectorization and Numerical Validation

## Vectorization

Vectorization expresses operations on whole arrays rather than explicit Python loops.

```python
import numpy as np

y = np.array([10., 4.])
y_pred = np.array([7., 5.])
residuals = y - y_pred
squared_errors = residuals ** 2
mse = np.mean(squared_errors)
```

The arrays contain residuals `[3, -1]` and squared errors `[9, 1]`; MSE is 5. NumPy performs elementwise operations using optimized array routines.

## Array shapes and broadcasting

In Exercise 2, both target and prediction arrays have shape `(100,)`. Subtracting a `(100, 1)` array from a `(100,)` array would instead broadcast to `(100, 100)`, producing unintended pairwise differences. Verify compatible shapes before computing metrics.

## Floating-point precision

Floating-point numbers have finite precision. Mathematically equivalent calculations can differ slightly because of rounding. Exact equality is therefore not always suitable for numerical validation.

```python
np.testing.assert_allclose(mse, 5.0, rtol=1e-12, atol=1e-12)
```

The finite-value comparison checks

$$|a-b|\leq \mathrm{atol}+\mathrm{rtol}|b|$$

Absolute tolerance controls the permitted absolute difference near zero; relative tolerance scales with the reference magnitude. Choose tolerances appropriate to the algorithm and numerical precision.

## Reproducible validation

Exercise 2 compares the NumPy implementation of MSE against Scikit-learn. The assertion passed. This verifies agreement for the tested dataset, not correctness for every possible input.
