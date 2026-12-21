# Lesson 10 — Training Diagnostics

## Why it matters

Most deep-learning work is debugging training. Learning curves, sanity checks, and reproducibility practices tell you whether a model is learning, memorizing, or broken before you waste hours tuning the wrong thing.

## Prerequisites

- [Lesson 07 — PyTorch Fundamentals](07_pytorch_fundamentals.md)
- [Module 3: Evaluation](../../03_classical_ml/lessons/09_evaluation_and_validation.md)
- [Lesson 06 — Training Deep Networks](06_training_deep_networks.md)

## Key terms

- **Learning curve**: Plot of training/validation loss or metric over epochs or steps.
- **Training loss**: Loss on data used for updates.
- **Validation loss**: Loss on held-out data used to monitor generalization.
- **Overfitting**: Training loss keeps improving while validation loss worsens.
- **Underfitting**: Both training and validation loss stay high.
- **Sanity check**: Tiny experiment that should work if the pipeline is correct.
- **Overfit a small batch**: Deliberately train on a handful of samples until loss approaches zero.
- **Reproducibility**: Ability to get the same results from the same code, data, and seeds.
- **Seed**: Number that initializes random generators deterministically.
- **Learning rate too high**: Loss oscillates, explodes, or becomes `NaN`.
- **Learning rate too low**: Loss barely moves.
- **Early stopping**: Stop training when validation performance stops improving.
- **Checkpoint**: Saved model state at a point in training.

## Intuition

Training is like driving while watching the road and the dashboard. Loss curves are the dashboard; a tiny-batch overfit test is checking that the engine works at all.

Typical patterns:

- Training high, validation high → underfit or bug.
- Training low, validation high → overfit.
- `NaN` loss → learning rate, data, or numerical instability.
- Both flat → learning rate, gradients, or data pipeline issue.

## Formal explanation

### Learning-curve diagnosis

Track $L_{train}(t)$ and $L_{val}(t)$ each epoch:

- Healthy: both decrease; validation levels off.
- Overfit: $L_{train}\\downarrow$, $L_{val}\\uparrow$.
- Underfit: both remain high.
- Unstable: loss spikes or becomes non-finite.

### Small-batch sanity check

Train on 8–32 samples for many steps. A model with enough capacity should reach near-zero loss. If not, suspect:

- wrong labels/shapes
- no gradient flow
- learning rate problems
- incorrect activation/loss pairing

### Reproducibility checklist

- Seed Python, NumPy, and torch.
- Set deterministic algorithms where practical.
- Record library versions, data order, hyperparameters, and seeds.
- Save checkpoints and logs.

## Worked example

A training run shows:

| Epoch | Train loss | Val loss |
|---:|---:|---:|
| 1 | 0.90 | 0.95 |
| 5 | 0.45 | 0.50 |
| 10 | 0.20 | 0.48 |
| 15 | 0.08 | 0.62 |

Diagnosis: overfitting begins around epoch 5–10. Use early stopping, dropout, weight decay, data augmentation, or a smaller model.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/10_training_diagnostics.py`

```python
import random
import numpy as np
import torch
import torch.nn as nn

# Reproducibility
seed = 42
random.seed(seed)
np.random.seed(seed)
torch.manual_seed(seed)
if torch.backends.mps.is_available():
    torch.mps.manual_seed(seed)

device = "mps" if torch.backends.mps.is_available() else "cpu"

# Small-batch overfit sanity check
X = torch.randn(32, 2, device=device)
y = (X[:, 0] + X[:, 1] > 0).float().unsqueeze(1)
model = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1)).to(device)
loss_fn = nn.BCEWithLogitsLoss()  # expects logits
optimizer = torch.optim.Adam(model.parameters(), lr=0.05)

for step in range(200):
    logits = model(X)
    loss = loss_fn(logits, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 50 == 0:
        print(f"step={step} loss={loss.item():.6f}")

print("final small-batch loss:", loss.item())

# Simple learning-curve logging pattern (toy train/validation split)
X_all = torch.randn(200, 2, device=device)
y_all = (X_all[:, 0] * X_all[:, 1] > 0).float().unsqueeze(1)
X_tr, y_tr = X_all[:160], y_all[:160]
X_val, y_val = X_all[160:], y_all[160:]

model2 = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1)).to(device)
opt2 = torch.optim.Adam(model2.parameters(), lr=0.02)
for epoch in range(30):
    model2.train()
    logits = model2(X_tr)
    train_loss = loss_fn(logits, y_tr)
    opt2.zero_grad()
    train_loss.backward()
    opt2.step()

    model2.eval()
    with torch.no_grad():
        val_loss = loss_fn(model2(X_val), y_val).item()
    if epoch % 10 == 0:
        print(f"epoch={epoch} train={train_loss.item():.4f} val={val_loss:.4f}")
```

## Common mistakes and pitfalls

- **Only watching training loss**: hides overfitting.
- **Changing several things at once**: you won't know what helped.
- **No seed**: confusing random variation with real improvement.
- **Using test set for early stopping**: turns test into validation and biases final results.
- **Ignoring `NaN` or `inf`**: stop and debug immediately.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 10.

- 🟢 Run the diagnostics script and identify the final small-batch loss.
- 🟡 Change learning rate to 1.0 and describe the curve.
- 🔴 Add early stopping based on validation loss and save the best checkpoint.

## Recap

- Learning curves reveal underfitting, overfitting, and instability.
- Small-batch overfitting verifies the training pipeline.
- Seeds and version records make results reproducible.
- Early stopping uses validation data, never test data.

### Self-check questions

1. What does it mean if training loss is low but validation loss rises?
2. Why overfit a tiny batch on purpose?
3. Why should early stopping not use the test set?

## Further reading

- PyTorch reproducibility notes: https://pytorch.org/docs/stable/notes/randomness.html
- Google ML Crash Course, training/validation: https://developers.google.com/machine-learning/crash-course/validation/checking-your-model
