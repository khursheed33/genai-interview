# Lesson 03 — Chunking Strategies

## Why it matters

Retrieval works on **chunks**, not whole books. Good chunking makes relevant facts easy to find; bad chunking splits meaning or mixes topics and hurts RAG quality.

## Prerequisites

- [Lesson 02 — Embeddings Models](02_embeddings_models.md)
- [Module 1: Reading Data with pandas](../../01_python_for_ai/lessons/03_pandas_dataframes.md)

## Key terms

- **Chunk**: A piece of a document stored/indexed for retrieval.
- **Chunk size**: The length of a chunk (characters, words, or tokens).
- **Overlap**: Shared text between adjacent chunks to preserve context across boundaries.
- **Token**: A model text unit; chunk limits are often token-based.
- **Structure-aware chunking**: Splitting using document structure (headings, paragraphs, code blocks).
- **Metadata**: Extra information about a chunk (source file, heading, page, timestamp).
- **Sliding window**: Chunking by moving a fixed-size window with overlap.
- **Context dilution**: When chunks contain too much irrelevant text.
- **Boundary loss**: When a split cuts an important fact from its context.
- **Ingestion**: The process of loading and preparing documents for indexing.

## Intuition

If chunks are too small, they lose context. If too large, they mix topics and waste context window. Overlap keeps boundary facts from being cut.

```text
[.........chunk 1.........]
                 [.........chunk 2.........]  (overlap)
```

## Formal explanation

Common strategies:

1. **Fixed-size chunking**: easy, but may split mid-sentence.
2. **Sentence/paragraph chunking**: preserves meaning better.
3. **Structure-aware chunking**: split by headings/sections first, then size-limit.
4. **Recursive chunking**: try large separators first (heading, paragraph), then smaller.

Tradeoffs:
- Larger chunks: more context, less precision.
- Smaller chunks: more precision, more boundary loss.
- More overlap: safer boundaries, more storage/duplicate retrieval.

## Worked example

Text (length 60 chars): `"Annual leave is 24 days. Sick leave is 10 days. VPN is required."`

Fixed chunks of 30 chars, overlap 10:
- C1: `"Annual leave is 24 days. Sick "` (0-30)
- C2: `"days. Sick leave is 10 days. V"` (20-50)
- C3: `" 10 days. VPN is required."` (40-end)

The boundary around "Sick leave" appears in C1 and C2, reducing boundary loss.

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/03_chunking.py`

```python
def chunk_text(text, size=120, overlap=30):
    chunks = []
    start = 0
    while start < len(text):
        end = min(len(text), start + size)
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap
    return chunks
```

## Common mistakes and pitfalls

- **No overlap**: key sentence gets split away from context.
- **Chunking before cleaning**: boilerplate headers pollute retrieval.
- **Dropping metadata**: can't cite or filter by source.
- **One size for all docs**: code/docs/tables need different handling.
- **Too-large overlap**: near-duplicate results.

## Practice

1. 🟢 For text length 100, chunk size 40, overlap 10, how many chunks roughly?
2. 🟡 Why is structure-aware chunking better for Markdown docs?
3. 🔴 Design chunking metadata for a company policy PDF RAG system.

## Recap

- Chunking controls retrieval granularity.
- Balance context preservation and precision.
- Keep overlap and metadata.

### Self-check questions

1. What is boundary loss?
2. What is overlap?
3. Why store metadata?

## Further reading

- LangChain text splitters: https://python.langchain.com/docs/concepts/text_splitters/
- LlamaIndex node parsing: https://docs.llamaindex.ai/en/stable/module_guides/loading/node_parsers/
- Pinecone chunking guide: https://www.pinecone.io/learn/chunking-strategies/
