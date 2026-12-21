"""EDA demo using seaborn's built-in titanic dataset."""

import pandas as pd
import seaborn as sns

# Load a small built-in dataset (no download needed)
df = sns.load_dataset("titanic")

# 1) Structure
print("Shape:", df.shape)
print("\nColumns:", list(df.columns))
print("\nDtypes:\n", df.dtypes.head())

# 2) Missing values
print("\nMissing values (top 10):\n", df.isna().sum().sort_values(ascending=False).head(10))

# 3) Summary statistics
print("\nNumeric summary:\n", df[["age", "fare", "survived"]].describe())

# 4) Target/class balance
print("\nSurvived value counts:\n", df["survived"].value_counts())
print("\nSurvival rate:", df["survived"].mean().round(3))

# 5) Grouped analysis
print("\nSurvival rate by sex:\n", df.groupby("sex")["survived"].mean())
print("\nAverage fare by class:\n", df.groupby("class", observed=True)["fare"].mean())

# 6) Correlation (numeric columns)
corr = df.select_dtypes(include="number").corr(numeric_only=True)
print("\nCorrelation with survived:\n", corr["survived"].sort_values(ascending=False))

# 7) Simple observations (print-style EDA notes)
print("\nObservations:")
print("- Dataset has missing values (especially deck/age).")
print("- Survival rate differs by sex and class (worth visualizing).")
print("- Fare distribution is likely skewed (check histogram).")
