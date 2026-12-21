"""Trees, forests, boosting demo."""

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

# Built-in dataset (small and bundled with scikit-learn; no download needed)
from sklearn.datasets import load_diabetes

data = load_diabetes()
X, y = data.data, data.target

# Use a subset to keep it fast locally (diabetes has 442 rows, so use a random 300)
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
print("top features:", [(data.feature_names[i], round(importances[i], 3)) for i in top])
