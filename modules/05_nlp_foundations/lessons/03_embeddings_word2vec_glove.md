# Lesson 03 — Embeddings: Word2Vec & GloVe

## Why it matters

Tokenization gives us token IDs, but IDs are arbitrary: "cat" (ID 42) is not mathematically "close" to "dog" (ID 91). Models need a representation where similar words have similar numerical patterns. **Word embeddings** map tokens to dense vectors that capture semantic relationships, enabling similarity search, better classifiers, and the input representations used by neural NLP models.

## Prerequisites

- [Lesson 2: Tokenization: BPE & WordPiece](02_tokenization_bpe_wordpiece.md)
- [Module 1: Vectorization and Performance](../../01_python_for_ai/lessons/02_vectorization_and_performance.md)
- [Module 2: Linear Algebra Vectors & Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **One-hot encoding**: A vector representation where one position is 1 and all others are 0; it identifies a token but encodes no similarity.
- **Sparse vector**: A vector mostly filled with zeros (one-hot and many bag-of-words vectors are sparse).
- **Dense vector**: A vector whose values are mostly non-zero real numbers.
- **Embedding**: A dense vector representation of an item (word, token, sentence, etc.) in a continuous space.
- **Embedding dimension**: The length of an embedding vector (e.g., 50, 100, 768).
- **Distributional semantics**: The idea that words appearing in similar contexts tend to have similar meanings.
- **Word2Vec**: A family of neural models (Skip-gram and CBOW) that learn word embeddings from context windows.
- **Skip-gram**: A Word2Vec objective that predicts surrounding context words given a center word.
- **CBOW (Continuous Bag of Words)**: A Word2Vec objective that predicts a center word from surrounding context words.
- **Context window**: The neighboring words around a target word within a fixed size.
- **GloVe (Global Vectors)**: An embedding method that learns vectors from global word co-occurrence statistics.
- **Co-occurrence matrix**: A matrix counting how often words appear near each other in a corpus.
- **Cosine similarity**: A similarity measure between two vectors based on the cosine of the angle between them.
- **Semantic similarity**: A measure of how close two pieces of text are in meaning.

## Intuition

If you see the sentences "I fed my cat" and "I fed my dog" many times, the words "cat" and "dog" appear in similar contexts. Distributional semantics turns this into geometry: place "cat" and "dog" as nearby points in a vector space.

A useful mental picture:

```text
          animal-ish
             ^
      cat *  |  * dog
             |
   car *     |      * truck
             +----------------> vehicle-ish
```

The coordinates are not hand-designed; they are learned from data. Good embeddings make "king - man + woman ≈ queen"-style analogies sometimes emerge, but such analogies are not guaranteed and can reflect data biases.

## Formal explanation

### From one-hot to dense embeddings

For a vocabulary of size $V$, one-hot vector for word $i$ is $e_i \in \mathbb{R}^V$ with a 1 at position $i$.

Problems:
- dimension grows with vocabulary ($V$ can be 50k+)
- every pair of different words has cosine similarity 0 (no meaning encoded)

An **embedding matrix** $E \in \mathbb{R}^{V \times d}$ maps token $i$ to row $E_i \in \mathbb{R}^d$, where $d \ll V$.

### Word2Vec

Word2Vec trains a small neural model on local context windows.

- **CBOW**: input = context words, predict center word.
- **Skip-gram**: input = center word, predict context words.

For a center word $w_t$ and window size $m$, skip-gram maximizes (conceptually):
$$
\sum_t \sum_{-m \le j \le m, j \ne 0} \log P(w_{t+j} \mid w_t)
$$

The learned vectors capture distributional patterns. In practice, training uses efficiencies like negative sampling (not implemented here).

### GloVe

GloVe starts from a global co-occurrence matrix $X$, where $X_{ij}$ counts how often word $j$ appears in the context of word $i$. It learns vectors $w_i, \tilde{w}_j$ and biases such that:
$$
w_i^T \tilde{w}_j + b_i + \tilde{b}_j \approx \log(X_{ij})
$$

Intuition: ratios of co-occurrences encode meaning; the vector dot product is trained to reflect co-occurrence statistics.

### Cosine similarity

For vectors $a, b$:
$$
\cos(a,b)=\frac{a \cdot b}{\|a\|\,\|b\|}
$$

- $1$ means same direction (very similar)
- $0$ means orthogonal (unrelated in this geometry)
- $-1$ means opposite direction

## Worked example

Use tiny 3-dimensional hand-built embeddings (toy, not trained):

| word | vector |
|---|---|
| cat | [0.90, 0.80, 0.10] |
| dog | [0.85, 0.75, 0.15] |
| car | [0.10, 0.20, 0.95] |
| truck | [0.15, 0.25, 0.90] |

Compute cosine similarity for cat and dog:

$$
a\cdot b = 0.90*0.85 + 0.80*0.75 + 0.10*0.15 = 0.765 + 0.600 + 0.015 = 1.38
$$

$$
\|a\| = \sqrt{0.90^2 + 0.80^2 + 0.10^2} = \sqrt{0.81 + 0.64 + 0.01} = \sqrt{1.46} \approx 1.2083
$$

$$
\|b\| = \sqrt{0.85^2 + 0.75^2 + 0.15^2} = \sqrt{0.7225 + 0.5625 + 0.0225} = \sqrt{1.3075} \approx 1.1435
$$

$$
\cos(cat,dog)=\frac{1.38}{1.2083*1.1435} \approx \frac{1.38}{1.3817} \approx 0.999
$$

Cat and dog are nearly the same direction. Cat and car will be much smaller because the first two dimensions conflict with the third.

## Code example

Run: `python modules/05_nlp_foundations/notebooks/03_embeddings.py`

```python
import numpy as np

emb = {
    "cat": np.array([0.90, 0.80, 0.10]),
    "dog": np.array([0.85, 0.75, 0.15]),
    "car": np.array([0.10, 0.20, 0.95]),
}

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

print(cosine(emb["cat"], emb["dog"]))
print(cosine(emb["cat"], emb["car"]))
```

## Common mistakes and pitfalls

- **Treating embedding dimensions as human-interpretable features**: individual coordinates usually have no simple meaning.
- **Assuming cosine similarity means truth**: embeddings reflect corpus patterns and biases, not factual correctness.
- **Ignoring domain mismatch**: embeddings trained on news may perform poorly on medical or legal text.
- **OOV words with static embeddings**: classic Word2Vec/GloVe have fixed vocabularies; unseen words need subwords or fallback strategies.
- **Confusing static embeddings with contextual embeddings**: Word2Vec/GloVe give one vector per word type; modern Transformers produce context-dependent vectors (Module 6).

## Practice

See [exercises/05_exercises.md](../exercises/05_exercises.md) — Lesson 3.

- 🟢 Compute cosine similarity by hand for two vectors.
- 🟡 Build a tiny co-occurrence matrix from a 3-sentence corpus and explain what it shows.
- 🔴 Use TF-IDF vectors from scikit-learn to rank document similarity and compare to hand-built dense embeddings.

## Recap

- Embeddings represent tokens as dense vectors where geometry can capture semantic similarity.
- Word2Vec learns embeddings from local context windows (Skip-gram/CBOW).
- GloVe learns embeddings from global co-occurrence statistics.
- Cosine similarity measures directional closeness and is common for embedding comparison.

### Self-check questions

1. Why is one-hot encoding limited for semantic tasks?
2. What is the difference between Skip-gram and CBOW?
3. What does a cosine similarity close to 1 mean?

## Further reading

- Mikolov et al. (2013), *Efficient Estimation of Word Representations in Vector Space* (Word2Vec): https://arxiv.org/abs/1301.3781
- Pennington, Socher, Manning (2014), *GloVe: Global Vectors for Word Representation*: https://nlp.stanford.edu/pubs/glove.pdf
- Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft), Vector Semantics chapter: https://web.stanford.edu/~jurafsky/slp3/
