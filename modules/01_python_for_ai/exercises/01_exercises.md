# Module 1 Exercises — Python for AI

Do these after the corresponding lessons. Try before looking at solutions.

## Lesson 1 — NumPy Fundamentals

### 🟢 Easy: Shapes and means
Create a NumPy array with shape `(3, 4)` containing numbers 1–12. Print its shape, dtype, row means, and column means.

### 🟡 Medium: Broadcasting normalization
Given a `(4, 3)` matrix of random numbers, normalize each column using:
`(x - column_mean) / column_std`. Print the resulting column means and stds.

### 🔴 Hard: Shape reasoning
Explain (with a small code example) the difference between shape `(3,)`, `(3, 1)`, and `(1, 3)` when adding to a `(3, 3)` matrix.

## Lesson 2 — Vectorization & Performance

### 🟢 Easy: Remove a loop
Write a loop version and a vectorized version that computes `y = x**2 + 2*x + 1` for an array `x`. Verify they produce the same result.

### 🟡 Medium: Stable softmax
Implement `softmax(z)` using the stable formula. Test it on `[1, 2, 3]` and `[1000, 1001, 1002]`.

### 🔴 Hard: Timing
Time loop vs vectorized computation for `n = 10_000`, `100_000`, and `1_000_000` (or as your machine allows). Report the speedup.

## Lesson 3 — Pandas DataFrames

### 🟢 Easy: Filter and select
Create a DataFrame of at least 5 rows with columns `name`, `subject`, `score`. Select rows where score >= 80.

### 🟡 Medium: GroupBy summary
Using a DataFrame with repeated students/subjects, compute per-student average score and count of records.

### 🔴 Hard: Merge and validate
Merge two DataFrames on a key. Identify which rows did not match (hint: `how="outer"` with indicator, or compare keys).

## Lesson 4 — Data Cleaning

### 🟢 Easy: Missing values
Create a DataFrame with some `NaN` values. Print missing counts per column and total missing values.

### 🟡 Medium: Clean a messy column
Given a column with values like `"10"`, `"20"`, `"?"`, `None`, convert to numeric, handle invalid values, and fill missing with median.

### 🔴 Hard: Cleaning function
Write `clean_data(df)` that:
- removes duplicate rows
- converts `signup_days` to numeric
- replaces invalid ages (<13 or >100) with NaN
- imputes numeric NaNs with median and categorical NaNs with `"Unknown"`
Return the cleaned DataFrame.

## Lesson 5 — Exploratory Data Analysis

### 🟢 Easy: Summary stats
Load `seaborn.load_dataset("titanic")` and report shape, missing values, and `describe()` for `age`, `fare`, `survived`.

### 🟡 Medium: Group comparison
Compute survival rate by `sex` and by `pclass`. Which group had highest survival rate?

### 🔴 Hard: EDA notes
Write 5 observations from the Titanic dataset and 3 follow-up questions/hypotheses you would test.

## Lesson 6 — Visualization with Matplotlib

### 🟢 Easy: Histogram
Plot a histogram of 500 random normal values. Add title and axis labels.

### 🟡 Medium: Scatter plot
Create a scatter plot of two related variables (e.g., hours studied vs score). Add labels and title.

### 🔴 Hard: Diagnostic plot
Plot train loss and validation loss on the same chart. Label axes and add legend. Write 2 observations about overfitting/underfitting.

## Module 1 Checkpoint (Mini-project)

**EDA mini-project (1–2 hours):**
1. Load a dataset (suggestion: `titanic` from seaborn, or `california_housing` from scikit-learn converted to DataFrame).
2. Inspect shape, dtypes, missing values.
3. Clean at least 2 issues (missing values, types, duplicates, or invalid values).
4. Compute 5 summary statistics/grouped summaries.
5. Create 3 plots (histogram, scatter/bar, and one diagnostic/comparison plot).
6. Write a short report (markdown or notebook markdown cell) with: dataset description, 5 observations, 2 risks/issues, 1 next modeling step.

Save your work under `modules/01_python_for_ai/notebooks/` or your own notes folder.

Solutions: see [../solutions/01_solutions.md](../solutions/01_solutions.md).
