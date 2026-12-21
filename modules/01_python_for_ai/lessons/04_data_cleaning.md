# Lesson 04 — Data Cleaning

## Why it matters

Most ML problems are data problems. Missing values, wrong types, duplicates, and outliers can silently break models or produce misleading results. Cleaning is not "busy work" — it determines model quality.

## Prerequisites

- [Lesson 03 — Pandas DataFrames](03_pandas_dataframes.md)

## Key terms

- **Data cleaning**: The process of fixing or handling missing, inconsistent, duplicated, or invalid data.
- **Missing value**: An absent value (often represented as `NaN` in pandas).
- **Imputation**: Filling missing values with a substitute (mean, median, constant, etc.).
- **Outlier**: A value that is unusually far from most other values.
- **Duplicate**: A repeated row/record that should not appear multiple times.
- **Data type (dtype)**: The kind of value stored (integer, float, string, datetime, category).
- **Data leakage**: Accidentally using information from validation/test data during training/preprocessing decisions. (You will see this more in Module 3.)
- **Pipeline**: A repeatable sequence of processing steps.

## Intuition

Training on dirty data is like cooking with spoiled ingredients: the recipe can be perfect and the result still bad.

Common issues:
```text
missing:   age = NaN
wrong type:"42" (string) instead of 42 (number)
duplicate: same customer row inserted twice
outlier:   age = 420 (typo)
```

## Formal explanation

### Typical cleaning workflow
1. **Inspect**: shapes, dtypes, missing counts, unique values.
2. **Fix types**: parse dates/numbers/categories.
3. **Handle missing values**: drop or impute.
4. **Handle duplicates**: identify and remove/deduplicate.
5. **Handle outliers/invalid values**: cap, remove, or correct based on domain rules.
6. **Validate**: re-check constraints.

### Missing value strategies
- **Drop rows/cols**: simple, but can lose data.
- **Mean/median imputation**: common for numeric features (median is robust to outliers).
- **Mode/constant**: common for categorical features.
- **Domain-specific**: e.g., missing "last_login" may mean "never logged in".

### Outlier detection (simple)
Z-score (for roughly normal data):
$$
z = \frac{x - \mu}{\sigma}
$$
Values with large $|z|$ (e.g., > 3) may be outliers.

IQR rule:
- $IQR = Q3 - Q1$
- outlier if $x < Q1 - 1.5*IQR$ or $x > Q3 + 1.5*IQR$

## Worked example

Dataset: `[10, 11, 10, 9, 100]`

- Mean = $(10+11+10+9+100)/5 = 28$
- Median = 10

The value `100` pulls the mean up a lot. If it's a typo or rare error, median-based imputation/robust stats are safer.

For missing ages `[20, NaN, 24]`, median imputation gives `NaN -> 22` (median of 20,24 is 22).

## Code example

Run: `python modules/01_python_for_ai/notebooks/04_data_cleaning.py`

```python
import numpy as np
import pandas as pd

# Sample messy dataset
df = pd.DataFrame({
    "user_id": [1, 2, 3, 4, 5, 5],
    "age": [25, np.nan, 31, 420, 29, 29],         # missing + outlier + duplicate row
    "city": ["Lahore", "Karachi", "Lahore", None, "Karachi", "Karachi"],
    "signup_days": ["10", "20", "15", "7", "12", "12"],  # wrong type (strings)
})
print("Original:\n", df)

# 1) Inspect
print("\nShape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nDtypes:\n", df.dtypes)

# 2) Fix types
df["signup_days"] = pd.to_numeric(df["signup_days"], errors="coerce")
print("\nAfter type fix:\n", df.dtypes)

# 3) Remove duplicates
df = df.drop_duplicates()
print("\nAfter drop_duplicates:\n", df)

# 4) Handle invalid/outlier values with domain rule
# Ages for this app should be between 13 and 100
df.loc[(df["age"] < 13) | (df["age"] > 100), "age"] = np.nan
print("\nAfter invalid age -> NaN:\n", df)

# 5) Impute missing values
age_median = df["age"].median()
df["age"] = df["age"].fillna(age_median)
df["city"] = df["city"].fillna("Unknown")

print("\nAge median used:", age_median)
print("\nCleaned:\n", df)

# 6) Simple IQR outlier check (example on signup_days)
q1 = df["signup_days"].quantile(0.25)
q3 = df["signup_days"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
print(f"\nIQR bounds for signup_days: [{lower}, {upper}]")

# 7) Validate
assert df["age"].isna().sum() == 0
assert df["city"].isna().sum() == 0
assert df["signup_days"].dtype != object
print("\nValidation checks passed.")
```

## Common mistakes and pitfalls

- **Imputing before train/test split**: causes data leakage. (In real ML, compute imputation stats on training data only — Module 3.)
- **Dropping too much data**: removing rows with any missing value can erase useful information.
- **Blind outlier removal**: some "outliers" are real (fraud, rare events). Use domain knowledge.
- **Fixing symptoms, not causes**: a bad data pipeline may keep generating bad data.
- **Not validating after cleaning**: always re-check nulls, ranges, and dtypes.

## Practice

See [exercises/01_exercises.md](../exercises/01_exercises.md) — Lesson 4.

- 🟢 Find and count missing values in a DataFrame.
- 🟡 Clean a messy column: convert type, fill missing, remove duplicates.
- 🔴 Write a small `clean_data(df)` function that applies a reproducible cleaning pipeline.

## Recap

- Data cleaning is essential for trustworthy ML.
- Inspect first, then fix types, missing values, duplicates, and outliers.
- Use domain rules (e.g., valid age ranges) whenever possible.
- Validate cleaned data with assertions/checks.

### Self-check questions

1. When is median imputation preferable to mean imputation?
2. Why can outlier removal be dangerous?
3. What is data leakage in preprocessing?

## Further reading

- pandas missing data: https://pandas.pydata.org/docs/user_guide/missing_data.html
- scikit-learn imputation (preview for Module 3): https://scikit-learn.org/stable/modules/impute.html
- "Tidy Data" (Hadley Wickham): https://vita.had.co.nz/papers/tidy-data.pdf
