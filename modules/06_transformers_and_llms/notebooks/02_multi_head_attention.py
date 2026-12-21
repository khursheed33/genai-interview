"""Lesson 3: Multi-head attention demo.

Run:
  python modules/06_transformers_and_llms/notebooks/02_multi_head_attention.py
"""

from __future__ import annotations

import torch
import torch.nn as nn


def manual_concat_projection_demo() -> None:
    # One-token example from the lesson
    head1 = torch.tensor([1.0, 2.0])
    head2 = torch.tensor([3.0, 4.0])
    concat = torch.cat([head1, head2], dim=0)

    W_o = torch.tensor([
        [1.0, 0.0, 1.0, 0.0],
        [0.0, 1.0, 0.0, 1.0],
        [1.0, 0.0, 0.0, 1.0],
        [0.0, 1.0, 1.0, 0.0],
    ])
    mixed = concat @ W_o

    print("=== Manual concat + output projection ===")
    print("head1:", head1)
    print("head2:", head2)
    print("concat:", concat)
    print("projected output:", mixed)


def pytorch_mha_demo() -> None:
    torch.manual_seed(0)
    batch, tokens, d_model, heads = 1, 4, 8, 2
    x = torch.randn(batch, tokens, d_model)
    mha = nn.MultiheadAttention(embed_dim=d_model, num_heads=heads, batch_first=True)

    # Causal mask for decoder-style self-attention
    causal = torch.triu(torch.ones(tokens, tokens, dtype=torch.bool), diagonal=1)
    out, attn = mha(x, x, x, attn_mask=causal, need_weights=True, average_attn_weights=False)

    print("\n=== PyTorch MultiheadAttention ===")
    print("input shape:", tuple(x.shape))
    print("output shape:", tuple(out.shape))
    print("attention shape (batch, heads, query, key):", tuple(attn.shape))
    print("per-head row sums (first batch):")
    print(attn[0].sum(dim=-1))

    attn_params = sum(p.numel() for p in mha.parameters())
    print("parameter count (MHA module):", attn_params)
    print("theoretical 4*d_model^2:", 4 * d_model * d_model, "(bias terms may add extra)")


if __name__ == "__main__":
    torch.set_printoptions(precision=4, sci_mode=False)
    manual_concat_projection_demo()
    pytorch_mha_demo()
