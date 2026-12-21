# Lesson 03 — Pandas DataFrames

## Why it matters

Real ML work starts with tabular data: CSV exports, logs, database tables. Pandas gives you a practical way to load, inspect, filter, join, and summarize that data before modeling.

## Prerequisites

- [Lesson 01 — NumPy Fundamentals](01_numpy_fundamentals.md)

## Key terms

- **pandas**: A Python library for data manipulation and analysis, built on NumPy.
- **Series**: A 1D labeled array in pandas (like a column).
- **DataFrame**: A 2D labeled table with rows and columns.
- **Index**: Labels for rows (can be numbers or other identifiers).
- **Column**: A named field in a DataFrame (a Series).
- **`loc`**: Label-based row/column selection.
- **`iloc`**: Integer-position-based selection.
- **GroupBy**: An operation that splits data into groups, applies a function, and combines results.
- **Join/Merge**: Combining tables based on keys.
- **Missing value (`NaN`)**: A marker for absent data.

## Intuition

A DataFrame is like a spreadsheet or SQL table in Python. NumPy gives you fast arrays; pandas adds labels, mixed column types, and data-wrangling tools.

```text
DataFrame (table)
+----+---------+-----+-------+
| id | name    | age | score |
+----+---------+-----+-------+
| 1  | Amina   | 23  | 88    |
| 2  | Bilal   | 21  | 92    |
+----+---------+-----+-------+
        ^ column (Series)
```

## Formal explanation

### Core structures
- `Series`: values + index + dtype
- `DataFrame`: collection of Series aligned by index

### Selection
- `df["col"]` selects a column (Series)
- `df[["a","b"]]` selects multiple columns (DataFrame)
- `df.loc[row_label, col_label]` label-based
- `df.iloc[row_pos, col_pos]` position-based

### GroupBy model
`groupby` follows **split-apply-combine**:
1. Split rows by key(s)
2. Apply aggregation (mean, sum, count, etc.)
3. Combine into result table

### Merge
`pd.merge(left, right, on="key", how="inner")` is similar to SQL JOIN.
`how` can be `inner`, `left`, `right`, `outer`.

## Worked example

Scores table:

| student | subject | score |
|---|---|---:|
| A | math | 80 |
| A | eng | 90 |
| B | math | 70 |
| B | eng | 85 |

Group by `student`, mean score:
- A: (80+90)/2 = 85
- B: (70+85)/2 = 77.5

Filter rows where `score >= 85` gives A/eng and B/eng.

## Code example

Run: `python modules/01_python_for_ai/notebooks/03_pandas_basics.py`

```python
import pandas as pd

# Create a DataFrame
df = pd.DataFrame({
    "student": ["Amina", "Bilal", "Chitra", "Diego", "Amina"],
    "subject": ["math", "math", "math", "math", "eng"],
    "score": [88, 92, 79, 85, 91],
    "hours_studied": [4, 6, 3, 5, 5],
})
print(df)
print("\nDtypes:\n", df.dtypes)

# Select columns
print("\nScores column:\n", df["score"])

# Filter rows
high = df[df["score"] >= 85]
print("\nScore >= 85:\n", high)

# Add a column
df["passed"] = df["score"] >= 80
print("\nWith passed column:\n", df)

# GroupBy: average score per student
avg_by_student = df.groupby("student")["score"].mean().reset_index()
print("\nAverage by student:\n", avg_by_student)

# Multiple aggregations
summary = df.groupby("subject").agg(
    avg_score=("score", "mean"),
    max_score=("score", "max"),
    count=("score", "count"),
).reset_index()
print("\nSubject summary:\n", summary)

# Merge example (like SQL join)
students = pd.DataFrame({
    "student": ["Amina", "Bilal", "Chitra", "Diego"],
    "city": ["Lahore", "Karachi", "Delhi", "Doha"],
})
merged = pd.merge(df, students, on="student", how="left")
print("\nMerged with city:\n", merged.head())

# Read/write CSV (local)
out_path = "/tmp/scores.csv"
df.to_csv(out_path, index=False)
loaded = pd.read_csv(out_path)
print("\nLoaded CSV shape:", loaded.shape)
```

## Common mistakes and pitfalls

- **Confusing `loc` and `iloc`**: `loc` uses labels, `iloc` uses integer positions.
- **Chained assignment**: `df[df["x"]>0]["y"]=1` can behave unexpectedly. Use `.loc[...] = ...`.
- **Ignoring dtypes**: numbers stored as strings break math.
- **Assuming groupby preserves order in all contexts**: be explicit when order matters.
- **Silent missing values after merge**: check merge `how` and row counts.

## Practice

See [exercises/01_exercises.md](../exercises/01_exercises.md) — Lesson 3.

- 🟢 Load/create a DataFrame and filter rows by a condition.
- 🟡 Compute group-wise mean and count with `groupby`.
- 🔴 Merge two tables and detect rows that didn't match.

## Recap

- DataFrame = labeled table; Series = labeled column.
- Use `loc`/`iloc` for clear selection.
- `groupby` summarizes data with split-apply-combine.
- Merges are like SQL joins; always validate results.

### Self-check questions

1. What is the difference between a Series and a DataFrame?
2. When would you use `iloc` instead of `loc`?
3. What does `how="left"` mean in a merge?

## Further reading

- pandas getting started: https://pandas.pydata.org/docs/getting_started/index.html
- pandas indexing: https://pandas.pydata.org/docs/user_guide/indexing.html
- pandas groupby: https://pandas.pydata.org/docs/user_guide/groupby.html
