"""Hyperparameter tuning demo."""

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import f1_score
from sklearn.model_selection import (
    GridSearchCV,
    RandomizedSearchCV,
    StratifiedKFold,
    train_test_split,
)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

data = load_breast_cancer()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

pipe = make_pipeline(StandardScaler(), SVC())
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Grid search
grid = {"svc__C": [0.1, 1, 10], "svc__kernel": ["linear", "rbf"]}
search = GridSearchCV(pipe, grid, cv=cv, scoring="f1", n_jobs=-1)
search.fit(X_train, y_train)
print("best grid params:", search.best_params_, "CV F1:", search.best_score_)

# Random search over a wider space
param_dist = {
    "svc__C": np.logspace(-2, 2, 20),
    "svc__gamma": ["scale", 0.01, 0.1, 1.0],
    "svc__kernel": ["linear", "rbf"],
}
rnd = RandomizedSearchCV(
    pipe,
    param_distributions=param_dist,
    n_iter=10,
    cv=cv,
    scoring="f1",
    random_state=42,
    n_jobs=-1,
)
rnd.fit(X_train, y_train)
print("best random params:", rnd.best_params_, "CV F1:", rnd.best_score_)

# Final test evaluation (once)
final_pred = rnd.predict(X_test)
print("test F1:", f1_score(y_test, final_pred))
