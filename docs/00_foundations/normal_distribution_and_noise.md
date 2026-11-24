# Normal Distribution, Random Noise, and Standard Deviation

## Random noise

Noise represents variation not captured by the underlying relationship. In Exercise 2:

$$y_i=2x_i+3+\varepsilon_i$$

We assume independent normally distributed noise with zero mean:

$$\varepsilon_i\sim\mathcal{N}(0,\sigma^2)$$

## Normal distribution

The normal distribution is a continuous probability distribution with density

$$p(z)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(z-\mu)^2}{2\sigma^2}\right)$$

The mean $\mu$ determines its center; standard deviation $\sigma>0$ determines its spread. Variance is $\sigma^2$.

Approximately 68.27%, 95.45%, and 99.73% of normally distributed values fall within one, two, and three standard deviations of the mean, respectively. These are probabilities, not guaranteed proportions in a finite sample.

| Standard deviation | Variance | Approximate 95% interval for zero-mean noise |
|---:|---:|---:|
| 10 | 100 | -19.6 to 19.6 |
| 50 | 2500 | -98 to 98 |

## Python implementation

```python
import numpy as np

rng = np.random.default_rng(42)
z = rng.normal(loc=0, scale=1, size=100)
noise_10 = 10 * z
noise_50 = 50 * z
```

Both conditions share the same standardized random sample. Only its magnitude changes, allowing a controlled comparison.

A zero population mean does not guarantee a zero sample mean. Similarly, a sample standard deviation need not equal the specified population standard deviation exactly.

## Impact on regression

Larger noise generally makes the underlying relationship harder to estimate accurately. A fitted model minimizes errors on the observed sample, not errors against the unknown true relationship.

## Practice

Predict how training MSE changes when the same noise sample is multiplied by five and ordinary least squares is refitted. Explain your reasoning before running the experiment.
