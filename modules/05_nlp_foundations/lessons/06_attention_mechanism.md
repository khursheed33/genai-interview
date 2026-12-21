# Lesson 06 — Attention Mechanism

## Why it matters

Basic seq2seq compresses an entire input into one context vector, which loses detail for long or information-dense sequences. The **attention mechanism** lets the decoder look at all encoder hidden states and decide, at each output step, which input positions matter most. Attention is the key bridge from RNN seq2seq models to Transformers (Module 6), where self-attention becomes the main computation.

## Prerequisites

- [Lesson 5: Sequence-to-Sequence](05_sequence_to_sequence.md)
- [Module 2: Linear Algebra Vectors & Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)
- [Module 4: RNNs, LSTM, GRU](../../04_deep_learning_fundamentals/lessons/09_rnns_lstm_gru.md)

## Key terms

- **Attention mechanism**: A method that computes a weighted combination of input representations, where the weights indicate how relevant each input is for the current step.
- **Attention weight**: The normalized score assigned to an input position; weights are non-negative and sum to 1.
- **Alignment**: The correspondence between an output position and relevant input positions (e.g., which source word a translated word aligns to).
- **Alignment score**: An unnormalized relevance score between a decoder state and an encoder state.
- **Query**: The vector representing "what the current step is looking for."
- **Key**: The vector representing "what an input position offers" for matching.
- **Value**: The vector representing the information content to be aggregated.
- **Context vector (attention context)**: The weighted sum of value vectors produced by attention for one decoding step.
- **Softmax**: A function that converts a vector of real scores into positive weights that sum to 1.
- **Bahdanau attention**: An additive attention mechanism that computes alignment scores with a small feedforward network.
- **Luong attention**: A family of attention scoring functions (dot, general, concat) commonly used with seq2seq models.
- **Self-attention**: An attention variant where queries, keys, and values come from the same sequence. This is a **preview**; it is fully taught in [Module 6: Transformers & LLMs](../../06_transformers_and_llms/README.md).

## Intuition

When translating "the black cat" to French, while generating "chat" the model should focus on "cat", not equally on every word. Attention gives the model a soft spotlight.

Instead of forcing the decoder to use one fixed summary vector, attention provides:
- a score for each input position ("how relevant is this word now?"),
- normalized weights (the spotlight distribution),
- a custom context vector for the current output step.

This is like searching notes: the query is your current question, keys are labels on notes, and values are the note contents. You retrieve a weighted mix of the most relevant notes.

## Formal explanation

### Attention as weighted retrieval

At decoder step $t$, let the decoder state be $s_t$ (the **query**). Let encoder hidden states be $h_1,...,h_m$ (used as **keys** and also often as **values**).

1. **Score** each encoder position:
$$
e_{t,i} = score(s_t, h_i)
$$

2. **Normalize** scores into attention weights:
$$
\alpha_{t,i} = \frac{\exp(e_{t,i})}{\sum_{j=1}^{m}\exp(e_{t,j})}, \qquad \sum_{i=1}^{m}\alpha_{t,i}=1
$$

3. **Aggregate** values into a context vector:
$$
c_t = \sum_{i=1}^{m} \alpha_{t,i} h_i
$$

The decoder then uses $c_t$ (along with its state and previous token) to predict the next output.

### Bahdanau (additive) attention

Bahdanau attention computes scores with a learned additive function:
$$
e_{t,i} = v_a^T \tanh(W_s s_{t-1} + W_h h_i)
$$
where $v_a, W_s, W_h$ are learned parameters. It is flexible and was influential in early neural machine translation.

### Luong (multiplicative/dot-family) attention

Luong attention uses simpler scoring functions, for example:
- **dot**: $score(s_t,h_i)=s_t^T h_i$
- **general**: $score(s_t,h_i)=s_t^T W_a h_i$
- **concat**: $v_a^T \tanh(W_a[s_t;h_i])$

Dot/general scores are efficient and connect directly to the scaled dot-product attention used in Transformers.

### Bridge to Transformers (preview only)

