# Lesson 06 — Visualization with Matplotlib

## Why it matters

Plots make patterns and problems visible: skewed distributions, outliers, class imbalance, training curves, and model errors. In ML, visualization is a debugging and communication tool.

## Prerequisites

- [Lesson 01 — NumPy Fundamentals](01_numpy_fundamentals.md)
- [Lesson 05 — Exploratory Data Analysis](05_exploratory_data_analysis.md)

## Key terms

- **Matplotlib**: A core Python plotting library.
- **Figure**: The overall canvas/container for plots.
- **Axes**: A single plot area inside a figure (where data is drawn).
- **Histogram**: A plot showing the distribution of numeric values using bins.
- **Scatter plot**: A plot of points showing relationship between two numeric variables.
- **Line plot**: A plot connecting points, often used for trends over time/epochs.
- **Bar chart**: A plot comparing values across categories.
- **Label/Legend/Title**: Text that explains what the plot shows.
- **Diagnostic plot**: A plot used to understand data or model behavior (e.g., loss curve).

## Intuition

A table of 10,000 rows is hard to understand. A good plot compresses structure into something your brain can spot quickly.

```text
Raw numbers -> plot -> pattern ("oh, it's skewed" / "oh, there's an outlier")
```

## Formal explanation

### Matplotlib mental model
- `Figure`: whole image
- `Axes`: one chart (or subplot) inside the figure
- Artist objects: lines, bars, text, ticks, etc.

Use the object-oriented style for clarity:

```python
fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_title("...")
```

### Choosing plot types
- **Histogram**: distribution of one numeric variable
- **Scatter**: relationship between two numeric variables
- **Line**: trend/sequence (time, epochs)
- **Bar**: category comparison

### Good plot checklist
- title
- axis labels (with units when relevant)
- readable ticks
- legend if multiple series
- no misleading scales

## Worked example

You have model training loss values per epoch:
`[1.0, 0.8, 0.65, 0.55, 0.50]`

A line plot shows improvement over time. If validation loss starts rising while training loss falls, the plot reveals overfitting (Module 3/4 concept).

For numeric feature `age`, a histogram can show skew or impossible values (like age 420).

## Code example

Run: `python modules/01_python_for_ai/notebooks/06_visualization.py`  
This script saves plots to `modules/01_python_for_ai/notebooks/outputs/`.

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

out_dir = Path(__file__).parent / "outputs"
out_dir.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

# 1) Histogram (distribution)
ages = rng.normal(loc=30, scale=6, size=500)
fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(ages, bins=20, color="#4C78A8", edgecolor="white")
ax.set_title("Age Distribution")
ax.set_xlabel("Age (years)")
ax.set_ylabel("Count")
fig.tight_layout()
fig.savefig(out_dir / "hist_age.png", dpi=150)
plt.close(fig)

# 2) Scatter plot (relationship)
hours = rng.uniform(0, 10, size=80)
scores = 40 + 5 * hours + rng.normal(0, 5, size=80)
fig, ax = plt.subplots(figsize=(6, 4))
ax.scatter(hours, scores, alpha=0.7)
ax.set_title("Study Hours vs Score")
ax.set_xlabel("Hours studied")
ax.set_ylabel("Score")
fig.tight_layout()
fig.savefig(out_dir / "scatter_hours_score.png", dpi=150)
plt.close(fig)

# 3) Line plot (training diagnostics style)
epochs = np.arange(1, 11)
train_loss = np.array([1.0, 0.82, 0.7, 0.6, 0.53, 0.48, 0.44, 0.41, 0.39, 0.38])
val_loss =   np.array([1.0, 0.85, 0.74, 0.66, 0.61, 0.59, 0.58, 0.59, 0.61, 0.64])
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(epochs, train_loss, marker="o", label="train loss")
ax.plot(epochs, val_loss, marker="o", label="val loss")
ax.set_title("Training vs Validation Loss")
ax.set_xlabel("Epoch")
ax.set_ylabel("Loss")
ax.legend()
fig.tight_layout()
fig.savefig(out_dir / "line_loss_curve.png", dpi=150)
plt.close(fig)

print("Saved plots to:", out_dir)
```

## Common mistakes and pitfalls

- **No labels/title**: plot is meaningless to others (and future you).
- **Too much in one chart**: clutter hides insight.
- **Misleading axes**: truncated or inconsistent axes can distort interpretation.
- **Using 3D when 2D works**: often harder to read.
- **Not saving figures**: you lose reproducibility for reports.

## Practice

See [exercises/01_exercises.md](../exercises/01_exercises.md) — Lesson 6.

- 🟢 Create a histogram of random data with labels.
- 🟡 Create a scatter plot and add a title/axis labels.
- 🔴 Plot train vs validation loss on one chart and write 2 observations.

## Recap

- Matplotlib figures contain axes; axes contain plotted data.
- Choose plot type based on the question.
- Labels, titles, and legends are mandatory for clear communication.
- Visualizations are core tools for EDA and model diagnostics.

### Self-check questions

1. When would you use a histogram vs a scatter plot?
2. What is the difference between a figure and an axes?
3. Why is a loss curve useful during training?

## Further reading

- Matplotlib quick start: https://matplotlib.org/stable/users/explain/quick_start.html
- Matplotlib gallery: https://matplotlib.org/stable/gallery/index.html
- Fundamentals of Data Visualization (concepts): https://clauswilke.com/dataviz/
