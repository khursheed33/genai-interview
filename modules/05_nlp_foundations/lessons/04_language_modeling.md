# Lesson 04 — Language Modeling

## Why it matters

Many NLP tasks can be framed as predicting text. A **language model** learns how likely a sequence of tokens is, or what token comes next. This is the core training objective behind modern LLMs: predict the next token repeatedly. Understanding language modeling also gives you **perplexity**, a standard way to evaluate probabilistic text models.

## Prerequisites

- [Lesson 2: Tokenization: BPE & WordPiece](02_tokenization_bpe_wordpiece.md)
- [Lesson 3: Embeddings: Word2Vec & GloVe](03_embeddings_word2vec_glove.md)
- [Module 2: Probability](../../02_math_foundations/lessons/05_probability.md)
- [Module 2: Information Theory](../../02_math_foundations/lessons/07_information_theory.md)

## Key terms

- **Language model (LM)**: A model that assigns probabilities to token sequences or predicts the next token.
- **Next-token prediction**: The task of predicting $P(w_t \mid w_{<t})$, the probability of the next token given previous tokens.
- **Sequence**: An ordered list of tokens.
- **N-gram**: A contiguous sequence of $n$ tokens.
- **Unigram/Bigram/Trigram**: An n-gram of size 1, 2, or 3.
- **N-gram language model**: A language model that approximates next-token probability using only the previous $n-1$ tokens.
- **Markov assumption**: The approximation that the next token depends only on a limited recent context.
- **Maximum likelihood estimate (MLE)**: A probability estimate computed from observed counts (count / total).
- **Smoothing**: Adjusting count-based probabilities so unseen events do not get probability zero.
- **Laplace smoothing**: Add-1 smoothing: add 1 to counts to avoid zero probabilities.
- **Perplexity**: A metric for language models; lower means the model is less "surprised" by the text.
- **Cross-entropy loss**: A loss measuring how well predicted probabilities match true next tokens (also used in Module 4 classifiers).
- **Neural language model**: A language model that uses neural networks to map context to next-token probabilities.

## Intuition

If you read "The cat sat on the ___", you expect "mat" or "floor" more than "banana". A language model turns this intuition into probabilities.

An n-gram model does this by counting: after "on the", how often did we see "mat"? A neural model does it by learning patterns in vector space: similar contexts produce similar predictions, even if the exact phrase was rare.

Perplexity can be thought of as the model's average "branching factor." A perplexity of 4 means the model is about as uncertain as choosing uniformly among 4 equally likely next tokens.

## Formal explanation

### Chain rule of probability

A language model assigns probability to a sequence $w_1,...,w_T$ by the chain rule:
$$
P(w_1,...,w_T)=\prod_{t=1}^{T} P(w_t \mid w_1,...,w_{t-1})
$$

### N-gram approximation

A bigram model uses the Markov assumption:
$$
P(w_t \mid w_1,...,w_{t-1}) \approx P(w_t \mid w_{t-1})
$$

Maximum likelihood estimate from counts:
$$
P(w_t \mid w_{t-1}) = \frac{count(w_{t-1}, w_t)}{count(w_{t-1})}
$$

### Laplace smoothing

If a bigram never appeared, MLE gives probability 0, which makes an entire sentence probability 0. Laplace smoothing fixes this:
$$
P_{add1}(w_t \mid w_{t-1}) = \frac{count(w_{t-1}, w_t) + 1}{count(w_{t-1}) + V}
$$
where $V$ is the vocabulary size.

### Perplexity

For a sequence of $N$ predicted tokens with model probabilities $p_1,...,p_N$ for the true tokens:
$$
\mathrm{PP} = \exp\left(-\frac{1}{N}\sum_{i=1}^{N}\log p_i\right)
$$

This is the exponential of average cross-entropy. Lower perplexity is better (on comparable data/tokenization).

## Worked example

Tiny corpus (with start/end markers `<s>`, `</s>`):
- `<s> i like cats </s>`
- `<s> i like dogs </s>`
- `<s> you like cats </s>`

