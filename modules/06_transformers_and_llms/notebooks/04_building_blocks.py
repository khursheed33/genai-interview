"""Lesson 5: Transformer building blocks (LayerNorm, residuals, FFN).

Run:
  python modules/06_transformers_and_llms/notebooks/04_building_blocks.py
"""

from __future__ import annotations

import torch
import torch.nn as nn


def layernorm_manual() -> None:
    x = torch.tensor([2.0, 0.0, 4.0])
    mean = x.mean()
    var = ((x - mean) ** 2).mean()  # population variance (LayerNorm default style)
    std = torch.sqrt(var + 1e-5)
    norm = (x - mean) / std

    print("=== Manual LayerNorm (no gamma/beta) ===")
    print("x:", x)
    print("mean:", mean.item())
    print("variance:", var.item())
    print("normalized:", norm)


def residual_demo() -> None:
    x = torch.tensor([1.0, -1.0])
    fx = torch.tensor([0.2, 0.5])
    print("\n=== Residual connection ===")
    print("x:", x)
    print("f(x):", fx)
    print("x + f(x):", x + fx)


def ffn_demo() -> None:
    torch.manual_seed(0)
    d_model = 8
    d_ff = 4 * d_model
    ln = nn.LayerNorm(d_model)
    ffn = nn.Sequential(
        nn.Linear(d_model, d_ff),
        nn.GELU(),
        nn.Linear(d_ff, d_model),
    )

    x = torch.randn(2, 5, d_model)  # batch=2, tokens=5
    y = x + ffn(ln(x))  # pre-norm + residual

    total_params = sum(p.numel() for p in ffn.parameters())
    # manual count: W1 + b1 + W2 + b2
    manual = d_model * d_ff + d_ff + d_ff * d_model + d_model

    print("\n=== FFN block demo ===")
    print("input shape:", tuple(x.shape))
    print("output shape:", tuple(y.shape))
    print("ffn parameter count:", total_params)
    print("manual parameter count:", manual)


if __name__ == "__main__":
    torch.set_printoptions(precision=4, sci_mode=False)
    layernorm_manual()
    residual_demo()
    ffn_demo()