Transformers replace recurrent encoders/decoders with **self-attention**, where each token attends to other tokens in the same sequence using query/key/value projections. The core mechanics (scores -> softmax weights -> weighted sum) are the same as here. We define and implement self-attention fully in [Module 6](../../06_transformers_and_llms/README.md); for now, treat this as a preview.

## Worked example

Suppose a decoder is generating a translation and has query $s_t=[1, 0]$. Encoder states (keys/values) are:

| input token | $h_i$ |
|---|---|
| cat | [1, 0] |
| eats | [0.2, 0.1] |
| fish | [0, 1] |

Use dot-product scores $e_{t,i}=s_t \cdot h_i$:

- $e_{cat}= [1,0]\cdot[1,0] = 1$
- $e_{eats}=[1,0]\cdot[0.2,0.1] = 0.2$
- $e_{fish}=[1,0]\cdot[0,1] = 0$

Softmax weights:
$$
\alpha_{cat}=\frac{e^1}{e^1+e^{0.2}+e^0}=\frac{2.7183}{2.7183+1.2214+1.0}=\frac{2.7183}{4.9397}=0.5502
$$
$$
\alpha_{eats}=\frac{1.2214}{4.9397}=0.2473, \qquad \alpha_{fish}=\frac{1.0}{4.9397}=0.2024
$$

Check sum: $0.5502 + 0.2473 + 0.2024 = 0.9999 \approx 1.0$.

Context vector:
$$
c_t = 0.5502[1,0] + 0.2473[0.2,0.1] + 0.2024[0,1]
$$
$$
= [0.5502,0] + [0.0495,0.0247] + [0,0.2024] = [0.5997, 0.2271]
$$

The result is closest to "cat" because attention assigned it the largest weight.

## Code example

Run: `python modules/05_nlp_foundations/notebooks/06_attention_demo.py`

```python
import numpy as np

query = np.array([1.0, 0.0])                 # decoder state
keys = np.array([[1.0, 0.0],                  # cat
                 [0.2, 0.1],                  # eats
                 [0.0, 1.0]])                 # fish
values = keys

scores = keys @ query                         # dot-product alignment scores
weights = np.exp(scores) / np.exp(scores).sum()  # softmax
context = weights @ values                    # weighted sum
print("scores:", scores)
print("weights:", weights, "sum:", weights.sum())
print("context:", context)
```

## Common mistakes and pitfalls

- **Confusing attention weights with model explanations**: weights are useful signals but are not always faithful causal explanations.
- **Forgetting the softmax**: raw scores are not attention weights; softmax makes them positive and sum to 1.
- **Shape errors**: query/key dimensions must be compatible for the chosen score function.
- **Assuming attention removes all bottlenecks**: it helps access input states, but compute/memory costs grow with sequence length.
- **Mixing up attention and self-attention**: in this lesson the decoder attends to encoder states; self-attention (Module 6) attends within a sequence.

## Practice

See [exercises/05_exercises.md](../exercises/05_exercises.md) — Lesson 6.

- 🟢 Compute dot-product scores and softmax attention weights by hand for a 3-token input.
- 🟡 Change the query in the notebook and explain how the attention distribution shifts.
- 🔴 Implement a tiny Luong "general" score ($s^T W h$) with a small matrix $W$ and compare to dot-product attention.

## Recap

- Attention computes relevance scores, normalizes them with softmax, and returns a weighted sum of values.
- Attention weights form an alignment distribution over input positions.
- Bahdanau attention uses an additive scorer; Luong attention uses dot/general/concat scorers.
- This mechanism is the conceptual bridge to Transformer self-attention (Module 6 preview).

### Self-check questions

1. Why must attention weights sum to 1?
2. What is the role of the query vector?
3. How does attention improve on a single fixed context vector?

## Further reading

- Bahdanau, Cho, Bengio (2014), *Neural Machine Translation by Jointly Learning to Align and Translate*: https://arxiv.org/abs/1409.0473
- Luong, Pham, Manning (2015), *Effective Approaches to Attention-based Neural Machine Translation*: https://arxiv.org/abs/1508.04025
- Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft), attention/transformer chapters: https://web.stanford.edu/~jurafsky/slp3/
