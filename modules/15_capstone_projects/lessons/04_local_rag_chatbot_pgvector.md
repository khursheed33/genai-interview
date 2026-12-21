# Capstone 4 — Local RAG Chatbot with pgvector

Build a local document chatbot that retrieves relevant passages, cites them, and refuses unsupported answers.

## Deliverables

- Document ingestion and chunk metadata
- Embedding and vector index setup
- pgvector retrieval
- Prompt template with citation instructions
- Fixed retrieval and answer evaluation set
- Docker/PostgreSQL setup and sample queries

## Acceptance checks

- Every answer includes citations or explicitly says no grounded answer was found.
- Compare with and without retrieval on the same questions.
- Report retrieval recall and answer-quality metrics.
- Test an injected instruction in a document and explain the defensive behavior.
