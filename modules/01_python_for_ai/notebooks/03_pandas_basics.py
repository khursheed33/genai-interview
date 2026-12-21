"""Pandas basics demo."""

import pandas as pd

# Create a DataFrame
df = pd.DataFrame(
    {
        "student": ["Amina", "Bilal", "Chitra", "Diego", "Amina"],
        "subject": ["math", "math", "math", "math", "eng"],
        "score": [88, 92, 79, 85, 91],
        "hours_studied": [4, 6, 3, 5, 5],
    }
)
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
summary = (
    df.groupby("subject")
    .agg(
        avg_score=("score", "mean"),
        max_score=("score", "max"),
        count=("score", "count"),
    )
    .reset_index()
)
print("\nSubject summary:\n", summary)

# Merge example (like SQL join)
students = pd.DataFrame(
    {
        "student": ["Amina", "Bilal", "Chitra", "Diego"],
        "city": ["Lahore", "Karachi", "Delhi", "Doha"],
    }
)
merged = pd.merge(df, students, on="student", how="left")
print("\nMerged with city:\n", merged.head())

# Read/write CSV (local)
out_path = "/tmp/scores.csv"
df.to_csv(out_path, index=False)
loaded = pd.read_csv(out_path)
print("\nLoaded CSV shape:", loaded.shape)
