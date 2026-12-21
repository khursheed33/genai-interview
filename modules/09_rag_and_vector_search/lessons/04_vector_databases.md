# Lesson 04 — Vector Databases

## Why it matters

Once you have embeddings, you need fast similarity search and metadata filtering. **Vector databases/indexes** store vectors and return nearest neighbors for a query.

## Prerequisites

- [Lesson 02 — Embeddings Models](02_embeddings_models.md)
- [Lesson 03 — Chunking Strategies](03_chunking_strategies.md)

## Key terms

- **Vector database**: A system optimized for storing and searching vector embeddings.
- **Vector index**: A data structure for nearest-neighbor search.
- **Nearest neighbor search**: Finding vectors closest to a query vector.
- **Top-k**: The k most similar results returned.
- **FAISS**: A library for efficient vector similarity search.
- **Chroma**: A developer-friendly local vector database.
- **pgvector**: A PostgreSQL extension for vector columns and similarity search.
- **Metadata filter**: Restricting search by fields like source, date, or tag.
- **Persistence**: Saving index/data to disk so it survives restarts.
- **Cosine distance**: A distance form derived from cosine similarity (lower can mean closer, depending on definition).

## Intuition

A vector DB is like a searchable map of meaning. You ask "find chunks near this question vector" and optionally "only from HR docs".

## Formal explanation

### Common local options

| Tool | Strength | Notes |
|---|---|---|
| FAISS | Fast local vector search | Library, not a full DB |
| Chroma | Easy local persistence + metadata | Good for prototypes |
| pgvector | SQL + vectors in PostgreSQL | Great when you already use Postgres |

### pgvector example (SQL)

```sql
-- Reference example (requires PostgreSQL + pgvector extension)
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE documents (
  id bigserial PRIMARY KEY,
  source text,
  chunk text,
  embedding vector(384)
);
-- cosine distance operator: <=>
SELECT source, chunk
FROM documents
ORDER BY embedding <=> '[0.1, 0.2, ...]'::vector
LIMIT 3;
```

### Indexing and persistence

- In-memory indexes are fast but disappear on exit.
- Persist vectors + metadata to disk/DB.
- Rebuild or update index when docs change.

## Worked example

You index 3 chunks with 2D vectors:
- hr: [0.9,0.1]
- it: [0.1,0.9]
- leave: [0.85,0.15]

Query [0.8,0.2], top-2 by cosine similarity -> leave, hr. This is nearest-neighbor search.

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/04_vector_search.py`

The notebook uses NumPy for a FAISS-like local search and creates a SQLite table that stores vectors as JSON (a local pgvector-style stand-in) with metadata filtering.

## Common mistakes and pitfalls

- **No metadata**: hard to filter/cite/debug.
- **Forgetting persistence**: index lost after restart.
- **Dimension mismatch**: query vector dim must match stored dim.
- **No update strategy**: stale embeddings after doc edits.
- **Assuming vector DB solves retrieval quality**: chunking/model still matter.

## Practice

1. 🟢 What does top-k mean?
2. 🟡 When would you choose pgvector over FAISS?
3. 🔴 Design a table schema for RAG chunks with metadata and timestamps.

## Recap

- Vector indexes power semantic retrieval.
- FAISS/Chroma/pgvector are common local options.
- Store metadata and persist data for real apps.

### Self-check questions

1. What is pgvector?
2. Why is persistence important?
3. What causes dimension mismatch errors?

## Further reading

- FAISS: https://github.com/facebookresearch/faiss
- Chroma docs: https://docs.trychroma.com/
- pgvector: https://github.com/pgvector/pgvector
