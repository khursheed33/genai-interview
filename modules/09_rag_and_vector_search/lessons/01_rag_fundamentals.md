# Lesson 01 — RAG Fundamentals

## Why it matters

Large language models (LLMs) can sound confident while missing private or recent facts. **Retrieval-Augmented Generation (RAG)** gives the model relevant documents at answer time so responses can be grounded in real sources.

## Prerequisites

- [Module 5: Text Preprocessing and Vectorization](../../05_nlp_foundations/lessons/01_text_preprocessing.md)
- [Module 7: Prompt Engineering](../../07_working_with_llms_locally/lessons/05_prompt_engineering.md)

## Key terms

- **Retrieval-Augmented Generation (RAG)**: A pattern that retrieves relevant documents and includes them in the model prompt before generation.
- **Retriever**: The component that finds relevant chunks/documents for a query.
- **Generator**: The LLM that writes the answer using the prompt and retrieved context.
- **Knowledge base**: The collection of documents the system can search.
- **Chunk**: A small piece of a document used for retrieval.
- **Context window**: The maximum amount of text/tokens a model can consider at once.
- **Grounding**: Basing an answer on provided source evidence.
- **Citation**: A reference to the source chunk/document used in an answer.
- **Hallucination**: A confident but unsupported or incorrect model output.
- **Latency**: Time from question to answer.

## Intuition

Without RAG, the model answers from memory alone. With RAG, it answers like an open-book exam: first find relevant pages, then write.

```text
Question -> Retrieve top chunks -> Prompt = question + chunks -> LLM answer + citations
```

## Formal explanation

RAG pipeline:

1. **Ingest** documents.
2. **Chunk** them into passages.
3. **Embed** chunks into vectors (covered in Lesson 02).
4. **Store** vectors in an index.
5. **Retrieve** top-k chunks for a query.
6. **Generate** answer conditioned on retrieved chunks.

A useful mental model:

$$
P(answer \mid question, knowledge\_base) \approx P(answer \mid question, retrieved\_chunks)
$$

RAG does not guarantee truth; it improves the chance of grounding when retrieval is good.

### When to use RAG

- Private/internal docs (policies, notes, codebase docs)
- Frequently changing knowledge
- Need citations/provenance

### When not to use RAG

- Task needs style/behavior change only (prompting/fine-tuning may fit)
- Knowledge base is tiny and can fit directly in prompt
- No reliable documents exist (RAG can retrieve noise)

## Worked example

Question: "How many days of annual leave do employees get?"

Knowledge base:
- `hr_policy.md`: "Employees receive 24 days of annual leave per year."
- `it_policy.md`: "VPN is required for remote access."

Retriever returns `hr_policy.md` chunk (top-1). Generator answers: "Employees receive 24 days of annual leave per year. [hr_policy.md]"

Without retrieval, the model might guess 20 days.

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/01_rag_pipeline.py`

```python
# Tiny RAG skeleton (offline, lexical retrieval)
docs = [{"id": "hr.md", "text": "Employees receive 24 days of annual leave per year."}]
# retrieve top doc, then build a grounded prompt
```

## Common mistakes and pitfalls

- **Bad retrieval**: wrong chunk means wrong answer.
- **Too much context**: irrelevant chunks dilute signal.
- **No citations**: users cannot verify claims.
- **Using RAG for reasoning-only tasks**: adds latency without benefit.
- **Stale index**: updated docs not re-ingested.

## Practice

1. 🟢 Name the 6 main RAG pipeline stages.
2. 🟡 A chatbot needs to answer from weekly policy PDFs. Why is RAG a good fit?
3. 🔴 Give one failure case where RAG still hallucinates.

## Recap

- RAG retrieves relevant chunks before generation.
- It improves grounding for private/fresh knowledge.
- Quality depends on retrieval, chunking, and evaluation.

### Self-check questions

1. What does the retriever return?
2. Why are citations useful?
3. When might RAG be unnecessary?

## Further reading

- Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (2020): https://arxiv.org/abs/2005.11401
- LlamaIndex RAG concepts: https://docs.llamaindex.ai/en/stable/understanding/
- LangChain RAG tutorial: https://python.langchain.com/docs/tutorials/rag/
