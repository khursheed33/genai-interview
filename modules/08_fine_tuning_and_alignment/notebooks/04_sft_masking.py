"""Module 8 Notebook 04: SFT loss masking (offline, CPU).

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/04_sft_masking.py
"""

from __future__ import annotations

import torch
import torch.nn.functional as F


def masked_cross_entropy(logits: torch.Tensor, labels: torch.Tensor, ignore_index: int = -100) -> torch.Tensor:
    """Compute token-level cross-entropy with masking.

    logits: (batch, seq, vocab)
    labels: (batch, seq)
    """
    vocab = logits.size(-1)
    return F.cross_entropy(logits.view(-1, vocab), labels.view(-1), ignore_index=ignore_index)


def main() -> None:
    torch.manual_seed(0)

    # Tiny vocabulary and sequence.
    # Tokens: [BOS, Q, :, 2, +, 2, A, :, 4, EOS]
    # We only train on the answer token "4" and EOS.
    vocab = ["BOS", "Q", ":", "2", "+", "A", "4", "EOS"]  # size 8
    token_to_id = {t: i for i, t in enumerate(vocab)}
    tokens = ["BOS", "Q", ":", "2", "+", "2", "A", ":", "4", "EOS"]
    # map "2" appears twice in prompt but not in vocab list twice; include by id lookup
    ids = [token_to_id.get(t, token_to_id["2"]) for t in tokens]

    labels = [-100] * len(ids)
    # Supervise answer positions (token "4" and "EOS")
    labels[-2] = token_to_id["4"]
    labels[-1] = token_to_id["EOS"]

    batch = 1
    seq = len(ids)
    vocab_size = len(vocab)

    # Fake logits from a tiny model (random) for demonstration.
    logits = torch.randn(batch, seq, vocab_size)

    # Make the model "better" at the supervised positions by boosting correct logits.
    better_logits = logits.clone()
    better_logits[0, -2, token_to_id["4"]] += 5.0
    better_logits[0, -1, token_to_id["EOS"]] += 5.0

    loss_random = masked_cross_entropy(logits, torch.tensor([labels]))
    loss_better = masked_cross_entropy(better_logits, torch.tensor([labels]))

    print("=== Tokens and mask ===")
    for tok, lab in zip(tokens, labels):
        mark = "TRAIN" if lab != -100 else "mask"
        print(f"{tok:>4}  label={lab:>4}  {mark}")

    print("\n=== Losses ===")
    print(f"Random logits loss: {loss_random.item():.4f}")
    print(f"Better logits loss: {loss_better.item():.4f}")
    print("Lower is better when correct tokens get higher probability.")

    # Show effect of not masking (bad practice): prompt tokens dominate.
    unmasked_labels = torch.tensor([ids])  # train on everything (including prompt)
    loss_unmasked = masked_cross_entropy(logits, unmasked_labels)
    print(f"Unmasked (train on prompt too) loss: {loss_unmasked.item():.4f}")

    # Manual single-token check.
    p_correct = 0.8
    manual = -torch.log(torch.tensor(p_correct))
    print(f"\nManual cross-entropy for p(correct)=0.8: {manual.item():.4f}")

    assert loss_better < loss_random
    assert labels.count(-100) == len(labels) - 2
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
