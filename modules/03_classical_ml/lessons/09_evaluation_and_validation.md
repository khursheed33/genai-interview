# Lesson 09 — Evaluation & Validation

## Why it matters

A model's accuracy alone can be deeply misleading. Metrics and validation design determine whether you're solving the real problem. This lesson covers bias-variance, cross-validation, metrics, imbalance, and regularization.

## Prerequisites

- [Lesson 01 — ML Landscape](01_ml_landscape.md)
- [Module 2: Statistics](../../02_math_foundations/lessons/06_statistics.md)

## Key terms

- **Bias**: Error from overly simple assumptions (underfitting).
- **Variance**: Error from sensitivity to training data (overfitting).
- **Bias-variance tradeoff**: Reducing one often increases the other.
- **Overfitting**: Low training error, high validation/test error.
- **Underfitting**: High training error and high validation error.
- **Regularization**: Penalizing complex models to reduce overfitting.
- **Cross-validation (CV)**: Repeatedly training/validating on different folds of training data.
- **Confusion matrix**: Table of predicted vs true classes: TP, TN, FP, FN.
- **Accuracy**: Fraction correct; misleading with imbalance.
- **Precision**: Of predicted positives, fraction truly positive.
- **Recall (sensitivity)**: Of true positives, fraction found.
- **F1**: Harmonic mean of precision and recall.
- **ROC-AUC**: Area under ROC curve; discrimination across thresholds.
- **PR-AUC**: Area under precision-recall curve; better for rare positives.
- **RMSE**: Root mean squared error for regression.
- **Class imbalance**: One class much more frequent than others.

## Intuition

A student who memorizes practice questions (overfit) fails new questions. A student who barely studies (underfit) fails both. Cross-validation is like practice exams across different question sets.

Metrics answer different business questions:
- spam filter: precision matters (don't hide real email)
- cancer screening: recall matters (don't miss cases)

## Formal explanation

### Confusion matrix
| | Predicted + | Predicted − |
|---|---|---|
| Actual + | TP | FN |
| Actual − | FP | TN |

$$
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
$$
$$
Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN}
$$
$$
F1=\frac{2PR}{P+R}
$$

### Bias-variance decomposition (conceptual)
$$
Error \approx Bias^2 + Variance + IrreducibleNoise
$$

### Regularization
L2 (Ridge): penalize $\sum w_j^2$; L1 (Lasso): penalize $\sum |w_j|$. Shrinks coefficients to reduce variance.

### Cross-validation
K-fold: split training data into K folds; train on K-1, validate on 1, rotate. Use `cross_val_score` or `GridSearchCV`.

## Worked example

Test set: 100 emails, 10 spam / 90 ham. A model predicts everything ham.
- Confusion: TP=0, TN=90, FP=0, FN=10.
- Accuracy = 90/100 = 90% (looks great!)
- Recall for spam = 0/(0+10) = 0 (useless for finding spam).

This is why accuracy fails with imbalance.

## Code example

Run: `python modules/03_classical_ml/notebooks/09_evaluation.py`

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    confusion_matrix, accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, average_precision_score,
)

# Imbalanced classification
X, y = make_classification(n_samples=1000, n_features=10, weights=[0.9, 0.1],
                           random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

model = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced"))
model.fit(X_train, y_train)
pred = model.predict(X_test)
proba = model.predict_proba(X_test)[:, 1]

print("confusion:\n", confusion_matrix(y_test, pred))
print("accuracy:", accuracy_score(y_test, pred))
print("precision:", precision_score(y_test, pred))
print("recall:", recall_score(y_test, pred))
print("F1:", f1_score(y_test, pred))
print("ROC-AUC:", roc_auc_score(y_test, proba))
print("PR-AUC:", average_precision_score(y_test, proba))

# Cross-validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(model, X_train, y_train, cv=cv, scoring="f1")
print("CV F1:", scores, "mean:", scores.mean())
```

## Common mistakes and pitfalls

- **Using accuracy with rare classes**: see example above.
- **Tuning threshold on test set**: tune on validation.
- **Ignoring calibration**: AUC doesn't measure probability quality.
- **Single split instability**: use CV when data is small.
- **Cross-validation without stratification**: class proportions vary.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 9.

- 🟢 Compute TP/FP/FN/TN and precision/recall/F1 from a small table.
- 🟡 Train a model and report accuracy, F1, ROC-AUC on imbalanced data.
- 🔴 Compare class_weight=None vs balanced and explain metric changes.

## Recap

- Bias-variance guides model complexity choices.
- Cross-validation gives stable validation estimates.
- Choose metrics based on class balance and costs.
- Precision/recall/F1/ROC-AUC/PR-AUC each answer different questions.

### Self-check questions

1. When is accuracy misleading?
2. What is the difference between precision and recall?
3. Why stratify CV folds?

## Further reading

- scikit-learn metrics docs: https://scikit-learn.org/stable/modules/model_evaluation.html
- scikit-learn cross-validation: https://scikit-learn.org/stable/modules/cross_validation.html
