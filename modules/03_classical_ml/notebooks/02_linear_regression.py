"""Linear regression demo."""

import numpy as np
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Small synthetic regression dataset
X, y = make_regression(n_samples=100, n_features=2, noise=5.0, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Fit model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
pred = model.predict(X_test)

# Evaluate
mse = mean_squared_error(y_test, pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, pred)
r2 = r2_score(y_test, pred)
print("coefficients:", model.coef_)
print("intercept:", model.intercept_)
print(f"MSE={mse:.2f} RMSE={rmse:.2f} MAE={mae:.2f} R2={r2:.3f}")

# Compare to a naive baseline: predict the training mean
naive = np.full_like(y_test, y_train.mean())
print("naive RMSE:", np.sqrt(mean_squared_error(y_test, naive)))
