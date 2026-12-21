"""Visualization demo (saves plots to outputs/)."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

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
val_loss = np.array([1.0, 0.85, 0.74, 0.66, 0.61, 0.59, 0.58, 0.59, 0.61, 0.64])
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
