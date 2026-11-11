# Exercise 1 — Simple Linear Regression

## Objective

Train a simple linear regression model using Scikit-learn, predict a target value for a new input, inspect the learned slope and intercept, and verify the result independently.

## Training data

| Feature (`X`) | Target (`y`) |
|---:|---:|
| 1.0 | 1 |
| 2.1 | 2 |
| 3.0 | 3 |

Both `X` and `y` were supplied as two-dimensional arrays.

## Model and mathematics

A simple linear regression model predicts:

$$\hat y = ax + b$$

- **Coefficient / slope (`a`)**: change in predicted output for a one-unit increase in the input.
- **Intercept (`b`)**: predicted output when the input is zero.
- **Fitting**: Scikit-learn's `LinearRegression` estimates the parameters by minimizing the sum of squared residuals on the training data.

## Implementation outline

```python
import numpy as np
from sklearn.linear_model import LinearRegression

X = [[1], [2.1], [3]]
y = [[1], [2], [3]]

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[4]])
print("Prediction:", prediction)
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)
print("R² score:", model.score(X, y))

slope = model.coef_[0][0]
intercept = model.intercept_[0]
manual_prediction = slope * 4 + intercept
print("Manual prediction:", manual_prediction)

np.testing.assert_allclose(
    prediction[0][0], manual_prediction, rtol=1e-12, atol=1e-12
)
print("PASS: Manual and Scikit-learn predictions match.")
```

This is a reproducible reference implementation of the validated operations; it need not match the committed file's formatting exactly.

## Observed results

```text
Prediction: [[3.96013289]]
Coefficient: [[0.99667774]]
Intercept: [-0.02657807]
R² score: 0.9966777408637874
Manual prediction: 3.960132890365449
PASS: Manual and Scikit-learn predictions match.
```

The fitted relationship is approximately:

$$\hat y = 0.99667774x - 0.02657807$$

For `x = 4`, this gives approximately `3.96013289`, agreeing with `model.predict([[4]])`.

## Interpreting R²

The coefficient of determination measures goodness of fit relative to predicting the mean target:

$$R^2 = 1 - \frac{\sum_i (y_i - \hat y_i)^2}{\sum_i (y_i - \bar y)^2}$$

The observed training `R² ≈ 0.99668` means the model explains about **99.67% of the variance in these three training targets**. This is **not** a test-set score and does not establish generalization to unseen data.

## Why the array indexing matters

Because `y` was supplied as `[[1], [2], [3]]`, Scikit-learn exposes the coefficient as a two-dimensional array and the intercept as a one-dimensional array:

- `model.coef_[0][0]`: first target's first feature coefficient.
- `model.intercept_[0]`: first target's intercept.
- `prediction[0][0]`: first predicted sample's first target.

## Validation evidence

- Training and prediction: **PASS**.
- Manual prediction compared with Scikit-learn using `np.testing.assert_allclose`: **PASS**.
- `python -m py_compile ex01.py`: **PASS**.
- Whitespace check: **PASS**.
- Git commit: `b63bab5` — `feat: implement and validate linear regression exercise`.
- Clean working tree after commit: **confirmed**.

## Key takeaways

1. In simple linear regression, the coefficient and slope are the same learned parameter.
2. The intercept shifts the prediction line vertically and can be positive or negative.
3. `fit()` learns parameters; `predict()` uses them; `score(X, y)` evaluates the supplied data.
4. Manually reproducing a prediction is a useful correctness check.
5. Floating-point results should be compared using numerical tolerances rather than exact equality.
6. Training performance and generalization performance are distinct concepts.

## Next exercise

Exercise 2 introduces synthetic regression data, visualization, mean squared error (MSE), and the effect of changing noise levels.
