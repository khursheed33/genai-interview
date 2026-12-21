# Module 9 Quiz — RAG & Vector Search

**1. What is the main purpose of RAG?**  
A. Train a model from scratch  
B. Retrieve relevant context and use it to ground generation  
C. Compress model weights  
D. Replace tokenization

**2. Which component finds relevant chunks for a query?**  
A. Retriever  
B. Tokenizer  
C. Optimizer  
D. Scheduler

**3. Why do embeddings help retrieval?**  
A. They remove the need for documents  
B. They represent meaning as vectors so semantically similar texts can be matched  
C. They guarantee perfect answers  
D. They only work for images

**4. Cosine similarity compares vectors based on:**  
A. File size  
B. Angle/direction similarity  
C. Alphabetical order  
D. Timestamp

**5. What is a chunk overlap used for?**  
A. To increase hallucinations  
B. To reduce boundary loss between adjacent chunks  
C. To delete metadata  
D. To avoid embeddings

**6. Which metadata is most useful for citations?**  
A. Random seed only  
B. Source path/section/page information  
C. GPU temperature  
D. Font color

**7. What does pgvector add to PostgreSQL?**  
A. Image editing  
B. Vector storage and similarity search  
C. Python package management  
D. Web hosting

**8. Sparse retrieval (e.g., BM25) is especially strong at:**  
A. Exact keyword/ID matches  
B. Generating images  
C. Training LoRA adapters  
D. GPU scheduling

**9. Hybrid search combines:**  
A. Training and inference  
B. Dense semantic and sparse lexical retrieval signals  
C. SQL and CSS  
D. Tokenization and quantization only

**10. What does top-k control?**  
A. Number of retrieved candidates  
B. Number of model layers  
C. Learning rate  
D. Vector dimension

**11. A "golden set" is:**  
A. A set of GPU weights  
B. Curated questions with expected answers/sources for evaluation  
C. A random web crawl  
D. A chunking algorithm

**12. Faithfulness means:**  
A. The answer is stylistically nice  
B. The answer is supported by retrieved context/sources  
C. Retrieval was fast  
D. The model used fewer tokens

**13. Correct document retrieved, but answer includes unsupported facts. This is mainly a:**  
A. Generation/faithfulness failure  
B. Hardware failure  
C. Tokenization failure  
D. SQL index failure

**14. What should a grounded RAG prompt instruct when context is missing?**  
A. Guess confidently  
B. Say it doesn't know from the provided documents  
C. Ignore the question  
D. Use random sources

**15. Which change most directly requires re-indexing?**  
A. Renaming your terminal tab  
B. Updating source documents  
C. Changing font size  
D. Opening a new shell

---

## Answer Key

1. **B** — RAG grounds generation with retrieved context.
2. **A** — The retriever selects relevant chunks.
3. **B** — Embeddings enable semantic similarity search.
4. **B** — Cosine measures directional similarity.
5. **B** — Overlap preserves context across chunk boundaries.
6. **B** — Source metadata enables citations and traceability.
7. **B** — pgvector supports vector columns and nearest-neighbor search.
8. **A** — Sparse methods excel at exact term matches.
9. **B** — Hybrid uses semantic + lexical signals.
10. **A** — top-k is the number of results.
11. **B** — Golden sets are curated evaluation cases.
12. **B** — Faithfulness means supported by evidence.
13. **A** — Unsupported claims indicate faithfulness/generation issues.
14. **B** — Grounded systems should refuse when context is missing.
15. **B** — Changed docs require re-chunking/re-embedding/re-indexing.
