# Lesson 01 — Transformer Architecture

## Why it matters

Modern large language models (LLMs) are mostly Transformers. The Transformer architecture solved a major bottleneck of recurrent neural networks (RNNs): instead of processing tokens one-by-one in sequence, it lets tokens interact directly through attention and processes positions in parallel during training. Understanding the architecture's data flow makes every later LLM concept—self-attention, GPT-style decoding, pretraining, and inference—much easier to reason about.

## Prerequisites

- [Module 5: Attention Mechanism](../../05_nlp_foundations/lessons/06_attention_mechanism.md)
- [Module 4: PyTorch Fundamentals](../../04_deep_learning_fundamentals/lessons/07_pytorch_fundamentals.md)
- [Module 2: Linear Algebra Vectors & Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Transformer**: A neural network architecture built around attention and feed-forward layers, designed to model relationships between tokens in a sequence.
- **Token**: A unit of text used by a model (character, subword, word, or symbol), represented internally by an integer ID.
- **Embedding**: A learned vector that represents a token ID in a continuous space.
- **Encoder**: The Transformer part that reads an input sequence and produces contextual representations for each input token.
- **Decoder**: The Transformer part that generates output tokens, typically one step at a time, while attending to previously generated tokens (and encoder outputs in encoder-decoder models).
- **Encoder-only model**: A Transformer that uses only an encoder stack (example family: BERT-style models) and is often used for understanding tasks like classification.
- **Decoder-only model**: A Transformer that uses only a decoder-style stack with causal masking (example family: GPT-style models) and is often used for next-token generation.
- **Encoder-decoder model**: A Transformer with both an encoder and a decoder (example family: original Transformer / T5-style translation and sequence-to-sequence tasks).
- **Causal mask**: A mask that prevents a position from attending to future positions, enforcing left-to-right generation.
- **Contextual representation**: A vector for a token that depends on the other tokens in the sequence, not just the token itself.
- **Logits**: Unnormalized output scores (one per vocabulary token) produced before applying softmax.

## Intuition

An RNN reads text like a person sliding a finger along words in order, carrying a memory forward. That is simple but sequential and can struggle with long-range dependencies.

A Transformer reads the whole sequence as a set of tokens and lets each token ask: "Which other tokens should I pay attention to?" This is like a group meeting where everyone has the full transcript and can reference any earlier line immediately (or only earlier lines, if causal masking is used).

Different Transformer shapes use this idea differently:
- **Encoder-only**: understand an input (e.g., classify sentiment).
- **Decoder-only**: predict the next token repeatedly (e.g., chat/generation).
- **Encoder-decoder**: read an input and generate an output (e.g., translation).

## Formal explanation

### High-level data flow (decoder-only GPT-style)

For a sequence of token IDs $x_1, ..., x_T$:

1. **Token embedding lookup**: map IDs to vectors $E(x_t) \in \mathbb{R}^{d_{model}}$.
2. **Add position information**: add positional encoding/vector $P_t$ so order is known.
3. **Pass through $N$ Transformer blocks**. Each block has:
   - masked self-attention (tokens attend to past/current tokens)
   - feed-forward network (per-token nonlinear transform)
   - residual connections and normalization (details in Lesson 5)
4. **Linear output head**: map final hidden state to vocabulary logits.
5. **Softmax (when needed)**: convert logits to probabilities for next-token prediction.

In equations (simplified):
$$
h_t^{(0)} = E(x_t) + P_t
$$
$$
h^{(l)} = \mathrm{Block}_l(h^{(l-1)}), \quad l=1,...,N
$$
$$
z_t = W_{out} h_t^{(N)} + b_{out}
$$
$$
p(x_{t+1} \mid x_{\le t}) = \mathrm{softmax}(z_t)
$$

### Encoder-only vs decoder-only vs encoder-decoder

| Type | Main blocks | Attention visibility | Typical use | Example family (conceptual) |
|---|---|---|---|---|
| Encoder-only | Encoder blocks | Usually bidirectional (can see left and right) | Classification, embeddings, tagging | BERT-style |
| Decoder-only | Decoder-style blocks | Causal (can see left/past only) | Text generation, chat LLMs | GPT-style |
| Encoder-decoder | Encoder + decoder blocks | Encoder bidirectional; decoder causal + attends to encoder outputs | Translation, summarization, seq2seq | Original Transformer / T5-style |

The "Transformer paper" (Vaswani et al., 2017, *Attention Is All You Need*) introduced the original **encoder-decoder** Transformer for machine translation. Many modern LLMs use the **decoder-only** variant because next-token prediction scales well for generative pretraining.

### Why this architecture matters

- **Parallelism**: all positions in a training sequence can be processed at once (unlike RNN time-step recurrence).
- **Direct token-to-token paths**: attention connects distant tokens in one layer.
- **Scalable pattern**: stacking blocks and increasing width/data/compute gives a predictable way to grow model capacity.

## Worked example

### Tiny shape walkthrough (numeric)

Suppose:
- vocabulary size $V=6$
- model dimension $d_{model}=4$
- sequence length $T=3$ tokens: `["I", "love", "cats"]`

1. Token IDs (example): `[2, 5, 1]`
2. Embedding table has shape $(V, d_{model}) = (6,4)$, so selecting 3 IDs gives shape $(T, d_{model}) = (3,4)$.
3. Positional encodings also have shape $(3,4)$, so addition is elementwise: $(3,4) + (3,4) = (3,4)$.
4. A Transformer block keeps the same main shape: input $(3,4)$ -> output $(3,4)$.
5. Output projection is a matrix of shape $(d_{model}, V) = (4,6)$. For each token position:
   - $(4,) \times (4,6)$ style projection gives $(6,)$ logits.
6. Final logits tensor shape is $(T,V) = (3,6)$.

Interpretation:
- row 1 logits predict token after `I`
- row 2 logits predict token after `I love`
- row 3 logits predict token after `I love cats`

Because this is a decoder-only model, row 2 must not use information from row 3 (causal mask).

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/01_self_attention.py`

The notebook below (Lesson 2 notebook) includes a small architecture-shape demo at the top. This lesson's core code example shows the same shape logic directly:

```python
import torch

torch.manual_seed(0)
V, d_model, T = 6, 4, 3
token_ids = torch.tensor([2, 5, 1])  # "I love cats"

emb = torch.nn.Embedding(V, d_model)
pos = torch.zeros(T, d_model)  # simplified zero positions; Lesson 4 explains real encodings

x = emb(token_ids) + pos                # (T, d_model)
W_out = torch.randn(d_model, V)          # output projection
logits = x @ W_out                       # (T, V)

print("embeddings:", tuple(x.shape))
print("logits:", tuple(logits.shape))
print("logits per position (vocab scores):")
print(logits)
```

Expected shape pattern: embeddings `(3, 4)` and logits `(3, 6)`.

## Common mistakes and pitfalls

- **Confusing encoder-only and decoder-only models**: BERT-style models are not GPT-style generators by default.
- **Forgetting positional information**: attention alone does not know token order unless position is encoded.
- **Ignoring the causal mask**: decoder-only training/generation must block future-token access.
- **Thinking "Transformer" means only one architecture**: encoder-only, decoder-only, and encoder-decoder are different designs.
- **Shape blindness**: many bugs are just matrix-shape mismatches; track `(T, d_model)` and `(T, V)` carefully.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 1.

- 🟢 Label a model as encoder-only, decoder-only, or encoder-decoder given a task.
- 🟡 Compute tensor shapes through a tiny decoder-only forward pass.
- 🔴 Explain why a causal mask is required during training for next-token prediction.

## Recap

- Transformers model token relationships using attention plus feed-forward blocks.
- The original Transformer is encoder-decoder; many LLMs are decoder-only.
- Decoder-only models turn token IDs into embeddings, add position, apply masked blocks, and produce next-token logits.
- Shape tracking is a practical debugging tool for every Transformer implementation.

### Self-check questions

1. What problem did Transformers improve compared with RNNs for many sequence tasks?
2. What does a causal mask prevent?
3. What is the difference between encoder-only and decoder-only Transformers?

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- The Illustrated Transformer (Jay Alammar): https://jalammar.github.io/illustrated-transformer/
- PyTorch Transformer tutorial (official docs): https://pytorch.org/docs/stable/generated/torch.nn.Transformer.html
