from sklearn.linear_model import LinearRegression


X = [[1], [2.1], [3]]
y = [[1], [2], [3]]

model = LinearRegression()
model.fit(X, y)

x_pred = [[4]]
prediction = model.predict(x_pred)

print("Prediction:", prediction)
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)
print("R² score:", model.score(X, y))

slope = model.coef_[0][0]
intercept = model.intercept_[0]

manual_prediction = slope * 4 + intercept
print("Manual prediction:", manual_prediction)

import numpy as np

np.testing.assert_allclose(
    prediction[0][0],
    manual_prediction,
    rtol=1e-12,
    atol=1e-12,
)

print("PASS: Manual and Scikit-learn predictions match.")