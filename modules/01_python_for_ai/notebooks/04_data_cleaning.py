"""Data cleaning demo."""

import numpy as np
import pandas as pd

# Sample messy dataset
df = pd.DataFrame(
    {
        "user_id": [1, 2, 3, 4, 5, 5],
        "age": [25, np.nan, 31, 420, 29, 29],  # missing + outlier + duplicate row
        "city": ["Lahore", "Karachi", "Lahore", None, "Karachi", "Karachi"],
        "signup_days": ["10", "20", "15", "7", "12", "12"],  # wrong type (strings)
    }
)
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
