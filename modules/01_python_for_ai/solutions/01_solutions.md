# Module 1 Solutions — Python for AI

Reference solutions. Your numbers may vary slightly when randomness is involved.

## Lesson 1 — NumPy Fundamentals

### Easy: Shapes and means
```python
import numpy as np

a = np.arange(1, 13).reshape(3, 4)  # 1..12
print(a)
print("shape:", a.shape)
print("dtype:", a.dtype)
print("row means (axis=1):", a.mean(axis=1))
print("col means (axis=0):", a.mean(axis=0))
```

Expected:
- shape `(3,4)`, dtype `int64` (or platform int)
- row means `[2.5 6.5 10.5]`
- col means `[5. 6. 7. 8.]`

### Medium: Broadcasting normalization
```python
import numpy as np
rng = np.random.default_rng(42)
x = rng.normal(size=(4, 3))

col_mean = x.mean(axis=0)          # shape (3,)
col_std = x.std(axis=0)            # shape (3,)
x_norm = (x - col_mean) / col_std  # broadcasting (4,3) - (3,)

print("col means:", x_norm.mean(axis=0))
print("col stds:", x_norm.std(axis=0))
```
The column means should be very close to 0 and stds close to 1.

### Hard: Shape reasoning
```python
import numpy as np
m = np.zeros((3, 3))

a = np.array([1, 2, 3])      # (3,) - 1D
b = np.array([[1], [2], [3]])# (3,1) - column vector
c = np.array([[1, 2, 3]])    # (1,3) - row vector

print((m + a).shape)  # (3,3) - a broadcasts across rows
print((m + b).shape)  # (3,3) - b broadcasts across columns
print((m + c).shape)  # (3,3) - c broadcasts across rows

print(m + b)
# [[1,1,1],[2,2,2],[3,3,3]]
```
Explanation: `(3,)` behaves like a row in this broadcast context and aligns to the last axis. `(3,1)` explicitly broadcasts down rows; `(1,3)` broadcasts across columns. Being explicit avoids bugs in linear algebra.

## Lesson 2 — Vectorization & Performance

### Easy: Remove a loop
```python
import numpy as np

x = np.arange(10, dtype=float)

# loop
y_loop = np.empty_like(x)
for i in range(len(x)):
    y_loop[i] = x[i]**2 + 2*x[i] + 1

# vectorized
y_vec = x**2 + 2*x + 1

print(np.allclose(y_loop, y_vec))  # True
```

### Medium: Stable softmax
```python
import numpy as np

def softmax(z):
    z = np.asarray(z, dtype=float)
    z_shift = z - np.max(z)
    ez = np.exp(z_shift)
    return ez / ez.sum()

print(softmax([1, 2, 3]))
print(softmax([1000, 1001, 1002]))
# both: [0.09003057 0.24472847 0.66524096]
```

### Hard: Timing
```python
import time, numpy as np

def bench(n):
    x = np.random.rand(n)
    # loop
    start = time.perf_counter()
    out = np.empty_like(x)
    for i in range(n):
        out[i] = x[i]**2 + 2*x[i] + 1
    loop_t = time.perf_counter() - start
    # vectorized
    start = time.perf_counter()
    _ = x**2 + 2*x + 1
    vec_t = time.perf_counter() - start
    return loop_t, vec_t

for n in [10_000, 100_000, 1_000_000]:
    lt, vt = bench(n)
    print(n, "loop", lt, "vec", vt, "speedup", lt/vt)
```
You should see large speedups (often 10x–100x+ depending on machine and size).

## Lesson 3 — Pandas DataFrames

### Easy: Filter and select
```python
import pandas as pd

df = pd.DataFrame({
    "name": ["Amina", "Bilal", "Chitra", "Diego", "Eve"],
    "subject": ["math", "eng", "math", "eng", "math"],
    "score": [88, 72, 95, 80, 67],
})
print(df[df["score"] >= 80])
```

### Medium: GroupBy summary
```python
summary = df.groupby("name")["score"].agg(avg_score="mean", count="count").reset_index()
print(summary)
```

### Hard: Merge and validate
```python
import pandas as pd

left = pd.DataFrame({"id":[1,2,3], "score":[90,80,70]})
right = pd.DataFrame({"id":[2,3,4], "city":["Karachi","Delhi","Doha"]})

merged = pd.merge(left, right, on="id", how="outer", indicator=True)
print(merged)
print("unmatched:\n", merged[merged["_merge"] != "both"])
```
Rows with `_merge == left_only` or `right_only` didn't match.

## Lesson 4 — Data Cleaning

### Easy: Missing values
```python
import numpy as np, pandas as pd
df = pd.DataFrame({"a":[1,np.nan,3], "b":[np.nan, "x", "y"]})
print(df.isna().sum())
print("total missing:", int(df.isna().sum().sum()))
```

### Medium: Clean a messy column
```python
import numpy as np, pandas as pd
s = pd.Series(["10", "20", "?", None, "30"])
clean = pd.to_numeric(s.replace("?", np.nan), errors="coerce")
clean = clean.fillna(clean.median())
print(clean)
```

