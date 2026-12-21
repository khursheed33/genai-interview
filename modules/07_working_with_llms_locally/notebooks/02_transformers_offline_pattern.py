"""
Lesson 02 demo: Hugging Face Transformers local workflow (offline simulation).

This script teaches the tokenizer -> tensors -> device -> generate -> decode
pattern without downloading any model. Real Transformers code is included as
comments for later use.

Run:
    python modules/07_working_with_llms_locally/notebooks/02_transformers_offline_pattern.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MockTokenizer:
    """A tiny whitespace tokenizer to simulate HF tokenizer behavior."""

    vocab: dict[str, int]
    inv_vocab: dict[int, str]
    pad_token_id: int
    eos_token_id: int

    @classmethod
    def from_texts(cls, texts: list[str]) -> "MockTokenizer":
        # Build a tiny deterministic vocab from input texts.
        tokens = []
        for text in texts:
            tokens.extend(text.lower().replace(".", "").replace("?", "").split())
        vocab = {"<pad>": 0, "<eos>": 1}
        for tok in tokens:
            if tok not in vocab:
                vocab[tok] = len(vocab)
        inv_vocab = {i: t for t, i in vocab.items()}
        return cls(vocab=vocab, inv_vocab=inv_vocab, pad_token_id=0, eos_token_id=1)

    def encode(self, text: str, max_length: int | None = None) -> list[int]:
        ids = [self.vocab.get(tok, self.vocab["<eos>"]) for tok in text.lower().replace(".", "").replace("?", "").split()]
        if max_length is not None:
            ids = ids[:max_length]
        return ids

    def decode(self, ids: list[int], skip_special_tokens: bool = True) -> str:
        toks: list[str] = []
        for i in ids:
            tok = self.inv_vocab.get(i, "<unk>")
            if skip_special_tokens and tok in {"<pad>", "<eos>"}:
                continue
            toks.append(tok)
        return " ".join(toks)

    def pad(self, batch_ids: list[list[int]]) -> dict[str, list[list[int]]]:
        max_len = max(len(seq) for seq in batch_ids)
        input_ids = []
        attention_mask = []
        for seq in batch_ids:
            pad_len = max_len - len(seq)
            input_ids.append(seq + [self.pad_token_id] * pad_len)
            attention_mask.append([1] * len(seq) + [0] * pad_len)
        return {"input_ids": input_ids, "attention_mask": attention_mask}


class MockCausalLM:
    """A tiny deterministic model that 'generates' by repeating a pattern.

    It simulates the contract, not real neural network computation.
    """

    def __init__(self, device: str = "cpu") -> None:
        self.device = device

    def to(self, device: str) -> "MockCausalLM":
        self.device = device
        return self

    def generate(
        self,
        input_ids: list[int],
        attention_mask: list[int],
        max_new_tokens: int = 10,
        do_sample: bool = False,
    ) -> list[int]:
        # In real code, attention_mask tells the model which tokens are padding.
        # Here we just show it is part of the contract.
        real_tokens = sum(attention_mask)
        _ = real_tokens  # used conceptually; mock model ignores content

        # Deterministic "generation": repeat the last non-pad token pattern,
        # then append eos. Sampling flag is accepted to mirror HF API.
        if not input_ids:
            return [1]

        last_real = input_ids[real_tokens - 1] if real_tokens > 0 else input_ids[-1]
        generated = list(input_ids[:real_tokens])
        for step in range(max_new_tokens):
            # A fake next-token rule: alternate last_real and last_real+1 (clamped).
            next_token = last_real if (step % 2 == 0 or not do_sample) else min(last_real + 1, last_real + 2)
            if next_token == 1:
                break
            generated.append(next_token)
            if len(generated) >= real_tokens + max_new_tokens:
                break
        generated.append(1)  # eos
        return generated


def choose_device() -> str:
    """Mirror the common HF/PyTorch local pattern with safe fallback."""
    # Real code:
    # import torch
    # if torch.backends.mps.is_available():
    #     return "mps"
    # return "cpu"
    #
    # Offline simulation: pretend MPS is available on Apple Silicon.
    return "mps"


def main() -> None:
    print("=== Offline simulation of local Transformers workflow ===")

    # 1) Load tokenizer/model (real code would download or read local cache)
    corpus = [
        "Explain quantization in simple terms",
        "Write a short Python example",
        "Local models run on device",
    ]
    tokenizer = MockTokenizer.from_texts(corpus)
    model = MockCausalLM()

    # 2) Choose device and move model
    device = choose_device()
    model.to(device)
    print(f"Selected device: {device}")

    # 3) Tokenize with truncation
    prompt = "Explain quantization in simple terms"
    max_prompt_tokens = 6
    input_ids = tokenizer.encode(prompt, max_length=max_prompt_tokens)
    print(f"Prompt: {prompt}")
    print(f"Token IDs (truncated to {max_prompt_tokens}): {input_ids}")

    # 4) Build a batch (shows padding + attention mask contract)
    batch = tokenizer.pad([input_ids, tokenizer.encode("Local models run", max_length=6)])
    print("Padded batch input_ids:", batch["input_ids"])
    print("Attention mask:", batch["attention_mask"])

    # 5) "Move tensors to device" (simulated) and generate
    moved_batch = {k: [list(row) for row in v] for k, v in batch.items()}
    print(f"Moved batch to device: {device} (simulated)")

    # Real code:
    # inputs = {k: torch.tensor(v).to(device) for k, v in batch.items()}
    # with torch.no_grad():
    #     out = model.generate(**inputs, max_new_tokens=8, do_sample=False)

    generated_ids = model.generate(
        input_ids=moved_batch["input_ids"][0],
        attention_mask=moved_batch["attention_mask"][0],
        max_new_tokens=8,
        do_sample=False,
    )
    decoded = tokenizer.decode(generated_ids, skip_special_tokens=True)
    print("Generated token IDs:", generated_ids)
    print("Decoded text:", decoded)

    # 6) Token budget example
    prompt_tokens = len(input_ids)
    max_new_tokens = 8
    context_window = 16
    total = prompt_tokens + max_new_tokens
    print("\n=== Token budget ===")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Max new tokens: {max_new_tokens}")
    print(f"Total planned: {total}")
    print(f"Context window: {context_window}")
    print(f"Fits context window: {total <= context_window}")

    # Real HF example (for later, when a model is cached locally):
    # from transformers import AutoTokenizer, AutoModelForCausalLM
    # import torch
    # device = "mps" if torch.backends.mps.is_available() else "cpu"
    # tok = AutoTokenizer.from_pretrained("gpt2")
    # model = AutoModelForCausalLM.from_pretrained("gpt2").to(device)
    # inputs = tok(prompt, return_tensors="pt", truncation=True, max_length=128)
    # inputs = {k: v.to(device) for k, v in inputs.items()}
    # with torch.no_grad():
    #     out = model.generate(**inputs, max_new_tokens=30, do_sample=False)
    # print(tok.decode(out[0], skip_special_tokens=True))


if __name__ == "__main__":
    main()
