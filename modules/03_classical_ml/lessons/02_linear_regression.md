# Lesson 02 — Linear Regression

## Why it matters

Linear regression is the simplest useful predictive model and a baseline for regression tasks. It also teaches core ML ideas: loss functions, fitting parameters, residuals, and evaluation.

## Prerequisites

- [Lesson 01 — ML Landscape](01_ml_landscape.md)
- [Module 2: Gradients](../../02_math_foundations/lessons/03_calculus_derivatives_gradients.md)

## Key terms

- **Linear regression**: A model that predicts a number as a weighted sum of input features plus a bias.
- **Feature**: Input variable $x_j$.
- **Weight/Coefficient**: Learned multiplier $\beta_j$ for a feature.
- **Bias/Intercept**: Learned constant term $\beta_0$.
- **Residual**: Difference between predicted and true value.
- **MSE (Mean Squared Error)**: Average squared residual.
- **RMSE (Root Mean Squared Error)**: Square root of MSE, in the target units.
- **MAE (Mean Absolute Error)**: Average absolute residual; robust to outliers.
- **R²**: Fraction of target variance explained by the model.
- **Closed-form solution**: A direct formula for the best parameters (no iterative training).

## Intuition

Fit a straight line through points by minimizing total squared error.

```text
y
|        x
|     x /        fitted line
|   x /
|  /
+---------------- x
```

Each point's vertical distance to the line is a residual. Squaring makes big misses costly.

## Formal explanation

For $n$ samples and $d$ features:
$$
\hat{y} = \beta_0 + \beta_1 x_1 + ... + \beta_d x_d
$$
Vector form with a column of 1s added to $X$:
$$
\hat{\mathbf{y}} = X\boldsymbol{\beta}
$$

MSE loss:
$$
L(\boldsymbol{\beta}) = \frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2
$$

Closed-form (ordinary least squares):
$$
\boldsymbol{\beta} = (X^TX)^{-1}X^Ty
$$

Gradient descent alternative:
$$
\boldsymbol{\beta}_{new} = \boldsymbol{\beta} - \eta \frac{2}{n}X^T(X\boldsymbol{\beta}-y)
$$

Metrics:
$$
RMSE=\sqrt{MSE},\quad MAE=\frac{1}{n}\sum|y_i-\hat y_i|,\quad
R^2=1-\frac{\sum(y_i-\hat y_i)^2}{\sum(y_i-\bar y)^2}
$$

## Worked example

One feature: `x=[1,2,3]`, `y=[2,4,6]`. The relationship is exactly $y=2x$.
- Model $\hat y = \beta_0 + \beta_1 x$.
- Best fit: $\beta_0=0$, $\beta_1=2$.
- Predictions: `[2,4,6]`, residuals `[0,0,0]`, MSE=0, RMSE=0, $R^2=1$.

If prediction for x=2 were 3.5, residual = 3.5-4 = -0.5, squared = 0.25.

## Code example

Run: `python modules/03_classical_ml/notebooks/02_linear_regression.py`

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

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
```

## Common mistakes and pitfalls

- **Applying linear regression to nonlinear data without feature changes**: poor fit.
- **Not comparing to a baseline**: R² can look good while being useless.
- **Extrapolation**: predictions outside training range are unreliable.
- **Multicollinearity**: highly correlated features make coefficients unstable.
- **Outliers**: squared error is sensitive; consider robust models.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 2.

- 🟢 Fit a line to `x=[1,2,3]`, `y=[3,5,7]` and report coefficients.
- 🟡 Compute RMSE by hand for 3 predictions.
- 🔴 Fit on a nonlinear dataset, compare to a baseline, and explain failure.

## Recap

- Linear regression predicts numbers via a weighted sum.
- Fit by minimizing squared error (closed-form or gradient descent).
- RMSE/MAE/R² measure performance; compare to baselines.
- Check assumptions and avoid extrapolation.

### Self-check questions

1. What does a coefficient mean?
2. Why is RMSE in target units but MSE not?
3. What is a residual?

## Further reading

- scikit-learn Linear Regression docs: https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares
- ISLR regression chapter: https://www.statlearning.com/
