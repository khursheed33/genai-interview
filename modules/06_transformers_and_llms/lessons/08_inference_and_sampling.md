# Lesson 08 — Inference & Sampling

## Why it matters

Training teaches a model parameters; **inference** is how we use those parameters to produce outputs. LLM quality in real apps depends not only on the model but also on decoding choices: context length, caching, sampling settings, and stop conditions. Understanding these lets you debug "why did it ramble?" or "why is it repetitive?" without guessing.

## Prerequisites

- [Lesson 6: Build a Mini-GPT](06_build_mini_gpt.md)
- [Module 2: Probability](../../02_math_foundations/lessons/05_probability.md)

## Key terms

- **Inference**: Running a trained model to produce predictions/outputs.
- **Context window**: The maximum number of tokens the model can consider at once.
- **KV cache**: Stored key/value tensors from previous tokens so generation does not recompute attention over the full past at every step.
- **Logits**: Unnormalized next-token scores output by the model.
- **Greedy decoding**: Always picking the highest-probability next token.
- **Temperature**: A scaling factor applied to logits before softmax; lower is more deterministic, higher is more random.
- **Top-k sampling**: Sampling only from the $k$ highest-probability tokens.
- **Top-p (nucleus) sampling**: Sampling from the smallest set of top tokens whose cumulative probability is at least $p$.
- **Stop condition**: A rule that ends generation (max tokens, end-of-sequence token, stop string).

## Intuition

At each generation step, the model proposes a probability distribution over the next token. Decoding is the policy for choosing from that distribution.

- **Greedy** is like always choosing the most common next word: safe but can be repetitive.
- **Temperature** is like adjusting randomness: low temperature sharpens choices, high temperature spreads them out.
- **Top-k / top-p** limit choices to a plausible shortlist so randomness does not go off the rails.

The KV cache is a speed optimization: when generating token-by-token, keep past attention keys/values instead of recomputing them.

## Formal explanation

Given logits $z_1,...,z_V$ for the next token:

### Temperature softmax

$$
p_i = \frac{\exp(z_i / T_{temp})}{\sum_j \exp(z_j / T_{temp})}
$$

- $T_{temp} \to 0^+$: approaches greedy/argmax behavior
- $T_{temp}=1$: original distribution
- higher $T_{temp}$: flatter distribution (more randomness)

### Top-k

Keep only the largest $k$ logits, set others to $-\infty$, renormalize with softmax, then sample.

### Top-p (nucleus)

Sort tokens by probability descending. Find smallest set $S$ such that $\sum_{i\in S} p_i \ge p$. Renormalize over $S$ and sample.

### KV cache (why it helps)

Without cache, generating $n$ tokens can repeatedly recompute attention over growing prefixes. With KV cache, at step $t$ you reuse cached $K_{<t}, V_{<t}$ and compute only the new token's Q/K/V contribution. This reduces redundant work during autoregressive inference.

## Worked example

Suppose logits for 4 tokens `[A, B, C, D]` are `[2.0, 1.0, 0.5, -1.0]`.

### A) Greedy
Highest logit is `A` (2.0), so greedy picks **A** every time.

### B) Temperature = 1
Softmax probabilities:
- $e^{2.0}=7.389$
- $e^{1.0}=2.718$
- $e^{0.5}=1.649$
- $e^{-1.0}=0.368$
- sum $=12.124$

Probabilities:
- A = 0.6095
- B = 0.2242
- C = 0.1360
- D = 0.0303

### C) Temperature = 0.5 (sharper)
Scaled logits = `[4.0, 2.0, 1.0, -2.0]`
- exponentials: 54.598, 7.389, 2.718, 0.135, sum 64.840
- probs: A=0.8420, B=0.1140, C=0.0419, D=0.0021

More confident.

### D) Temperature = 1.5 (flatter)
Scaled logits = `[1.333, 0.667, 0.333, -0.667]`
- exponentials: 3.793, 1.948, 1.395, 0.513, sum 7.649
- probs: A=0.4959, B=0.2547, C=0.1824, D=0.0671

More random.

### E) Top-k example ($k=2$, $T_{temp}=1$)
Keep A,B only: `[2.0, 1.0]` -> renormalized probs:
- A = $e^2/(e^2+e^1)=7.389/10.107=0.7311$
- B = 0.2689

### F) Top-p example ($p=0.8$, $T_{temp}=1$)
Sorted probs: A 0.6095, B 0.2242, C 0.1360, D 0.0303
Cumulative: A 0.6095 (not enough), A+B 0.8337 (>=0.8) -> keep A,B. Same set as top-k=2 here.

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/06_sampling.py`

```python
import torch

logits = torch.tensor([2.0, 1.0, 0.5, -1.0])
probs = torch.softmax(logits / 0.8, dim=-1)
next_id = torch.multinomial(probs, num_samples=1)
print(probs, next_id)
```

The notebook simulates greedy, temperature, top-k, and top-p with a fixed seed.

## Common mistakes and pitfalls

- **Confusing temperature with top-p**: temperature reshapes the whole distribution; top-p truncates it.
- **Setting temperature too high**: outputs become incoherent/noisy.
- **Setting top-k/top-p too small**: outputs become repetitive or stuck.
- **No stop condition**: generation can ramble forever.
- **Ignoring context window limits**: long prompts/conversations can exceed the model's usable context.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 8.

- 🟢 Compute softmax probabilities from logits by hand.
- 🟡 Recalculate probabilities with temperature 0.5 and 2.0.
- 🔴 Explain when to prefer top-p over greedy decoding.

## Recap

- Inference generates tokens by repeatedly choosing from next-token distributions.
- Greedy is deterministic; temperature/top-k/top-p control randomness and diversity.
- KV cache speeds up autoregressive generation by reusing past attention state.
- Stop conditions and context window limits are practical production concerns.

### Self-check questions

1. What happens to probabilities when temperature decreases?
2. How is top-p different from top-k?
3. Why does a KV cache help during generation?

## Further reading

- Holtzman et al. (2019), *The Curious Case of Neural Text Degeneration* (nucleus/top-p): https://arxiv.org/abs/1904.09751
- Hugging Face generation docs (conceptual reference): https://huggingface.co/docs/transformers/generation_strategies
- Karpathy, *nanoGPT* generation code: https://github.com/karpathy/nanoGPT
