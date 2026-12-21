"""Lesson 1/2 support: Transformer shape walkthrough + scaled dot-product self-attention.

Run:
  python modules/06_transformers_and_llms/notebooks/01_self_attention.py
"""

from __future__ import annotations

import math

import torch


def shape_walkthrough() -> None:
    torch.manual_seed(0)
    V, d_model, T = 6, 4, 3
    token_ids = torch.tensor([2, 5, 1])  # example: "I love cats"
    emb = torch.nn.Embedding(V, d_model)
    pos = torch.zeros(T, d_model)  # positional encoding explained in Lesson 4

    x = emb(token_ids) + pos  # (T, d_model)
    W_out = torch.randn(d_model, V)
    logits = x @ W_out  # (T, V)

    print("=== Transformer shape walkthrough ===")
    print("token_ids shape:", tuple(token_ids.shape))
    print("embeddings shape:", tuple(x.shape))
    print("logits shape:", tuple(logits.shape))


def self_attention_demo() -> None:
    # Tiny hand-worked example from Lesson 2
    Q = torch.tensor([[1.0, 0.0],
                      [0.0, 1.0],
                      [1.0, 1.0]])
    K = torch.tensor([[1.0, 0.0],
                      [0.0, 1.0],
                      [1.0, 1.0]])
    V = torch.tensor([[1.0, 0.0],
                      [0.0, 2.0],
                      [3.0, 1.0]])

    d_k = Q.shape[-1]
    scores = Q @ K.T
    scaled = scores / math.sqrt(d_k)

    # Causal mask: block future positions (upper triangle above diagonal)
    causal_mask = torch.triu(torch.ones(Q.size(0), K.size(0)), diagonal=1).bool()
    masked = scaled.masked_fill(causal_mask, float("-inf"))
    weights = torch.softmax(masked, dim=-1)
    out = weights @ V

    print("\n=== Scaled dot-product self-attention (causal) ===")
    print("raw scores:\n", scores)
    print("scaled scores (sqrt(d_k)=", math.sqrt(d_k), "):\n", scaled)
    print("causal mask (True=blocked):\n", causal_mask)
    print("attention weights (rows sum to 1):\n", weights)
    print("row sums:", weights.sum(dim=-1))
    print("output (context vectors):\n", out)

    # Show effect of no mask for comparison
    weights_no_mask = torch.softmax(scaled, dim=-1)
    print("\n=== Same scores without causal mask ===")
    print(weights_no_mask)
    print("row sums:", weights_no_mask.sum(dim=-1))


if __name__ == "__main__":
    torch.set_printoptions(precision=4, sci_mode=False)
    shape_walkthrough()
    self_attention_demo()
