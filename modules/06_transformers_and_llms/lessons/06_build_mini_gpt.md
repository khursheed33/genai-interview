# Lesson 06 — Build a Mini-GPT

## Why it matters

The best way to understand a decoder-only LLM is to build a tiny one end-to-end. A mini-GPT makes the abstract pieces concrete: token IDs, embeddings, causal self-attention, Transformer blocks, cross-entropy loss, training, and generation all show up in one small program you can run locally.

## Prerequisites

- [Lesson 5: Building Blocks](05_building_blocks.md)
- [Module 4: PyTorch Fundamentals](../../04_deep_learning_fundamentals/lessons/07_pytorch_fundamentals.md)
- [Module 4: Training Diagnostics](../../04_deep_learning_fundamentals/lessons/10_training_diagnostics.md)

## Key terms

- **GPT (Generative Pre-trained Transformer)**: A decoder-only Transformer trained to predict the next token.
- **Decoder-only Transformer**: A Transformer stack that uses causal self-attention so each position only sees past/current positions.
- **Character-level tokenizer**: A tokenizer that maps each character to an integer ID.
- **Vocabulary**: The set of tokens the model knows and their IDs.
- **Block size (context length)**: The maximum number of tokens the model sees at once.
- **Next-token prediction**: The training task of predicting token $x_{t+1}$ from tokens $x_{\le t}$.
- **Cross-entropy loss**: A loss that measures how wrong the predicted probability distribution is for the true next token.
- **Autoregressive generation**: Generating text one token at a time, feeding generated tokens back into the model.
- **Overfitting**: When a model memorizes training data patterns too specifically and fails to generalize; on a tiny repeated corpus we may intentionally see memorization.

## Intuition

A mini-GPT is a next-token machine. If it sees `To be, or not to`, it should assign high probability to the next character ` ` or `b` depending on the training text.

Training works by showing the model many overlapping windows of text:
- input: `To be, or not t`
- target: `o be, or not to`

The same network is used at every position. The causal mask ensures position 5 cannot peek at position 6's answer. After training, generation is just repeated next-token prediction.

## Formal explanation

Given token IDs $x_1,...,x_T$ inside a block of size $T$:

1. Embed tokens and positions:
$$
h_t^{(0)} = E_{tok}(x_t) + E_{pos}(t)
$$
2. Apply $L$ decoder blocks with causal self-attention:
$$
h^{(l)} = \mathrm{Block}_l(h^{(l-1)})
$$
3. Produce logits over vocabulary $V$:
$$
z_t = W_{out} h_t^{(L)}, \quad z_t \in \mathbb{R}^{|V|}
$$
4. Train with next-token cross-entropy:
$$
\mathcal{L} = -\frac{1}{T}\sum_{t=1}^{T} \log p_\theta(x_{t+1}\mid x_{\le t})
$$

For a batch of sequences, we average loss over all batch positions.

### Why this is "GPT-style"

- **Decoder-only**: no encoder.
- **Causal mask**: no future access.
- **Autoregressive objective**: predict next token.

This is the same core training idea used by large LLMs, but our model is tiny and trained on a tiny inline corpus for learning.

## Worked example

Tiny corpus: `"hello"`  
Characters/vocab: `h, e, l, o` -> IDs `0,1,2,3` (example mapping)  
Block size = 4

One training window:
- input IDs: `[h, e, l, l] = [0,1,2,2]`
- target IDs: `[e, l, l, o] = [1,2,2,3]`

At position 1 (`h`), target is `e`.  
At position 2 (`h,e`), target is `l`.  
At position 3 (`h,e,l`), target is `l`.  
At position 4 (`h,e,l,l`), target is `o`.

If the model predicts probabilities for the first position as:
`[h:0.1, e:0.6, l:0.2, o:0.1]`, then loss contribution is $-\log(0.6)=0.5108$.

If it predicted the correct token with probability 0.9, loss would be $-\log(0.9)=0.1054$ (better).

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/05_mini_gpt.py`

The notebook trains a tiny char-level mini-GPT on an inline corpus and generates a short sample.

```python
# Core training idea (simplified)
logits = model(x)                 # (B, T, V)
loss = F.cross_entropy(
    logits.view(-1, vocab_size),  # (B*T, V)
    y.view(-1)                    # (B*T,)
)
loss.backward()
optimizer.step()
```

The full notebook includes the tokenizer, model, training loop, and generation.

## Common mistakes and pitfalls

- **Target shift bug**: targets must be inputs shifted by one token.
- **Missing causal mask**: the model will cheat during training and fail at autoregressive generation.
- **Shape confusion**: logits are `(B,T,V)` before flattening for cross-entropy.
- **Too-big model for demo**: large settings are slow and unnecessary; keep this mini-GPT tiny.
- **Overreading tiny outputs**: a tiny model trained on a tiny corpus memorizes patterns; it is not a general-purpose assistant.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 6.

- 🟢 Create input/target pairs for a 5-character string and block size 4.
- 🟡 Change block size or embedding size and predict the effect on parameter count/speed.
- 🔴 Add one more Transformer block and compare training loss/generation quality.

## Recap

- A mini-GPT is a decoder-only Transformer trained with next-token cross-entropy.
- The causal mask is essential for correct autoregressive training.
- Tiny char-level models are perfect for learning the full pipeline locally.
- Training and generation use the same model; generation feeds predictions back as input.

### Self-check questions

1. Why are targets the input sequence shifted by one?
2. What does the causal mask prevent?
3. Why is a tiny overfitted mini-GPT still useful for learning?

## Further reading

- Radford et al. (2018), *Improving Language Understanding by Generative Pre-Training* (GPT-1): https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf
- Karpathy, *nanoGPT* (reference implementation): https://github.com/karpathy/nanoGPT
- PyTorch Transformer modules docs: https://pytorch.org/docs/stable/nn.html
