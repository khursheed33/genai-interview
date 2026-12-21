# Module 9 Exercises — RAG & Vector Search

Use lessons 1-7 and the notebooks in `notebooks/`.

## Part A — RAG fundamentals and embeddings

1. 🟢 **RAG stages**  
   List the 6 main stages of a RAG pipeline in order.

2. 🟢 **Cosine similarity**  
   Compute cosine similarity for $u=[1,0]$ and $v=[1,1]$. (Give exact or decimal value.)

3. 🟡 **RAG vs fine-tuning**  
   A company wants a chatbot that answers questions from HR PDFs updated every week. Should they use RAG, fine-tuning, or both? Explain.

4. 🟡 **Embedding model consistency**  
   You indexed documents with embedding model A but query with model B. What goes wrong?

## Part B — Chunking and vector stores

5. 🟢 **Chunking math**  
   A document has 1,000 characters. You use chunk size 300 and overlap 50. Approximately how many chunks will be produced? Show the start positions.

6. 🟡 **Metadata design**  
   Design metadata fields for chunks from a folder of Markdown and PDF policy docs. Include at least 5 fields and explain why each is useful.

7. 🟡 **Vector DB choice**  
   When would you choose pgvector over FAISS for a local RAG app? Give two concrete reasons.

8. 🔴 **Chunking tradeoff**  
   You are building RAG over API docs with code blocks and headings. Propose a chunking strategy (size/overlap/structure rules) and justify the tradeoffs.

## Part C — Retrieval and evaluation

9. 🟢 **Hybrid scoring**  
   A chunk has normalized dense score 0.8 and sparse score 0.2. Compute hybrid score with $\alpha=0.7$.

10. 🟡 **Dense vs sparse**  
    Query: `"VPN error E1042 certificate expired"`. Which retrieval method (dense or sparse/BM25) is most likely to catch `E1042`, and why? Why might hybrid be best?

11. 🟡 **Failure diagnosis**  
    A RAG answer cites the correct document but adds a number not present in that document. Is this primarily a retrieval failure or a generation/faithfulness failure? What would you log to debug it?

12. 🔴 **Golden set**  
    Create a 5-question golden set for an internal IT policy RAG app. For each question include: question, expected source, and a pass criterion.

## Part D — End-to-end app

13. 🟢 **Grounded prompt rule**  
    Write one sentence to add to a RAG prompt that prevents guessing when context is missing.

14. 🟡 **Top-k tradeoff**  
    What happens if you retrieve top-k=20 chunks into a small-context model? What happens if top-k=1? Suggest a practical default.

15. 🔴 **Mini-project extension**  
    Extend the Module 9 local RAG app design to support document updates. Describe how you would detect changed files, re-chunk/re-embed them, and avoid stale results.
