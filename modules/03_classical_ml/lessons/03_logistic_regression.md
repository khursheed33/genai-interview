# Lesson 03 — Logistic Regression

## Why it matters

Logistic regression is a simple, reliable baseline for classification. It outputs probabilities and is easy to interpret, making it a common first model for binary decisions.

## Prerequisites

- [Lesson 02 — Linear Regression](02_linear_regression.md)
- [Module 2: Cross-entropy](../../02_math_foundations/lessons/07_information_theory.md)

## Key terms

- **Logistic regression**: A linear model for classification that predicts class probabilities using the sigmoid function.
- **Sigmoid**: Function mapping any number to $(0,1)$: $\sigma(z)=1/(1+e^{-z})$.
- **Logit**: The input to sigmoid, $z = w\cdot x+b$.
- **Decision boundary**: The threshold (usually 0.5 probability) that separates classes.
- **Cross-entropy/log loss**: Loss for probability predictions.
- **Softmax**: Generalization of sigmoid for more than two classes; converts scores to probabilities.
- **Calibration**: How well predicted probabilities match observed frequencies.
- **Precision/Recall/F1**: Classification metrics defined in Lesson 9.

## Intuition

Linear regression can output any number, but probabilities must be between 0 and 1. Sigmoid squashes the linear score into that range.

```text
z = w·x + b  (any real number)
      |
   sigmoid
      v
p in (0,1)
```

If $p \ge 0.5$, predict class 1; otherwise class 0.

## Formal explanation

### Binary logistic model
$$
p(y=1|x)=\sigma(z)=\frac{1}{1+e^{-z}},\quad z=w\cdot x+b
$$

### Cross-entropy loss
For label $y\in\{0,1\}$ and prediction $\hat p$:
$$
L = -[y\log(\hat p)+(1-y)\log(1-\hat p)]
$$

### Multiclass (softmax)
For class $k$ score $z_k$:
$$
\hat p_k = \frac{e^{z_k}}{\sum_j e^{z_j}}
$$

Gradient of binary cross-entropy w.r.t. $z$ has a simple form:
$$
\frac{\partial L}{\partial z}=\hat p - y
$$

## Worked example

Let `z = 2.0`.
$$
\sigma(2)=\frac{1}{1+e^{-2}}=\frac{1}{1+0.1353}\approx0.8808
$$
If true label $y=1$:
$$
L=-\log(0.8808)\approx0.1269
$$
If true label $y=0$:
$$
L=-\log(1-0.8808)=-\log(0.1192)\approx2.1269
$$
Confidently wrong predictions are heavily penalized.

## Code example

Run: `python modules/03_classical_ml/notebooks/03_logistic_regression.py`

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Built-in binary classification dataset
data = load_breast_cancer()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scale features then fit logistic regression
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))
model.fit(X_train, y_train)

# Probabilities and class predictions
probs = model.predict_proba(X_test)[:, 1]
preds = (probs >= 0.5).astype(int)

print("accuracy:", accuracy_score(y_test, preds))
print("confusion matrix:\n", confusion_matrix(y_test, preds))
print(classification_report(y_test, preds, target_names=data.target_names))

# Sigmoid check by hand
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

print("sigmoid(2.0):", sigmoid(2.0))
```

## Common mistakes and pitfalls

- **Not scaling features**: logistic regression with regularization is sensitive to scale.
- **Using accuracy on imbalanced data**: can be misleading (Lesson 9).
- **Treating probability as certainty**: probabilities can be miscalibrated.
- **Wrong threshold**: 0.5 may not be optimal for business costs.
- **Confusing logistic regression with classification algorithm family**: it is a linear classifier with probabilistic output.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 3.

- 🟢 Compute sigmoid(0), sigmoid(2), sigmoid(-2) by hand.
- 🟡 Train logistic regression on a built-in dataset and report confusion matrix.
- 🔴 Change decision threshold from 0.5 to 0.3 and explain precision/recall tradeoff.

## Recap

- Logistic regression predicts probabilities via sigmoid/softmax.
- It is trained by minimizing cross-entropy.
- Scale features and choose thresholds based on costs.
- Evaluate with confusion matrix and metrics, not accuracy alone.

### Self-check questions

1. What does sigmoid do?
2. Why is cross-entropy used rather than MSE?
3. How does changing the threshold affect recall?

## Further reading

- scikit-learn Logistic Regression docs: https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression
- ISLR classification chapter: https://www.statlearning.com/