### Hard: Cleaning function
```python
import numpy as np, pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out = out.drop_duplicates()

    if "signup_days" in out.columns:
        out["signup_days"] = pd.to_numeric(out["signup_days"], errors="coerce")

    if "age" in out.columns:
        out.loc[(out["age"] < 13) | (out["age"] > 100), "age"] = np.nan

    # numeric imputation
    num_cols = out.select_dtypes(include="number").columns
    for col in num_cols:
        out[col] = out[col].fillna(out[col].median())

    # categorical/object imputation
    other_cols = out.columns.difference(num_cols)
    for col in other_cols:
        out[col] = out[col].fillna("Unknown")
    return out

# quick test
df = pd.DataFrame({
    "user_id":[1,2,2],
    "age":[25,420,np.nan],
    "city":["Lahore", None, None],
    "signup_days":["10","12","12"]
})
print(clean_data(df))
```

## Lesson 5 — EDA

### Easy: Summary stats
```python
import seaborn as sns
df = sns.load_dataset("titanic")
print(df.shape)
print(df.isna().sum().sort_values(ascending=False).head())
print(df[["age","fare","survived"]].describe())
```

### Medium: Group comparison
```python
print(df.groupby("sex")["survived"].mean())
print(df.groupby("pclass")["survived"].mean())
```
Typical result: females have much higher survival rate than males; 1st class higher than 3rd.

### Hard: EDA notes (example)
Observations:
1. `deck` has many missing values; `age` has moderate missingness.
2. Overall survival rate is ~38%.
3. Female survival rate is much higher than male.
4. Higher passenger class (1st) correlates with higher survival.
5. Fare is right-skewed with extreme high values.

Follow-up questions:
1. Is the sex/class effect confounded by age or fare?
2. Should `deck` be dropped or transformed into "known/unknown"?
3. How should missing ages be imputed without leaking test data?

## Lesson 6 — Visualization

### Easy: Histogram
```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
x = rng.normal(0, 1, 500)
fig, ax = plt.subplots()
ax.hist(x, bins=20)
ax.set_title("Normal Distribution")
ax.set_xlabel("Value")
ax.set_ylabel("Count")
fig.tight_layout()
fig.savefig("hist.png", dpi=150)
```

### Medium: Scatter plot
```python
import numpy as np, matplotlib.pyplot as plt
rng = np.random.default_rng(0)
hours = rng.uniform(0,10,50)
score = 40 + 5*hours + rng.normal(0,4,50)
fig, ax = plt.subplots()
ax.scatter(hours, score)
ax.set_title("Hours vs Score")
ax.set_xlabel("Hours")
ax.set_ylabel("Score")
fig.savefig("scatter.png", dpi=150)
```

### Hard: Diagnostic plot
```python
import matplotlib.pyplot as plt
epochs = range(1, 11)
train = [1.0,.8,.65,.55,.48,.42,.38,.35,.33,.31]
val =   [1.0,.85,.72,.64,.60,.59,.60,.62,.65,.69]
fig, ax = plt.subplots()
ax.plot(epochs, train, label="train")
ax.plot(epochs, val, label="val")
ax.set_xlabel("Epoch")
ax.set_ylabel("Loss")
ax.set_title("Loss Curve")
ax.legend()
fig.savefig("loss.png", dpi=150)
```
Observations: training loss keeps decreasing; validation loss bottoms around epoch 5-6 then rises, which suggests overfitting after that point.

## Checkpoint Mini-project (reference outline)

```python
# notebooks/checkpoint_eda.py (reference)
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).parent / "outputs"
out.mkdir(exist_ok=True)

df = sns.load_dataset("titanic").copy()
print(df.shape)
print(df.isna().sum())

# clean
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df = df.drop_duplicates()

# summaries
print(df.describe(numeric_only=True))
print(df.groupby("sex")["survived"].mean())
print(df.groupby("pclass")["survived"].mean())
print(df.groupby("sex")["age"].mean())
print(df["survived"].value_counts(normalize=True))

# plots
fig, ax = plt.subplots(); ax.hist(df["age"], bins=20); ax.set_title("Age Distribution"); ax.set_xlabel("Age"); ax.set_ylabel("Count"); fig.savefig(out/"cp_age_hist.png"); plt.close(fig)
fig, ax = plt.subplots(); df.groupby("pclass")["survived"].mean().plot(kind="bar", ax=ax); ax.set_title("Survival by Class"); ax.set_ylabel("Rate"); fig.savefig(out/"cp_survival_class.png"); plt.close(fig)
fig, ax = plt.subplots(); ax.scatter(df["age"], df["fare"], alpha=0.4); ax.set_title("Age vs Fare"); ax.set_xlabel("Age"); ax.set_ylabel("Fare"); fig.savefig(out/"cp_age_fare.png"); plt.close(fig)

print("Saved plots to", out)
```

Report should mention: dataset size/columns, missingness, cleaning choices, key patterns (sex/class effects, fare skew), risks (missing data, bias/historical context), and next step (build a baseline classifier with proper train/test split).
