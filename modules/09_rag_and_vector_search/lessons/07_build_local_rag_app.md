# Lesson 07 — Build Local RAG App

## Why it matters

The final step is connecting all parts into one system: ingest documents, retrieve relevant chunks, and generate cited answers. This lesson shows a local, end-to-end RAG app pattern.

## Prerequisites

- [Lessons 01-06](01_rag_fundamentals.md)
- [Module 7: Function Calling and Tool Use](../../07_working_with_llms_locally/lessons/06_function_calling_and_tool_use.md)

## Key terms

- **Ingestion pipeline**: Code that loads, chunks, embeds, and stores documents.
- **Index**: The searchable structure holding chunk vectors and metadata.
- **Retriever**: Component returning top-k relevant chunks.
- **Prompt template**: A structured prompt that injects question and context.
- **Citation**: Source reference attached to answer claims.
- **Local-first**: Running core components on your own machine.
- **CLI (Command Line Interface)**: A text-based program interface.
- **Top-k retrieval**: Returning the k best matching chunks.
- **Guardrail**: A rule that prevents unsafe/low-quality behavior (e.g., "answer only from context").
- **Evaluation set**: Questions used to test the app.

## Intuition

Build RAG as small, testable blocks:

```text
files -> chunks -> vectors/index -> retrieve -> prompt -> answer + citations
```

If output is wrong, inspect each block.

## Formal explanation

### Minimal local architecture

- Docs: local Markdown files
- Chunker: fixed-size/paragraph splitter
- Embeddings: local model (real) or deterministic toy (offline demo)
- Vector store: FAISS/Chroma/pgvector (real) or NumPy/SQLite (offline demo)
- Generator: local LLM via Ollama/MLX-LM (real) or template-based simulator (offline demo)

### Prompt template (grounded)

```text
Answer using only the context. If missing, say "I don't know from the provided documents."
Question: ...
Context:
[1] source:...
[2] source:...
Return answer + citations.
```

## Worked example

User asks: "What is the remote work VPN rule?"

Top retrieved chunks:
- `it_policy.md`: "VPN is required for remote access."
- `hr_policy.md`: "Annual leave is 24 days."

Grounded answer: "VPN is required for remote access. [it_policy.md]"

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/07_local_rag_app.py`

The script:
- creates tiny local docs in `notebooks/outputs/rag_docs/`
- chunks and indexes them
- retrieves top-k
- generates a cited answer (offline simulation)
- runs a 3-question evaluation

## Common mistakes and pitfalls

- **No "I don't know" rule**: model guesses when context is missing.
- **Missing citations**: hard to trust/debug.
- **Not rebuilding index**: new docs never appear.
- **Large chunks + large k**: noisy context.
- **No eval**: quality silently degrades.

## Practice

1. 🟢 List the components of a local RAG app.
2. 🟡 Add a rule to the prompt for missing context.
3. 🔴 Extend the app design to support Markdown and PDF ingestion.

## Recap

- A local RAG app is a pipeline of simple, inspectable stages.
- Grounding and citations make answers verifiable.
- Offline simulations can teach the architecture before using real models/services.

### Self-check questions

1. Why keep retrieval and generation separate?
2. What should the app do when context is missing?
3. Which parts need rerunning when docs change?

## Further reading

- Ollama docs: https://ollama.com/docs
- pgvector: https://github.com/pgvector/pgvector
- FastAPI (for serving RAG APIs): https://fastapi.tiangolo.com/
