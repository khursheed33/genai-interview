# Lesson 02 — Embeddings Models

## Why it matters

RAG retrieval needs a way to measure meaning similarity, not just keyword overlap. **Embeddings** map text to vectors so semantically similar texts are close together.

## Prerequisites

- [Lesson 01 — RAG Fundamentals](01_rag_fundamentals.md)
- [Module 2: Vectors and Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Embedding**: A numeric vector representation of text (or image/audio).
- **Embedding model**: A model that converts input text into embeddings.
- **Vector dimension**: The number of values in an embedding (e.g., 384, 768).
- **Cosine similarity**: A similarity score based on the angle between two vectors.
- **Dot product**: Sum of element-wise products; related to cosine similarity.
- **L2 normalization**: Scaling a vector to length 1.
- **Semantic similarity**: Similarity in meaning, even with different words.
- **Embedding space**: The geometric space where embeddings live.
- **Bi-encoder**: Encodes query and document separately (fast for retrieval).
- **Batch embedding**: Embedding multiple texts in one call for efficiency.

## Intuition

Keywords fail when wording differs:
- query: "annual leave days"
- doc: "employees receive 24 days of paid vacation"

They share meaning but few exact words. Embeddings place both near each other in vector space.

## Formal explanation

Given texts $t$, an embedding model produces vectors $v = f(t) \in \mathbb{R}^d$.

### Cosine similarity

$$
\cos(u,v) = \frac{u \cdot v}{\|u\|\,\|v\|}
$$

- 1 means same direction (very similar)
- 0 means orthogonal (unrelated)
- -1 means opposite

If vectors are L2-normalized, cosine similarity is just dot product.

### Choosing local embedding models

For a 24 GB Mac (local-first):
- Small sentence embedding models are usually enough for RAG (fast, low memory).
- Prefer models with clear license and good retrieval quality.
- Real local options (examples): Ollama embedding models, sentence-transformers models.
- Tradeoff: larger dimension/model can improve quality but costs memory/latency.

```bash
# Example only (not run by roadmap scripts):
# ollama pull nomic-embed-text
# curl http://localhost:11434/api/embeddings -d '{"model":"nomic-embed-text","prompt":"hello"}'
```

## Worked example

Tiny 2D embeddings (toy):

- "vacation days" = [0.90, 0.10]
- "annual leave"  = [0.88, 0.12]
- "vpn setup"     = [0.10, 0.95]

Query "leave policy" = [0.85, 0.15].

Cosine similarities (approx):
- with vacation days: $(0.85*0.90 + 0.15*0.10) / (0.863*0.906)= (0.765+0.015)/(0.782)=0.997$
- with annual leave: $(0.85*0.88 + 0.15*0.12)/(0.863*0.888)= (0.748+0.018)/(0.766)=1.000$ approx
- with vpn setup: $(0.85*0.10 + 0.15*0.95)/(0.863*0.955)= (0.085+0.1425)/(0.824)=0.276$

The HR texts rank above VPN.

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/02_embeddings_similarity.py`

```python
import numpy as np

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
```

The notebook uses a deterministic local "toy embedding" so it runs offline.

## Common mistakes and pitfalls

- **Using random vectors in production**: toy demos only; real models learn semantics.
- **Mismatched embedding models**: query and docs must use the same model.
- **Ignoring normalization**: compare consistently.
- **Long chunks**: one vector may mix multiple topics.
- **No evaluation**: embedding choice should be tested on your queries.

## Practice

1. 🟢 Compute cosine similarity for $u=[1,0]$, $v=[1,1]$.
2. 🟡 Why must query and documents use the same embedding model?
3. 🔴 You have 10,000 short docs on a 24 GB Mac. What embedding-model tradeoffs would you consider?

## Recap

- Embeddings represent text as vectors for semantic search.
- Cosine similarity ranks candidate chunks.
- Use the same model for indexing and querying, and evaluate on real questions.

### Self-check questions

1. What does cosine similarity measure?
2. What is a bi-encoder?
3. Why can embeddings beat keyword search?

## Further reading

- Sentence-BERT (Reimers & Gurevych, 2019): https://arxiv.org/abs/1908.10084
- MTEB leaderboard (model comparison): https://huggingface.co/spaces/mteb/leaderboard
- Ollama embeddings API: https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
