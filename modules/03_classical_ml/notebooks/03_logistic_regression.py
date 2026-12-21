"""Logistic regression demo."""

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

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
