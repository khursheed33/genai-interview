# Lesson 10 — Hyperparameter Tuning & Practical ML

## Why it matters

Models have settings chosen before training (hyperparameters). Responsible tuning finds better models without contaminating evaluation. Practical ML is also about experiment hygiene, error analysis, and knowing when to stop.

## Prerequisites

- [Lesson 08 — Features & Pipelines](08_features_and_pipelines.md)
- [Lesson 09 — Evaluation & Validation](09_evaluation_and_validation.md)

## Key terms

- **Parameter**: Learned value (e.g., weight).
- **Hyperparameter**: Setting chosen before training (e.g., `max_depth`, `C`, `k`).
- **Grid search**: Exhaustively trying a specified set of hyperparameters.
- **Random search**: Sampling hyperparameter combinations; often more efficient than grid.
- **Bayesian optimization**: Using past results to choose promising configurations.
- **Nested cross-validation**: Outer CV for evaluation, inner CV for tuning.
- **Error analysis**: Manually inspecting mistakes to find patterns.
- **Experiment tracking**: Recording configs, metrics, and artifacts for comparison.
- **Baseline**: A simple reference model.

## Intuition

Tuning is like adjusting a recipe: change one or a few settings, test fairly, keep what helps. Random search often wins because not all settings matter equally.

```text
baseline -> tune a few high-impact knobs -> validate honestly -> error analysis -> decide
```

## Formal explanation

### Search strategies
- Grid: exhaustive over defined grid; expensive if many dims.
- Random: sample N configs; covers more values per dimension.
- Bayesian: build surrogate model of score vs config, sample promising configs.

### Avoiding optimistic bias
If you tune on test data, test score is no longer unbiased. Use:
- train/validation/test, or
- CV on train for tuning, then one final test.

Nested CV is the cleanest when data is small.

## Worked example

Tuning a random forest:
- grid: `max_depth ∈ {3,6,12}`, `n_estimators ∈ {50,100}` -> 6 fits per fold.
- random: sample 6 combinations, possibly including values grid missed (e.g., depth 8).

If validation F1 improves from 0.72 to 0.78, keep the tuned model — but only report final test once.

## Code example

Run: `python modules/03_classical_ml/notebooks/10_tuning.py`

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import f1_score

data = load_breast_cancer()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

pipe = make_pipeline(StandardScaler(), SVC())
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Grid search
grid = {
    "svc__C": [0.1, 1, 10],
    "svc__kernel": ["linear", "rbf"],
}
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
    pipe, param_distributions=param_dist, n_iter=10, cv=cv,
    scoring="f1", random_state=42, n_jobs=-1
)
rnd.fit(X_train, y_train)
print("best random params:", rnd.best_params_, "CV F1:", rnd.best_score_)

# Final test evaluation (once)
final_pred = rnd.predict(X_test)
print("test F1:", f1_score(y_test, final_pred))
```

## Common mistakes and pitfalls

- **Tuning too many hyperparameters**: overfits validation.
- **Reporting tuned CV score as final**: CV is for selection; test is final.
- **No tracking**: can't reproduce the best run.
- **Ignoring simple baselines**: complexity doesn't guarantee value.
- **No error analysis**: metrics hide *how* the model fails.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 10.

- 🟢 Run a grid search over 2 hyperparameters.
- 🟡 Compare grid vs random search with equal fit budgets.
- 🔴 Write a short error analysis from a confusion matrix.

## Checkpoint (Module 3)

**Mini-project:** End-to-end tabular classification.
1. Pick a built-in dataset (e.g., breast cancer, adult-like dataset from OpenML if available, or a small CSV).
2. EDA + cleaning.
3. Build a pipeline with preprocessing.
4. Compare ≥3 models with cross-validation.
5. Tune one model; evaluate once on test.
6. Report: metrics, confusion matrix, top errors, limitations.

## Recap

- Hyperparameters are chosen before training.
- Grid/random/Bayesian search automate tuning.
- Keep test data untouched until final evaluation.
- Track experiments and do error analysis.

### Self-check questions

1. What is the difference between a parameter and hyperparameter?
2. Why is random search often better than grid search?
3. What is nested cross-validation for?

## Further reading

- scikit-learn tuning docs: https://scikit-learn.org/stable/modules/grid_search.html
- Bergstra & Bengio, "Random Search for Hyper-Parameter Optimization" (2012): https://jmlr.org/papers/v13/bergstra12a.html