Vocabulary $V$ = {`<s>`, `i`, `you`, `like`, `cats`, `dogs`, `</s>`}, so $|V|=7$.

Count bigrams starting from `like`:
- `like cats`: 2
- `like dogs`: 1
- total times `like` appears as previous token: 3

MLE:
- $P(cats\mid like)=2/3\approx 0.667$
- $P(dogs\mid like)=1/3\approx 0.333$
- $P(i\mid like)=0/3=0$

Laplace-smoothed:
$$
P_{add1}(cats\mid like)=\frac{2+1}{3+7}=\frac{3}{10}=0.3
$$
$$
P_{add1}(dogs\mid like)=\frac{1+1}{10}=\frac{2}{10}=0.2
$$
$$
P_{add1}(i\mid like)=\frac{0+1}{10}=0.1
$$

Now compute perplexity for the next-token predictions on `<s> i like cats </s>` (predict 4 tokens: `i`, `like`, `cats`, `</s>`). Use smoothed probabilities from this corpus:

- $P(i\mid <s>)=(2+1)/(3+7)=0.3$
- $P(like\mid i)=(2+1)/(2+7)=3/9\approx 0.3333$
- $P(cats\mid like)=0.3$
- $P(</s>\mid cats)=(2+1)/(2+7)=0.3333$

Average negative log-probability:
$$
-\frac{1}{4}(\log 0.3 + \log 0.3333 + \log 0.3 + \log 0.3333)
$$
$$
= -\frac{1}{4}(-1.2040 -1.0986 -1.2040 -1.0986)=\frac{4.6052}{4}=1.1513
$$

Perplexity:
$$
PP = e^{1.1513} \approx 3.162
$$

Interpretation: the model is as uncertain as choosing among ~3.16 equally likely tokens on average.

## Code example

Run: `python modules/05_nlp_foundations/notebooks/04_language_modeling.py`

```python
from collections import Counter

corpus = ["<s> i like cats </s>", "<s> i like dogs </s>", "<s> you like cats </s>"]
bigrams = Counter()
unigrams = Counter()
for sent in corpus:
    toks = sent.split()
    for a, b in zip(toks[:-1], toks[1:]):
        unigrams[a] += 1
        bigrams[(a, b)] += 1

V = len(set(" ".join(corpus).split()))
p = (bigrams[("like", "cats")] + 1) / (unigrams["like"] + V)
print("P_add1(cats|like)=", p)
```

## Common mistakes and pitfalls

- **Zero probabilities**: unsmoothed n-gram models break on unseen n-grams.
- **Confusing low perplexity with truth**: perplexity measures fit to token distribution, not factual correctness.
- **Comparing perplexity across different tokenizers/vocabularies**: the unit of prediction changes.
- **Data leakage**: evaluating perplexity on training text gives an overly optimistic score.
- **Context limits**: n-gram models cannot use long-range context ("The keys that were on the table ___").

## Practice

See [exercises/05_exercises.md](../exercises/05_exercises.md) — Lesson 4.

- 🟢 Compute unsmoothed and add-1 smoothed bigram probabilities from a tiny corpus.
- 🟡 Compute perplexity for a short sentence using your bigram model.
- 🔴 Train a tiny neural next-character model (PyTorch) on a synthetic string and sample from it.

## Recap

- Language models assign probabilities to sequences via next-token prediction.
- N-gram models use count-based probabilities with a limited context window.
- Smoothing prevents zero-probability failures on unseen n-grams.
- Perplexity is the exponential of average cross-entropy; lower is better on comparable setups.

### Self-check questions

1. What does the Markov assumption assume in a bigram model?
2. Why does an unseen n-gram cause problems for unsmoothed MLE?
3. Does lower perplexity guarantee factual answers? Why or why not?

## Further reading

- Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft), N-gram Language Models: https://web.stanford.edu/~jurafsky/slp3/
- Jurafsky & Martin, Neural Networks and Neural LMs chapter (draft): https://web.stanford.edu/~jurafsky/slp3/
