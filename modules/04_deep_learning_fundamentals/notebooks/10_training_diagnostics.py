"""Reproducibility, small-batch overfit check, and learning-curve logging."""

import random

import numpy as np
import torch
import torch.nn as nn

seed = 42
random.seed(seed)
np.random.seed(seed)
torch.manual_seed(seed)
if torch.backends.mps.is_available():
    torch.mps.manual_seed(seed)

device = "mps" if torch.backends.mps.is_available() else "cpu"
print("device:", device)

loss_fn = nn.BCEWithLogitsLoss()

# Small-batch overfit sanity check
X = torch.randn(32, 2, device=device)
y = (X[:, 0] + X[:, 1] > 0).float().unsqueeze(1)
model = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1)).to(device)
optimizer = torch.optim.Adam(model.parameters(), lr=0.05)
for step in range(200):
    loss = loss_fn(model(X), y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 50 == 0:
        print(f"step={step} loss={loss.item():.6f}")
print("final small-batch loss:", round(loss.item(), 6))

# Learning-curve pattern
X_all = torch.randn(200, 2, device=device)
y_all = (X_all[:, 0] * X_all[:, 1] > 0).float().unsqueeze(1)
X_tr, y_tr = X_all[:160], y_all[:160]
X_val, y_val = X_all[160:], y_all[160:]
model2 = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1)).to(device)
opt2 = torch.optim.Adam(model2.parameters(), lr=0.02)
for epoch in range(30):
    model2.train()
    train_loss = loss_fn(model2(X_tr), y_tr)
    opt2.zero_grad()
    train_loss.backward()
    opt2.step()
    model2.eval()
    with torch.no_grad():
        val_loss = loss_fn(model2(X_val), y_val).item()
    if epoch % 10 == 0:
        print(f"epoch={epoch} train={train_loss.item():.4f} val={val_loss:.4f}")
