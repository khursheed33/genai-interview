# Lesson 08 — Features & Pipelines

## Why it matters

Models are only as good as the features and preprocessing around them. Pipelines make preprocessing reproducible, prevent leakage, and make deployment safer.

## Prerequisites

- [Lesson 01 — ML Landscape](01_ml_landscape.md)
- [Module 1: Data Cleaning](../../01_python_for_ai/lessons/04_data_cleaning.md)

## Key terms

- **Feature engineering**: Creating useful inputs from raw data.
- **Scaling**: Transforming numeric features to comparable ranges (standardization/min-max).
- **Standardization**: Transforming feature to mean 0, std 1.
- **Encoding**: Converting categorical values to numeric representation.
- **One-hot encoding**: Representing a category as a vector with one 1 and rest 0.
- **Pipeline**: A scikit-learn object chaining preprocessing steps and a model.
- **ColumnTransformer**: Applies different preprocessing to different columns.
- **Fit vs transform**: `fit` learns parameters (e.g., mean); `transform` applies them.
- **Leakage**: Learning preprocessing parameters from data outside the training fold.

## Intuition

A pipeline is an assembly line: raw data goes in, each station transforms it, and a model outputs predictions. During training, stations learn from training data only. At inference, they apply what they learned.

```text
raw -> [impute] -> [scale/encode] -> [model] -> prediction
```

## Formal explanation

### Standardization
$$
x'_j = \frac{x_j - \mu_j}{\sigma_j}
$$
$\mu_j,\sigma_j$ are computed on training data only.

### One-hot encoding
Category `red` among `{red,green,blue}` becomes `[1,0,0]`.

### Why pipelines matter
- Cross-validation calls `fit` on each training fold, so preprocessing is learned correctly.
- Deployment serializes preprocessing + model together.
- Less ad hoc code.

## Worked example

Dataset with columns `age` (numeric) and `city` (categorical).
- `ColumnTransformer` applies `StandardScaler()` to `age` and `OneHotEncoder()` to `city`.
- If mean age from full data were used before splitting, test data leaks into training.

## Code example

Run: `python modules/03_classical_ml/notebooks/08_pipelines.py`

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score

# Small mixed-type dataset
df = pd.DataFrame({
    "age": [22, 35, np.nan, 41, 28, 33, 25, 39],
    "city": ["Lahore", "Karachi", "Lahore", "Delhi", None, "Karachi", "Delhi", "Lahore"],
    "income": [40000, 60000, 55000, 70000, 45000, 65000, 50000, 72000],
    "bought": [0, 1, 0, 1, 0, 1, 0, 1],
})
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
```

## Common mistakes and pitfalls

- **Fitting scaler/encoder outside CV**: leakage.
- **Forgetting `handle_unknown="ignore"`**: new categories break deployment.
- **Including ID columns as features**: memorization/no signal.
- **One-hot encoding high-cardinality columns**: huge sparse matrices; consider target/other encoding carefully.
- **Applying scaling to tree models**: usually unnecessary.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 8.

- 🟢 Build a pipeline with imputer + scaler + model on numeric data.
- 🟡 Use `ColumnTransformer` with numeric and categorical columns.
- 🔴 Show leakage by fitting a scaler on full data and comparing CV score to proper pipeline.

## Recap

- Pipelines chain preprocessing and models.
- Fit preprocessing only on training folds.
- ColumnTransformer handles mixed feature types.
- Pipelines make deployment and CV cleaner.

### Self-check questions

1. Why is fit/transform separation important?
2. What does `handle_unknown="ignore"` do?
3. When is scaling unnecessary?

## Further reading

- scikit-learn pipelines: https://scikit-learn.org/stable/modules/compose.html#pipeline
- ColumnTransformer: https://scikit-learn.org/stable/modules/compose.html#columntransformer-for-heterogeneous-data
