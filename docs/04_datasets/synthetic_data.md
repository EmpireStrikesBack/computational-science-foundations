# Synthetic Data for Machine Learning

## Definition

Synthetic data consists of artificially generated observations rather than directly collected measurements. It allows us to control the underlying relationship and experimental conditions.

## Mathematical model

$$y_i = ax_i+b+\varepsilon_i$$

Here, $a$ is the true slope, $b$ the true intercept, and $\varepsilon_i$ random noise.

## Python implementation

```python
import numpy as np

rng = np.random.default_rng(seed=42)
X = np.linspace(0, 10, 100).reshape(-1, 1)
noise = rng.normal(loc=0, scale=10, size=100)
y = 2 * X.ravel() + 3 + noise
```

- `linspace` creates 100 evenly spaced inputs.
- `reshape(-1, 1)` creates a feature matrix of shape `(100, 1)`.
- `ravel()` produces a one-dimensional array.
- The seed initializes the pseudorandom generator for reproducible experiments under the same implementation and call sequence.
- The target has shape `(100,)`.

## True versus learned relationships

The noise-free relationship is $y=2x+3$. A regression model fitted to noisy observations estimates its own slope and intercept. Exercise 2 obtained a slope of approximately 1.58047 and an intercept of 4.59495.

Synthetic data allows us to compare learned parameters against known ground truth. Real datasets rarely provide this luxury.

## Limitations

Synthetic data is only as realistic as its generating assumptions. Success on synthetic data does not establish performance on real-world data.

## Practice

Generate a dataset without noise and compare the fitted parameters with the true parameters.
