"""Lesson 4: Language modeling demo.

- Bigram MLE + Laplace smoothing
- Perplexity calculation
- Tiny neural next-character model (PyTorch) on a synthetic string
No external datasets or model downloads.
"""

from __future__ import annotations

import math
from collections import Counter

import torch
from torch import nn


def build_bigram_model(corpus: list[str]) -> tuple[Counter, Counter, list[str]]:
    bigrams: Counter[tuple[str, str]] = Counter()
    unigrams: Counter[str] = Counter()
    for sent in corpus:
        toks = sent.split()
        for a, b in zip(toks[:-1], toks[1:]):
            unigrams[a] += 1
            bigrams[(a, b)] += 1
        # count last token as unigram context only if needed; not required here
    vocab = sorted(set(" ".join(corpus).split()))
    return bigrams, unigrams, vocab


def p_mle(prev: str, nxt: str, bigrams: Counter, unigrams: Counter) -> float:
    denom = unigrams[prev]
    if denom == 0:
        return 0.0
    return bigrams[(prev, nxt)] / denom


def p_add1(prev: str, nxt: str, bigrams: Counter, unigrams: Counter, vocab_size: int) -> float:
    return (bigrams[(prev, nxt)] + 1) / (unigrams[prev] + vocab_size)


def sentence_perplexity(sentence: str, bigrams: Counter, unigrams: Counter, vocab: list[str]) -> float:
    toks = sentence.split()
    V = len(vocab)
    log_probs = []
    for prev, nxt in zip(toks[:-1], toks[1:]):
        p = p_add1(prev, nxt, bigrams, unigrams, V)
        log_probs.append(math.log(p))
        print(f"  P({nxt} | {prev}) = {p:.4f}  log={math.log(p):.4f}")
    avg_nll = -sum(log_probs) / len(log_probs)
    return math.exp(avg_nll)


class TinyCharLM(nn.Module):
    """Tiny next-character model: embedding -> linear -> logits."""

    def __init__(self, vocab_size: int, emb_dim: int = 8):
        super().__init__()
        self.emb = nn.Embedding(vocab_size, emb_dim)
        self.fc = nn.Linear(emb_dim, vocab_size)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (batch,) token ids
        return self.fc(self.emb(x))  # (batch, vocab_size)


def train_tiny_char_lm(text: str, steps: int = 300) -> None:
    chars = sorted(set(text))
    stoi = {ch: i for i, ch in enumerate(chars)}
    itos = {i: ch for ch, i in stoi.items()}
    data = torch.tensor([stoi[ch] for ch in text], dtype=torch.long)

    # training pairs: char_t -> char_{t+1}
    x = data[:-1]
    y = data[1:]

    model = TinyCharLM(vocab_size=len(chars), emb_dim=8)
    opt = torch.optim.Adam(model.parameters(), lr=0.05)
    loss_fn = nn.CrossEntropyLoss()

    for step in range(steps):
        logits = model(x)
        loss = loss_fn(logits, y)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step % 50 == 0 or step == steps - 1:
            print(f"  step {step:3d} loss={loss.item():.4f}")

    # Sample a short string.
    model.eval()
    current = torch.tensor([stoi["i"]], dtype=torch.long)  # start from 'i'
    out = ["i"]
    with torch.no_grad():
        for _ in range(30):
            logits = model(current)
            probs = torch.softmax(logits[0], dim=0)
            # Greedy for reproducibility.
            next_id = int(torch.argmax(probs).item())
            out.append(itos[next_id])
            current = torch.tensor([next_id], dtype=torch.long)
    print("  sample (greedy):", "".join(out))


def main() -> None:
    corpus = [
        "<s> i like cats </s>",
        "<s> i like dogs </s>",
        "<s> you like cats </s>",
    ]
    bigrams, unigrams, vocab = build_bigram_model(corpus)
    V = len(vocab)
    print("=== Bigram counts ===")
    print("vocab:", vocab)
    print("V =", V)
    print("count(like):", unigrams["like"])
    print("count(like,cats):", bigrams[("like", "cats")])
    print("count(like,dogs):", bigrams[("like", "dogs")])
    print("count(like,i):", bigrams[("like", "i")])

    print("\n=== MLE vs Laplace ===")
    for nxt in ["cats", "dogs", "i"]:
        print(
            f"P({nxt}|like) MLE={p_mle('like', nxt, bigrams, unigrams):.4f} "
            f"add1={p_add1('like', nxt, bigrams, unigrams, V):.4f}"
        )

    print("\n=== Perplexity (smoothed) ===")
    sentence = "<s> i like cats </s>"
    pp = sentence_perplexity(sentence, bigrams, unigrams, vocab)
    print(f"Perplexity: {pp:.4f}")

    print("\n=== Tiny neural next-character LM (synthetic) ===")
    # Small repetitive synthetic text makes learning visible quickly.
    text = "i like cats. i like dogs. you like cats. "
    torch.manual_seed(0)
    train_tiny_char_lm(text, steps=300)

    print("\nNote: This is a toy demo, not a real language model.")


if __name__ == "__main__":
    main()
