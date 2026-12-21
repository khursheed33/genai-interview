# Lesson 07 — Pretraining & Scaling

## Why it matters

The mini-GPT in Lesson 6 teaches the mechanism. Real LLMs become useful because of **pretraining at scale**: huge datasets, many parameters, and lots of compute. You do not need to train a frontier model to reason well about LLMs, but you do need to understand what pretraining optimizes, why scale matters, and what the compute/cost tradeoffs look like.

## Prerequisites

- [Lesson 6: Build a Mini-GPT](06_build_mini_gpt.md)
- [Module 2: Information Theory](../../02_math_foundations/lessons/07_information_theory.md)

## Key terms

- **Pretraining**: The initial large-scale training phase where a model learns general patterns from broad data.
- **Next-token prediction**: The self-supervised objective of predicting the next token in a sequence.
- **Self-supervised learning**: Learning from labels derived automatically from the data itself (e.g., next token).
- **Corpus**: A collection of text used for training or evaluation.
- **Token budget**: The number of training tokens used during pretraining.
- **Scaling laws**: Empirical relationships describing how loss/performance changes with model size, data, and compute.
- **Chinchilla-style scaling intuition**: For a fixed compute budget, model size and training tokens should be balanced; many models were historically undertrained on tokens.
- **Compute budget**: The amount of compute available for training (often approximated in FLOPs).
- **FLOPs**: Floating-point operations; a rough measure of compute work.
- **Parameter count**: The number of learned weights in a model.

## Intuition

Pretraining is like making a model read a massive amount of text and constantly play: "what comes next?" This sounds simple, but to do well it must learn grammar, facts, coding patterns, and reasoning patterns statistically.

Scaling matters because bigger models can represent more patterns, and more data gives better evidence for those patterns. But compute is finite. The key practical question is not "how big can we make the model?" but "for this compute budget, what balance of model size and tokens works best?"

## Formal explanation

### Pretraining objective

For a token sequence $x_1,...,x_T$, decoder-only pretraining minimizes negative log-likelihood:

$$
\mathcal{L}(\theta) = - \sum_{t=1}^{T} \log p_\theta(x_t \mid x_{<t})
$$

No human labels are required because the "label" is the next token already present in the text.

### Why pretraining creates broad capabilities

A single next-token objective forces the model to learn many regularities:
- syntax and style
- factual associations
- code structure
- long-range context patterns (within limits)

But it learns statistical patterns, not guaranteed truth.

### Scaling intuition (Chinchilla-style)

DeepMind's Chinchilla paper (Hoffmann et al., 2022) showed that many large models were undertrained relative to their size. The practical intuition:

- If you make a model bigger but do not train on enough tokens, you waste capacity.
- If you train a tiny model on tons of tokens, you waste data/compute because capacity saturates.
- Under a fixed compute budget, there is a **balanced** region of model size and token count.

A rough training-compute heuristic often used for dense Transformer LLMs is:

$$
C \approx 6 \times N \times D
$$

where $C$ is compute (FLOPs), $N$ is parameter count, and $D$ is number of training tokens. This is an approximation, not an exact accounting rule.

## Worked example

### Example 1: token/compute tradeoff (numeric)

Assume compute budget $C = 6 \times 10^{20}$ FLOPs (toy number for arithmetic).

Using $C \approx 6ND$:
- if $N = 1\text{B}$ parameters, then $D = C/(6N) = (6\times10^{20})/(6\times10^9) = 10^{11}$ tokens (100B)
- if $N = 10\text{B}$ parameters, then $D = 10^{10}$ tokens (10B)
- if $N = 100\text{M}$ parameters, then $D = 10^{12}$ tokens (1T)

Same compute budget, very different balance.

### Example 2: "can we train this on a laptop?"

Suppose you wanted to train a 1B-parameter model on 100B tokens:
$C \approx 6 * 10^9 * 10^{11} = 6 * 10^{20}$ FLOPs.

Even at a sustained $10^{12}$ FLOPs/sec (optimistic for sustained training on a laptop), that is:
$6\times10^{20} / 10^{12} = 6\times10^8$ seconds $\approx 19$ years.

This is why local learning focuses on **running**, **fine-tuning small models**, or **training tiny models**, not full pretraining of large LLMs.

### Example 3: Chinchilla-style balance intuition

The key lesson from Chinchilla is not a single magic number; it is the ratio mindset. A larger model usually needs proportionally more tokens. This is why dataset quality and token budget are as important as parameter count.

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/07_scaling_calculator.py`

```python
def tokens_for_compute(flops_budget, params):
    return flops_budget / (6 * params)

C = 6e20
for n in [1e8, 1e9, 1e10]:
    d = tokens_for_compute(C, n)
    print(n, "params ->", d, "tokens")
```

The notebook prints a small table and a laptop-feasibility reality check.

## Common mistakes and pitfalls

- **Confusing parameter count with training data size**: both matter.
- **Assuming bigger is always better**: undertrained big models can lose to smaller well-trained ones.
- **Taking FLOP formulas as exact**: $6ND$ is a useful approximation, not a full hardware/accounting model.
- **Ignoring data quality**: duplicate, noisy, or biased data affects model behavior.
- **Thinking pretraining equals alignment**: pretraining teaches next-token prediction; instruction tuning/alignment come later (Module 8 preview).

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 7.

- 🟢 Compute token budget from a compute budget and parameter count.
- 🟡 Compare two model-size choices under the same compute budget.
- 🔴 Explain in plain language why local full pretraining of a 7B LLM is unrealistic.

## Recap

- Pretraining optimizes next-token prediction on large corpora (self-supervised learning).
- Scaling involves balancing parameters, tokens, and compute.
- Chinchilla-style intuition: many models need more training tokens relative to size.
- Rough compute math explains why local full pretraining is impractical.

### Self-check questions

1. What is the pretraining objective for a decoder-only LLM?
2. What does $C \approx 6ND$ estimate?
3. Why can a smaller well-trained model outperform a larger undertrained one?

## Further reading

- Kaplan et al. (2020), *Scaling Laws for Neural Language Models*: https://arxiv.org/abs/2001.08361
- Hoffmann et al. (2022), *Training Compute-Optimal Large Language Models* (Chinchilla): https://arxiv.org/abs/2203.15556
- Touvron et al. (2023), *Llama 2* (practical model/training report example): https://arxiv.org/abs/2307.09288
