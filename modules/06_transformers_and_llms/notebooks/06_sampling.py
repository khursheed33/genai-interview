"""Lesson 8: Sampling demo (greedy, temperature, top-k, top-p).

Run:
  python modules/06_transformers_and_llms/notebooks/06_sampling.py
"""

from __future__ import annotations

import torch
import torch.nn.functional as F


def softmax_temp(logits: torch.Tensor, temperature: float) -> torch.Tensor:
    return F.softmax(logits / temperature, dim=-1)


def top_k_probs(probs: torch.Tensor, k: int) -> torch.Tensor:
    k = min(k, probs.numel())
    vals, idx = torch.topk(probs, k)
    out = torch.zeros_like(probs)
    out[idx] = vals / vals.sum()
    return out


def top_p_probs(probs: torch.Tensor, p: float) -> torch.Tensor:
    sorted_probs, sorted_idx = torch.sort(probs, descending=True)
    cum = torch.cumsum(sorted_probs, dim=0)
    keep = cum <= p
    # always keep at least the top token
    keep[0] = True
    # include first token that crosses threshold
    cutoff = int(keep.sum().item())
    if cutoff < probs.numel():
        keep[cutoff] = True
    filtered = torch.zeros_like(probs)
    filtered[sorted_idx[keep]] = probs[sorted_idx[keep]]
    return filtered / filtered.sum()


def sample_counts(probs: torch.Tensor, n: int = 2000, seed: int = 0) -> torch.Tensor:
    g = torch.Generator().manual_seed(seed)
    draws = torch.multinomial(probs, num_samples=n, replacement=True, generator=g)
    return torch.bincount(draws, minlength=probs.numel())


def main() -> None:
    torch.set_printoptions(precision=4, sci_mode=False)
    tokens = ["A", "B", "C", "D"]
    logits = torch.tensor([2.0, 1.0, 0.5, -1.0])

    print("=== Logits ===")
    print(dict(zip(tokens, logits.tolist())))

    print("\n=== Greedy ===")
    greedy_idx = int(torch.argmax(logits).item())
    print("picked:", tokens[greedy_idx])

    for t in [0.5, 1.0, 1.5]:
        probs = softmax_temp(logits, t)
        print(f"\n=== Temperature {t} ===")
        for tok, p in zip(tokens, probs.tolist()):
            print(f"{tok}: {p:.4f}")
        counts = sample_counts(probs, n=2000, seed=42)
        print("sample counts (2000 draws):", dict(zip(tokens, counts.tolist())))

    probs_t1 = softmax_temp(logits, 1.0)
    k_probs = top_k_probs(probs_t1, k=2)
    p_probs = top_p_probs(probs_t1, p=0.8)

    print("\n=== Top-k (k=2, base temp=1.0) ===")
    for tok, p in zip(tokens, k_probs.tolist()):
        print(f"{tok}: {p:.4f}")

    print("\n=== Top-p (p=0.8, base temp=1.0) ===")
    for tok, p in zip(tokens, p_probs.tolist()):
        print(f"{tok}: {p:.4f}")


if __name__ == "__main__":
    main()
