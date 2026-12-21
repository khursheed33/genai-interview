# Lesson 04 — Trees, Forests, Boosting

## Why it matters

Tree-based models are strong on tabular data, require less feature scaling, and capture nonlinear patterns. Random forests and gradient boosting are common winners on structured datasets.

## Prerequisites

- [Lesson 01 — ML Landscape](01_ml_landscape.md)
- [Lesson 03 — Logistic Regression](03_logistic_regression.md)

## Key terms

- **Decision tree**: A model that splits feature space into regions using if/else rules.
- **Root node**: Top node of a tree.
- **Split**: A condition on a feature (e.g., `age > 30`).
- **Leaf**: Final node that makes a prediction.
- **Impurity**: Measure of mixed labels in a node (Gini or entropy).
- **Random forest**: Many decision trees trained on bootstrapped data with random feature subsets; predictions averaged/voted.
- **Bagging**: Training many models on random subsets to reduce variance.
- **Gradient boosting**: Building trees sequentially, each fitting the errors/residuals of previous trees.
- **Overfitting**: Learning noise in training data; poor generalization.
- **Feature importance**: A score indicating how much a feature helped splits.

## Intuition

A tree is like a flow chart of decisions. A forest votes many flowcharts. Boosting builds a team where each new member focuses on previous mistakes.

```text
Single tree:        Forest:            Boosting:
   root              tree1 \           tree1 -> residuals -> tree2 -> ...
  /    \             tree2  > vote
 leaf  leaf          tree3 /
```

Deep trees memorize; shallow trees underfit. Forests reduce variance; boosting reduces bias.

## Formal explanation

### Splitting criterion
For classification, Gini impurity:
$$
Gini(p)=1-\sum_k p_k^2
$$
A good split reduces impurity (weighted sum of child impurities).

For regression, splits minimize variance/SSE in children.

### Random forest
1. Sample data with replacement (bootstrap).
2. At each split, consider a random subset of features.
3. Grow trees deeply.
4. Average (regression) or vote (classification).

### Gradient boosting
1. Start with an initial prediction.
2. Compute residuals (errors).
3. Fit a weak tree to residuals.
4. Add a scaled tree update.
5. Repeat.

Parameters like `max_depth`, `n_estimators`, `learning_rate` control capacity.

## Worked example

Split example: 10 samples, 6 spam/4 ham. A feature "contains 'free'" splits:
- Left (contains): 5 spam, 0 ham -> pure
- Right: 1 spam, 4 ham

This split reduces impurity a lot, so a tree picks it.

Boosting numeric intuition:
- True target 10, initial prediction 6 -> residual 4.
- Tree 1 predicts residual 3.5 -> new prediction 9.5.
- Residual 0.5 -> tree 2 predicts 0.4 -> final 9.9.

## Code example

Run: `python modules/03_classical_ml/notebooks/04_trees_boosting.py`

```python
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# Small built-in dataset (no download needed)
from sklearn.datasets import load_diabetes

data = load_diabetes()
X, y = data.data, data.target

# Use a subset to keep it fast locally
rng = np.random.default_rng(42)
idx = rng.choice(len(X), size=min(300, len(X)), replace=False)
X, y = X[idx], y[idx]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

rf = RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
pred_rf = rf.predict(X_test)
print("RF RMSE:", np.sqrt(mean_squared_error(y_test, pred_rf)))

gb = GradientBoostingRegressor(n_estimators=100, max_depth=3, learning_rate=0.1, random_state=42)
gb.fit(X_train, y_train)
pred_gb = gb.predict(X_test)
print("GB RMSE:", np.sqrt(mean_squared_error(y_test, pred_gb)))

# Feature importance (tree-based)
importances = rf.feature_importances_
top = np.argsort(importances)[::-1][:5]
print("top features:", [(data.feature_names[i], round(importances[i],3)) for i in top])
```

`xgboost`/`lightgbm` are optimized boosted-tree libraries; scikit-learn's `GradientBoostingRegressor` is enough to learn the concept locally.

## Common mistakes and pitfalls

- **Growing trees too deep**: overfitting; prune or limit `max_depth`.
- **Ignoring class imbalance in trees**: use class weights/resampling.
- **Trusting feature importance blindly**: correlated features split importance.
- **Tuning on test data**: keep test set held out.
- **Using trees for very high-dimensional sparse text data without care**: linear models often better.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 4.

- 🟢 Train a decision tree on iris; print depth and accuracy.
- 🟡 Compare random forest vs logistic regression on a tabular dataset.
- 🔴 Tune `max_depth` and `n_estimators` using cross-validation.

## Recap

- Trees split feature space into decisions; forests average many trees.
- Boosting sequentially fits residuals.
- Trees handle nonlinearity and need little preprocessing.
- Control capacity to avoid overfitting.

### Self-check questions

1. What is Gini impurity?
2. Why does a random forest reduce variance?
3. What does a boosting tree learn from?

## Further reading

- scikit-learn ensemble docs: https://scikit-learn.org/stable/modules/ensemble.html
- Breiman, "Random Forests" (2001): https://link.springer.com/article/10.1023/A:1010933404324
- Friedman, "Greedy Function Approximation: A Gradient Boosting Machine" (2001): https://projecteuclid.org/journals/annals-of-statistics/volume-29/issue-5/Greedy-Function-Approximation-A-Gradient-Boosting-Machine/10.1214/aos/1013203451.full
