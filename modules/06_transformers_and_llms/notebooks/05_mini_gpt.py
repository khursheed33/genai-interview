"""Lesson 6: Tiny decoder-only mini-GPT (char-level) on an inline corpus.

Run:
  python modules/06_transformers_and_llms/notebooks/05_mini_gpt.py

Design constraints (small/fast):
- char-level tokenizer
- d_model <= 64, layers <= 2, heads <= 4, block_size <= 64
- <= 300 training steps
- no downloads, no datasets, tiny inline text only
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F


def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    torch.manual_seed(seed)


@dataclass
class Config:
    block_size: int = 32
    batch_size: int = 16
    d_model: int = 48
    n_heads: int = 4
    n_layers: int = 2
    d_ff: int = 128
    dropout: float = 0.1
    lr: float = 3e-3
    steps: int = 250
    eval_interval: int = 50
    device: str = "cpu"


class CharTokenizer:
    def __init__(self, text: str):
        chars = sorted(set(text))
        self.stoi = {ch: i for i, ch in enumerate(chars)}
        self.itos = {i: ch for ch, i in self.stoi.items()}

    @property
    def vocab_size(self) -> int:
        return len(self.stoi)

    def encode(self, s: str) -> torch.Tensor:
        return torch.tensor([self.stoi[c] for c in s], dtype=torch.long)

    def decode(self, ids: list[int] | torch.Tensor) -> str:
        if isinstance(ids, torch.Tensor):
            ids = ids.tolist()
        return "".join(self.itos[int(i)] for i in ids)


class CausalSelfAttention(nn.Module):
    def __init__(self, cfg: Config):
        super().__init__()
        assert cfg.d_model % cfg.n_heads == 0
        self.n_heads = cfg.n_heads
        self.head_dim = cfg.d_model // cfg.n_heads
        self.qkv = nn.Linear(cfg.d_model, 3 * cfg.d_model)
        self.proj = nn.Linear(cfg.d_model, cfg.d_model)
        self.dropout = nn.Dropout(cfg.dropout)
        self.register_buffer(
            "causal_mask",
            torch.tril(torch.ones(cfg.block_size, cfg.block_size)).view(1, 1, cfg.block_size, cfg.block_size),
            persistent=False,
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, T, C = x.shape
        qkv = self.qkv(x)  # (B,T,3C)
        q, k, v = qkv.split(C, dim=2)
        # (B, heads, T, head_dim)
        q = q.view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        k = k.view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        v = v.view(B, T, self.n_heads, self.head_dim).transpose(1, 2)

        scores = (q @ k.transpose(-2, -1)) / math.sqrt(self.head_dim)  # (B,h,T,T)
        mask = self.causal_mask[:, :, :T, :T]
        scores = scores.masked_fill(mask == 0, float("-inf"))
        weights = torch.softmax(scores, dim=-1)
        weights = self.dropout(weights)
        out = weights @ v  # (B,h,T,hd)
        out = out.transpose(1, 2).contiguous().view(B, T, C)
        return self.proj(out)


class FeedForward(nn.Module):
    def __init__(self, cfg: Config):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(cfg.d_model, cfg.d_ff),
            nn.GELU(),
            nn.Linear(cfg.d_ff, cfg.d_model),
            nn.Dropout(cfg.dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class Block(nn.Module):
    def __init__(self, cfg: Config):
        super().__init__()
        self.ln1 = nn.LayerNorm(cfg.d_model)
        self.attn = CausalSelfAttention(cfg)
        self.ln2 = nn.LayerNorm(cfg.d_model)
        self.ffn = FeedForward(cfg)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.attn(self.ln1(x))
        x = x + self.ffn(self.ln2(x))
        return x


class MiniGPT(nn.Module):
    def __init__(self, cfg: Config, vocab_size: int):
        super().__init__()
        self.cfg = cfg
        self.tok_emb = nn.Embedding(vocab_size, cfg.d_model)
        self.pos_emb = nn.Embedding(cfg.block_size, cfg.d_model)
        self.drop = nn.Dropout(cfg.dropout)
        self.blocks = nn.ModuleList([Block(cfg) for _ in range(cfg.n_layers)])
        self.ln_f = nn.LayerNorm(cfg.d_model)
        self.head = nn.Linear(cfg.d_model, vocab_size, bias=False)

    def forward(self, idx: torch.Tensor, targets: torch.Tensor | None = None):
        B, T = idx.shape
        if T > self.cfg.block_size:
            raise ValueError(f"Sequence length {T} > block_size {self.cfg.block_size}")
        pos = torch.arange(T, device=idx.device).unsqueeze(0)
        x = self.tok_emb(idx) + self.pos_emb(pos)
        x = self.drop(x)
        for block in self.blocks:
            x = block(x)
        x = self.ln_f(x)
        logits = self.head(x)  # (B,T,V)
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        return logits, loss

    @torch.no_grad()
    def generate(self, idx: torch.Tensor, max_new_tokens: int, temperature: float = 1.0) -> torch.Tensor:
        self.eval()
        for _ in range(max_new_tokens):
            idx_cond = idx[:, -self.cfg.block_size :]
            logits, _ = self(idx_cond)
            logits = logits[:, -1, :] / max(temperature, 1e-8)
            probs = torch.softmax(logits, dim=-1)
            next_id = torch.multinomial(probs, num_samples=1)
            idx = torch.cat([idx, next_id], dim=1)
        return idx


def get_batch(data: torch.Tensor, block_size: int, batch_size: int, device: str) -> tuple[torch.Tensor, torch.Tensor]:
    # random contiguous chunks
    ix = torch.randint(0, len(data) - block_size - 1, (batch_size,))
    x = torch.stack([data[i : i + block_size] for i in ix])
    y = torch.stack([data[i + 1 : i + block_size + 1] for i in ix])
    return x.to(device), y.to(device)


def main() -> None:
    set_seed(42)
    cfg = Config()
    if torch.backends.mps.is_available():
        # MPS is available on Apple Silicon, but this tiny model is also instant on CPU.
        cfg.device = "cpu"
    device = cfg.device

    corpus = (
        "To be, or not to be, that is the question.\n"
        "Whether 'tis nobler in the mind to suffer the slings and arrows of outrageous fortune,\n"
        "or to take arms against a sea of troubles, and by opposing end them.\n"
    )
    # Repeat to give the tiny model enough repeated patterns to learn.
    text = (corpus + "\n") * 40

    tok = CharTokenizer(text)
    data = tok.encode(text)
    n = int(0.9 * len(data))
    train_data = data[:n]
    val_data = data[n:]

    model = MiniGPT(cfg, vocab_size=tok.vocab_size).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg.lr)

    print("=== Mini-GPT setup ===")
    print("device:", device)
    print("vocab_size:", tok.vocab_size)
    print("train tokens:", len(train_data), "val tokens:", len(val_data))
    print("config:", cfg)
    print("parameter count:", sum(p.numel() for p in model.parameters()))

    model.train()
    for step in range(1, cfg.steps + 1):
        xb, yb = get_batch(train_data, cfg.block_size, cfg.batch_size, device)
        _, loss = model(xb, yb)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()

        if step % cfg.eval_interval == 0 or step == 1 or step == cfg.steps:
            model.eval()
            with torch.no_grad():
                vx, vy = get_batch(val_data, cfg.block_size, cfg.batch_size, device)
                _, val_loss = model(vx, vy)
            model.train()
            print(f"step {step:3d} | train loss {loss.item():.4f} | val loss {val_loss.item():.4f}")

    # Generation demos
    prompt = "To be, or not to be"
    prompt_ids = tok.encode(prompt).unsqueeze(0).to(device)
    print("\n=== Generation ===")
    print("prompt:", repr(prompt))
    for temp in [0.7, 1.0]:
        out = model.generate(prompt_ids.clone(), max_new_tokens=120, temperature=temp)
        text_out = tok.decode(out[0].cpu())
        print(f"\n--- temperature={temp} ---")
        print(text_out[:220])


if __name__ == "__main__":
    main()
