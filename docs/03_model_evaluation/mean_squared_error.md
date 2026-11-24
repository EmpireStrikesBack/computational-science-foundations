# Mean Squared Error and Root Mean Squared Error

## Residuals

A residual is the difference between an observed target and its fitted prediction:

$$e_i=y_i-\hat y_i$$

## Mean Squared Error (MSE)

$$\mathrm{MSE}=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2$$

Squaring prevents positive and negative residuals from cancelling and gives large errors more weight. MSE is nonnegative and equals zero only when every prediction matches its target.

Example: actual targets `[10, 4]`, predictions `[7, 5]`. Residuals are `[3, -1]`, squared errors are `[9, 1]`, and MSE is 5.

## Root Mean Squared Error (RMSE)

$$\mathrm{RMSE}=\sqrt{\mathrm{MSE}}$$

RMSE has the same units as the target, while MSE has squared target units. RMSE is not mean absolute error.

## Python implementation

```python
import numpy as np
from sklearn.metrics import mean_squared_error

# y and y_pred are one-dimensional arrays of equal length.
mse = mean_squared_error(y, y_pred)
residuals = y - y_pred
squared_errors = residuals ** 2
manual_mse = np.mean(squared_errors)
rmse = np.sqrt(mse)
np.testing.assert_allclose(mse, manual_mse, rtol=1e-12, atol=1e-12)
```

## Exercise 2 results

Both implementations returned `58.22319192377278`. RMSE is approximately 7.63. The numerical assertion passed.

## Training versus test error

Training MSE evaluates observations used to fit the model. Test MSE evaluates held-out observations. Low training error alone does not establish generalization.

## Limitations

MSE is sensitive to large errors and depends on the scale of the target. Compare it across compatible datasets and evaluation protocols.
