"""Lesson 6: Attention demo with tiny tensors.

Shows dot-product attention and a tiny Luong-style "general" score.
All tensors are small and inline (no downloads).
"""

from __future__ import annotations

import numpy as np
import torch


def softmax_np(x: np.ndarray) -> np.ndarray:
    ex = np.exp(x - np.max(x))
    return ex / ex.sum()


def dot_attention(query: np.ndarray, keys: np.ndarray, values: np.ndarray) -> dict:
    scores = keys @ query
    weights = softmax_np(scores)
    context = weights @ values
    return {"scores": scores, "weights": weights, "context": context}


def luong_general_attention(query: torch.Tensor, keys: torch.Tensor, values: torch.Tensor, W: torch.Tensor) -> dict:
    # score_i = query^T W keys_i
    scores = (keys @ W.T) @ query
    weights = torch.softmax(scores, dim=0)
    context = weights @ values
    return {"scores": scores, "weights": weights, "context": context}


def main() -> None:
    np.set_printoptions(precision=4, suppress=True)
    torch.set_printoptions(precision=4, sci_mode=False)

    tokens = ["cat", "eats", "fish"]
    keys = np.array([[1.0, 0.0],    # cat
                     [0.2, 0.1],    # eats
                     [0.0, 1.0]])   # fish
    values = keys.copy()

    print("=== Dot-product attention (NumPy) ===")
    query = np.array([1.0, 0.0])  # looking for "cat-like"
    out = dot_attention(query, keys, values)
    for t, s, w in zip(tokens, out["scores"], out["weights"]):
        print(f"token={t:5s} score={s: .4f} weight={w:.4f}")
    print("weights sum:", out["weights"].sum())
    print("context:", out["context"])

    print("\n=== Change query (now looking for 'fish-like') ===")
    query2 = np.array([0.0, 1.0])
    out2 = dot_attention(query2, keys, values)
    for t, s, w in zip(tokens, out2["scores"], out2["weights"]):
        print(f"token={t:5s} score={s: .4f} weight={w:.4f}")
    print("weights sum:", out2["weights"].sum())
    print("context:", out2["context"])

    print("\n=== Luong general score (PyTorch) ===")
    q = torch.tensor([1.0, 0.0])
    K = torch.tensor([[1.0, 0.0],
                      [0.2, 0.1],
                      [0.0, 1.0]])
    V = K.clone()
    W = torch.tensor([[0.8, 0.2],
                      [0.1, 0.9]])  # small learned-like matrix (fixed for demo)
    out3 = luong_general_attention(q, K, V, W)
    for t, s, w in zip(tokens, out3["scores"], out3["weights"]):
        print(f"token={t:5s} score={float(s): .4f} weight={float(w):.4f}")
    print("weights sum:", float(out3["weights"].sum().item()))
    print("context:", out3["context"])

    print("\n=== Masked attention intuition (causal mask) ===")
    # For autoregressive models, future positions are masked to -inf before softmax.
    scores = torch.tensor([1.0, 0.2, 0.0])
    mask = torch.tensor([0, 0, -torch.inf])  # block 3rd token as "future"
    masked_weights = torch.softmax(scores + mask, dim=0)
    print("raw scores:", scores)
    print("mask:", mask)
    print("masked weights:", masked_weights, "sum:", float(masked_weights.sum().item()))

    print("\nNote: This is the same score->softmax->weighted-sum core used in Transformers.")


if __name__ == "__main__":
    main()
