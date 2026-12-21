# Module 9 — RAG & Vector Search

## Goals

- Explain Retrieval-Augmented Generation (RAG) and when it is better than prompting or fine-tuning.
- Create and compare embeddings, chunking strategies, and retrieval methods.
- Build a local vector-search pipeline using NumPy (FAISS-style search) and a pgvector-style SQLite/SQL schema.
- Evaluate RAG answers for retrieval quality and faithfulness.

## Prerequisites

- [Module 1 — Python for AI](../01_python_for_ai/README.md)
- [Module 5 — NLP Foundations](../05_nlp_foundations/README.md)
- [Module 7 — Working with LLMs Locally](../07_working_with_llms_locally/README.md)

## Estimated time

- 12–16 hours

## Lessons

| # | Lesson | File |
|---|---|---|
| 1 | RAG Fundamentals | [lessons/01_rag_fundamentals.md](lessons/01_rag_fundamentals.md) |
| 2 | Embeddings Models | [lessons/02_embeddings_models.md](lessons/02_embeddings_models.md) |
| 3 | Chunking Strategies | [lessons/03_chunking_strategies.md](lessons/03_chunking_strategies.md) |
| 4 | Vector Databases | [lessons/04_vector_databases.md](lessons/04_vector_databases.md) |
| 5 | Retrieval, Hybrid Search & Reranking | [lessons/05_retrieval_hybrid_reranking.md](lessons/05_retrieval_hybrid_reranking.md) |
| 6 | RAG Evaluation | [lessons/06_rag_evaluation.md](lessons/06_rag_evaluation.md) |
| 7 | Build Local RAG App | [lessons/07_build_local_rag_app.md](lessons/07_build_local_rag_app.md) |

## Checkpoint

- Mini-project: build a local RAG chatbot over a folder of Markdown docs with citations and a small evaluation set. The runnable version in this module uses local files and offline retrieval/generation simulation (no model downloads, no external services).

## What you can build after this

- A local RAG chatbot that answers questions over your own documents using embeddings and vector search.

## Runtime note

- All notebooks run offline on CPU with tiny inline documents.
- Real Ollama/embedding-model/PostgreSQL commands may appear as commented examples, but runnable Python uses local simulation and small files under `notebooks/outputs/`.

## Files

- `lessons/` — lesson content
- `notebooks/` — runnable demos and mini-project scripts
- `exercises/09_exercises.md` — practice set
- `solutions/09_solutions.md` — worked solutions
- `quiz.md` — module quiz
