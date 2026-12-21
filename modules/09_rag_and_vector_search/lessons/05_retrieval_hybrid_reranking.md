# Lesson 05 — Retrieval, Hybrid Search & Reranking

## Why it matters

Even with good embeddings, retrieval can miss exact keywords, IDs, or rare terms. Combining **dense retrieval** with **sparse retrieval** and optionally **reranking** improves the chances that the right chunk reaches the LLM.

## Prerequisites

- [Lesson 02 — Embeddings Models](02_embeddings_models.md)
- [Module 5: Word Embeddings](../../05_nlp_foundations/lessons/03_embeddings_word2vec_glove.md)

## Key terms

- **Dense retrieval**: Retrieval using embedding vectors and semantic similarity.
- **Sparse retrieval**: Retrieval using term-based signals like keyword overlap or BM25.
- **BM25**: A sparse ranking function that scores documents by term frequency, inverse document frequency, and length normalization.
- **Hybrid search**: Combining dense and sparse retrieval scores/rankings.
- **Reranking**: A second-stage model/heuristic that reorders retrieved candidates.
- **Top-k**: Number of candidates returned.
- **Recall**: Fraction of relevant items that were retrieved.
- **Precision**: Fraction of retrieved items that are relevant.
- **Candidate set**: Initial retrieved results before reranking.
- **Score fusion**: Combining multiple scores into one ranking.

## Intuition

- Dense search finds meaning ("vacation days" matches "annual leave").
- Sparse search finds exact terms ("error E1042", product codes).
- Hybrid gets both.

```text
query -> dense top 20 ----\
                           +--> fuse/rerank -> top 5 -> LLM
query -> sparse top 20 ---/
```

## Formal explanation

### BM25 (simplified)

For query term $t$ in document $d$:
- rewards term frequency (with saturation)
- rewards rarity (IDF)
- normalizes for document length

You do not need full formula details to use it; know the behavior: exact keyword matches matter.

### Score fusion

Min-max normalize each score to [0,1], then combine:

$$
score_{hybrid} = \alpha \cdot score_{dense} + (1-\alpha)\cdot score_{sparse}
$$

Where $\alpha$ controls semantic vs keyword weight.

### Reranking

Stage 1 (fast): retrieve top 20-50 candidates.
Stage 2 (slower but smarter): rerank top candidates with a stronger scorer (cross-encoder in real systems; simple heuristic in our offline demo).

## Worked example

Query: "error E1042 vpn"

Candidates:
- D1: "VPN setup guide..." dense 0.82, sparse 0.10
- D2: "Error E1042 occurs when VPN certificate expires" dense 0.55, sparse 0.95
- D3: "Annual leave policy" dense 0.05, sparse 0.00

With $\alpha=0.5$ (after normalization): D2 wins because it has strong keyword match and decent semantic score.

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/05_hybrid_rerank.py`

```python
def hybrid_score(dense, sparse, alpha=0.5):
    return alpha * dense + (1 - alpha) * sparse
```

## Common mistakes and pitfalls

- **Dense-only for IDs/error codes**: misses exact tokens.
- **Sparse-only for paraphrases**: misses semantic matches.
- **No normalization before fusion**: one score scale dominates.
- **Large top-k to LLM**: context dilution and latency.
- **No evaluation**: alpha/top-k need tuning.

## Practice

1. 🟢 When is sparse retrieval useful?
2. 🟡 Compute hybrid score for dense=0.8, sparse=0.2, alpha=0.7.
3. 🔴 Design a retrieval pipeline for docs containing product IDs and natural-language questions.

## Recap

- Dense = semantic; sparse = lexical.
- Hybrid fusion often improves real RAG retrieval.
- Retrieve broadly, rerank, then pass small top-k to the generator.

### Self-check questions

1. What is BM25 good at?
2. What does alpha control?
3. Why rerank after initial retrieval?

## Further reading

- BM25 overview (Robertson & Zaragoza): https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf
- FAISS docs: https://github.com/facebookresearch/faiss/wiki
- Reciprocal Rank Fusion paper: https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf
