# Linear Regression — Coefficient, Slope, and Intercept

## 1. Introduction

Simple linear regression is a supervised machine learning algorithm used to model a linear relationship between an input variable \(x\) and a numerical target \(y\).

The model uses the equation:

\[
\hat{y} = ax + b
\]

Where:

- \(\hat{y}\): predicted value.
- \(x\): input feature.
- \(a\): coefficient, also called the **slope**.
- \(b\): intercept, also called the **y-intercept**.

The training process estimates \(a\) and \(b\) from observed data.

## 2. Coefficient and Slope

In simple linear regression, the coefficient \(a\) is the slope of the fitted line.

It describes how much the predicted value changes when the input increases by one unit.

For example:

\[
\hat{y} = 2x + 3
\]

The coefficient is \(2\).

This means that increasing \(x\) by one unit increases the predicted value by two units.

### Understanding the sign

- **Positive slope:** Predictions increase as \(x\) increases.
- **Negative slope:** Predictions decrease as \(x\) increases.
- **Zero slope:** Predictions remain constant regardless of \(x\).

In Scikit-learn, the learned coefficients are accessible through:

```python
model.coef_
```

For simple linear regression with one target, there is one slope. In multiple linear regression, each input feature has its own coefficient.

## 3. Intercept

The intercept \(b\) represents the model's predicted output when \(x=0\).

For example:

\[
\hat{y} = 2x + 3
\]

When \(x=0\):

\[
\hat{y} = 2(0) + 3 = 3
\]

Therefore, the line crosses the vertical axis at \(y=3\).

The intercept can be positive, negative, or zero.

In Scikit-learn, the learned intercept is accessible through:

```python
model.intercept_
```

**Important:** The intercept is a mathematical property of the fitted model. It does not necessarily have a meaningful real-world interpretation, especially when \(x=0\) lies outside the observed data range.

## 4. Example from Exercise 1

Our training dataset is:

| Input \(x\) | Target \(y\) |
|---|---|
| 1.0 | 1 |
| 2.1 | 2 |
| 3.0 | 3 |

After fitting a Scikit-learn `LinearRegression` model, we obtained:

```text
Coefficient: [[0.99667774]]
Intercept: [-0.02657807]
```

The fitted equation is approximately:

\[
\hat{y} = 0.99667774x - 0.02657807
\]

### Predicting for x = 4

Substitute \(x=4\):

\[
\hat{y} = 0.99667774(4) - 0.02657807
\]

\[
\hat{y} \approx 3.96013
\]

This matches the prediction produced by Scikit-learn:

```text
Prediction: [[3.96013289]]
```

## 5. Extracting Parameters in Python

```python
slope = model.coef_[0][0]
intercept = model.intercept_[0]

manual_prediction = slope * 4 + intercept
```

Why the indexing?

In Exercise 1, the targets were provided as a two-dimensional array:

```python
y = [[1], [2], [3]]
```

Consequently, Scikit-learn returns the coefficients as a two-dimensional array and the intercept as a one-dimensional array.

- `model.coef_[0][0]` extracts the first target's first feature coefficient.
- `model.intercept_[0]` extracts the first target's intercept.

## 6. Key Takeaways

- The **coefficient** is a learned parameter that multiplies an input feature.
- The **slope** is the coefficient of \(x\) in simple linear regression.
- The **intercept** is the predicted output when \(x=0\).
- The slope controls the line's inclination.
- The intercept controls its vertical position.
- Together, these parameters define the fitted regression line.

## 7. Practice Questions

1. For \(\hat{y}=3x+2\), identify the slope and intercept.
2. For \(\hat{y}=-2x+5\), does the prediction increase or decrease as \(x\) increases?
3. For \(\hat{y}=0.5x-2\), calculate the prediction when \(x=10\).
4. What does an intercept of \(-3\) mean?
5. Why are the coefficient and slope the same in simple linear regression?
