# Lesson 05 — Exploratory Data Analysis (EDA)

## Why it matters

Before training a model, you need to understand the data. EDA helps you discover patterns, data quality issues, bias, and feature relationships. Good EDA prevents wasted modeling effort and bad assumptions.

## Prerequisites

- [Lesson 03 — Pandas DataFrames](03_pandas_dataframes.md)
- [Lesson 04 — Data Cleaning](04_data_cleaning.md)

## Key terms

- **EDA (Exploratory Data Analysis)**: The process of summarizing and visualizing data to understand it before formal modeling.
- **Distribution**: How values of a variable are spread (e.g., normal, skewed, bimodal).
- **Summary statistics**: Numbers that describe data (mean, median, std, min/max, quartiles).
- **Outlier**: An unusually extreme value.
- **Correlation**: A measure of how two variables move together.
- **Correlation matrix**: A table of pairwise correlations between numeric columns.
- **Target variable**: The value you want to predict (label).
- **Feature**: An input variable used to make predictions.
- **Class imbalance**: When one class appears much more often than others.

## Intuition

EDA is like reading the map before a road trip. You check where roads are broken, where traffic is heavy, and which route makes sense. Modeling without EDA is driving blind.

Questions EDA answers:
- How many rows/columns? What do they mean?
- Are there missing values or strange ranges?
- What does each feature look like?
- Are features related to each other or the target?

## Formal explanation

### Common EDA steps
1. **Structure**: `shape`, columns, dtypes.
2. **Quality**: missing values, duplicates, invalid ranges.
3. **Univariate analysis**: inspect one variable at a time (histogram, value counts).
4. **Bivariate/multivariate analysis**: relationships (scatter plots, group means, correlation).
5. **Target analysis**: class balance or target distribution.
6. **Notes & hypotheses**: record observations and next actions.

### Useful statistics
- **Mean**: average, sensitive to outliers.
- **Median**: middle value, robust to outliers.
- **Standard deviation (std)**: spread around the mean.
- **Quartiles**: values splitting data into 25% chunks (Q1, median, Q3).

### Correlation (Pearson)
Pearson correlation $r$ ranges from -1 to 1:
- $r \approx 1$: strong positive linear relationship
- $r \approx -1$: strong negative linear relationship
- $r \approx 0$: little/no linear relationship

Important: **correlation is not causation**.

## Worked example

Suppose house prices (in $1000s): `[100, 120, 130, 150, 500]`
- Mean = 200
- Median = 130

The mean is pulled up by 500. Median better represents a "typical" house here. This tells you the distribution is skewed and you should visualize it.

If `house_size` and `price` have correlation 0.92, they move together strongly. That does not prove size alone causes price.

## Code example

Run: `python modules/01_python_for_ai/notebooks/05_eda.py`

```python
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
print("\nAverage fare by class:\n", df.groupby("class")["fare"].mean())

# 6) Correlation (numeric columns)
corr = df.select_dtypes(include="number").corr(numeric_only=True)
print("\nCorrelation with survived:\n", corr["survived"].sort_values(ascending=False))

# 7) Simple observations (print-style EDA notes)
print("\nObservations:")
print("- Dataset has missing values (especially deck/age).")
print("- Survival rate differs by sex and class (worth visualizing).")
print("- Fare distribution is likely skewed (check histogram).")
```

## Common mistakes and pitfalls

- **Skipping EDA and jumping to modeling**: leads to garbage-in, garbage-out.
- **Trusting mean only**: always check median and distribution.
- **Confusing correlation with causation**: correlated features may share a hidden cause.
- **Ignoring target leakage**: a feature that encodes the answer after the fact makes models look unrealistically good.
- **Not segmenting**: aggregate metrics can hide subgroup issues (Simpson's paradox).

## Practice

See [exercises/01_exercises.md](../exercises/01_exercises.md) — Lesson 5.

- 🟢 Compute summary stats and missing-value counts for a dataset.
- 🟡 Compare survival/rates across two groups using `groupby`.
- 🔴 Write 5 EDA observations and 3 follow-up questions/hypotheses.

## Recap

- EDA builds understanding of data quality, structure, and relationships.
- Use both statistics and visualizations.
- Check distributions, missingness, and target balance early.
- Correlation is useful but not causal.

### Self-check questions

1. Why can median be more informative than mean?
2. What does class imbalance mean?
3. Why is correlation not causation?

## Further reading

- pandas descriptive stats: https://pandas.pydata.org/docs/user_guide/basics.html#descriptive-statistics
- seaborn tutorial: https://seaborn.pydata.org/tutorial.html
- Jake VanderPlas, *Python Data Science Handbook* (EDA chapters): https://jakevdp.github.io/PythonDataScienceHandbook/
