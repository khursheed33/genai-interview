"""Lesson 5/6: Tiny seq2seq idea + attention demo.

This is a didactic toy (not a trained translation system).
- Shows encoder context bottleneck conceptually
- Shows teacher forcing inputs
- Shows greedy vs beam search on toy probabilities
- Shows a tiny attention-weight computation with PyTorch tensors
"""

from __future__ import annotations

import math

import numpy as np
import torch


def beam_search_demo() -> None:
    # Toy next-token probabilities for first and second decoder steps.
    step1 = {"chat": 0.6, "le": 0.3, "un": 0.1}
    # conditional probabilities given previous token
    step2 = {
        "chat": {"mange": 0.7, "dort": 0.2, "joue": 0.1},
        "le": {"chat": 0.5, "chien": 0.4, "petit": 0.1},
        "un": {"chat": 0.6, "chien": 0.3, "petit": 0.1},
    }

    # Greedy
    greedy = ["<BOS>"]
    t1 = max(step1, key=step1.get)
    greedy.append(t1)
    t2 = max(step2[t1], key=step2[t1].get)
    greedy.append(t2)
    print("Greedy:", greedy)

    # Beam search k=2
    beams = [(["<BOS>"], 0.0)]  # (tokens, logprob)
    # step 1
    candidates = []
    for tok, p in step1.items():
        candidates.append((["<BOS>", tok], math.log(p)))
    beams = sorted(candidates, key=lambda x: x[1], reverse=True)[:2]
    print("After step 1 beams:")
    for toks, score in beams:
        print(" ", toks, "logp=", round(score, 4), "p=", round(math.exp(score), 4))

    # step 2
    candidates = []
    for toks, score in beams:
        prev = toks[-1]
        for tok, p in step2[prev].items():
            candidates.append((toks + [tok], score + math.log(p)))
    beams = sorted(candidates, key=lambda x: x[1], reverse=True)[:2]
    print("After step 2 beams:")
    for toks, score in beams:
        print(" ", toks, "logp=", round(score, 4), "p=", round(math.exp(score), 4))


def teacher_forcing_demo() -> None:
    src = ["cat", "eats", "fish"]
    tgt = ["<BOS>", "chat", "mange", "poisson", "<EOS>"]
    print("Source:", src)
    print("Teacher forcing decoder inputs -> targets:")
    for i in range(len(tgt) - 1):
        print(f"  input={tgt[i]:<8} target={tgt[i+1]}")


def tiny_attention_demo() -> None:
    # Encoder states for 3 input words, hidden size 2.
    enc = torch.tensor([[1.0, 0.0],   # cat
                        [0.2, 0.1],   # eats
                        [0.0, 1.0]])  # fish
    dec = torch.tensor([1.0, 0.0])    # current decoder query

    scores = enc @ dec                # dot-product scores
    weights = torch.softmax(scores, dim=0)
    context = weights @ enc

    print("Encoder states:\n", enc)
    print("Decoder query:", dec)
    print("Scores:", scores)
    print("Attention weights:", weights)
    print("Weights sum:", float(weights.sum().item()))
    print("Context vector:", context)


def main() -> None:
    np.set_printoptions(precision=4, suppress=True)
    torch.set_printoptions(precision=4, sci_mode=False)

    print("=== Seq2seq / Teacher Forcing ===")
    teacher_forcing_demo()

    print("\n=== Greedy vs Beam Search ===")
    beam_search_demo()

    print("\n=== Tiny Attention (dot-product) ===")
    tiny_attention_demo()

    print("\nTakeaway: attention gives a different context vector per decoder step,")
    print("instead of compressing the whole source into one fixed vector.")


if __name__ == "__main__":
    main()
