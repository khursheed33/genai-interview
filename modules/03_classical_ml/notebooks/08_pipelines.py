"""Pipelines and ColumnTransformer demo."""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Small mixed-type dataset
df = pd.DataFrame(
    {
        "age": [22, 35, np.nan, 41, 28, 33, 25, 39],
        "city": ["Lahore", "Karachi", "Lahore", "Delhi", None, "Karachi", "Delhi", "Lahore"],
        "income": [40000, 60000, 55000, 70000, 45000, 65000, 50000, 72000],
        "bought": [0, 1, 0, 1, 0, 1, 0, 1],
    }
)
X = df.drop(columns="bought")
y = df["bought"]

numeric_features = ["age", "income"]
categorical_features = ["city"]

numeric_pipe = Pipeline([
    ("impute", SimpleImputer(strategy="median")),
    ("scale", StandardScaler()),
])
categorical_pipe = Pipeline([
    ("impute", SimpleImputer(strategy="constant", fill_value="Unknown")),
    ("onehot", OneHotEncoder(handle_unknown="ignore")),
])

preprocess = ColumnTransformer([
    ("num", numeric_pipe, numeric_features),
    ("cat", categorical_pipe, categorical_features),
])

model = Pipeline([
    ("preprocess", preprocess),
    ("clf", LogisticRegression()),
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
model.fit(X_train, y_train)
print("test accuracy:", model.score(X_test, y_test))

# Cross-validation preserves leakage safety
scores = cross_val_score(model, X, y, cv=4)
print("CV scores:", scores)

# Inspect transformed features
transformed = model.named_steps["preprocess"].transform(X_train)
print("transformed shape:", transformed.shape)
