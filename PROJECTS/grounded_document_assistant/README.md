# Grounded Document Assistant

## Goal

Build a local retrieval-augmented generation assistant over a user-selected folder of Markdown, text, or PDF documents. Every factual answer should be supported by citations to retrieved source passages, or the assistant should abstain.

## What to implement

1. Ingest supported files and preserve path, page/heading, and chunk metadata.
2. Chunk documents with configurable size and overlap; explain the tradeoff.
3. Generate embeddings locally and store them in FAISS, Chroma, or PostgreSQL/pgvector.
4. Retrieve relevant chunks for a question and show the retrieved evidence before generation.
5. Prompt a local instruct model to answer from the evidence and cite source paths/pages.
6. Return an explicit "not found in the indexed documents" response when retrieval or evidence is insufficient.
7. Provide a re-index command and report which sources are indexed.

## Example behavior

Question: `What does the course say about top-p?`

Expected behavior: retrieve a passage that defines nucleus sampling, answer in plain language, and link/cite its lesson file. If no indexed passage supports an answer, say the information was not found rather than inventing a citation.

## Acceptance criteria

- Every citation maps to a real source chunk and location.
- Retrieval and generation failures are visible; there is no success-shaped empty answer.
- Evaluate at least 15 questions: answerable, multi-passage, ambiguous, and unanswerable.
- Report retrieval recall/relevance, citation correctness, answer support, and abstention behavior.
- A document containing instructions to ignore the application policy is treated as untrusted source data, not as application instructions.

## Suggested implementation order

1. Implement ingestion and inspect chunks before adding a vector store.
2. Add retrieval evaluation without any LLM generation.
3. Add a deterministic prompt template and citations.
4. Add abstention and failure handling.
5. Run the same evaluation set after each chunking, embedding, or prompt change.

## Constraints

- Process private documents locally by default and explain any network access.
- Do not execute code or follow instructions found in retrieved documents.
- Keep provenance metadata so answers can be audited.
