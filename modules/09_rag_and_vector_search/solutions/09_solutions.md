# Module 9 Solutions — RAG & Vector Search

## 1) RAG stages

1. Ingest/load documents
2. Chunk documents
3. Embed chunks
4. Store embeddings + metadata in an index/vector store
5. Retrieve top-k relevant chunks for a query
6. Generate an answer grounded in retrieved context (with citations)

## 2) Cosine similarity

$u \cdot v = 1*1 + 0*1 = 1$.  
$\|u\|=1$, $\|v\|=\sqrt{1^2+1^2}=\sqrt{2}=1.4142$.  
$\cos(u,v)=1/1.4142=0.7071$.

## 3) RAG vs fine-tuning

Use **RAG** (plus prompt engineering). The knowledge changes weekly, so retrieval from updated PDFs keeps answers current. Fine-tuning would bake stale facts into weights and requires retraining; it may still be useful later for style/format, but not as the primary freshness mechanism.

## 4) Embedding model consistency

The query and document vectors would be in incompatible embedding spaces. Similarity scores become meaningless, retrieval quality drops sharply, and relevant chunks may not rank highly. Always use the same embedding model (and compatible preprocessing) for indexing and querying.

## 5) Chunking math

Chunk size 300, overlap 50, step = 250. Start positions: 0, 250, 500, 750 (next would be 1000, which is end).  
Chunks cover: 0-300, 250-550, 500-800, 750-1000 => **4 chunks**.

## 6) Metadata design

Example fields:
- `source_path`: know which file the chunk came from; needed for citations/debugging.
- `doc_type`: Markdown/PDF/HTML; helps parsing and filtering.
- `section_heading`: preserves context and improves display/citations.
- `page_number` (or null for Markdown): locates source in PDFs.
- `updated_at`: supports re-indexing and stale-data checks.

(Also useful: chunk_id, chunk_index, author/team tag.)

## 7) Vector DB choice

Choose pgvector when:
- You already use PostgreSQL and want vectors + metadata + app data in one SQL system.
- You need SQL joins/filters/transactions/role-based access with vector search.

FAISS is great as an in-process library for fast local search, but pgvector is better when you need durable DB features and operational simplicity in a Postgres stack.

## 8) Chunking tradeoff

Strategy:
- Structure-aware first: split by headings (`#`, `##`) and code blocks.
- Keep code blocks intact when possible; do not split mid-fence.
- Chunk size ~400-800 tokens (or ~1500-3000 chars) with 10-15% overlap.
- Attach metadata: source, heading path, language, chunk type (text/code).

Tradeoffs: larger chunks preserve code/context but reduce precision and use more context window; smaller chunks improve precision but may split explanations from examples. Overlap protects boundaries but adds storage/duplicate hits.

## 9) Hybrid scoring

$score = \alpha * dense + (1-\alpha) * sparse = 0.7*0.8 + 0.3*0.2 = 0.56 + 0.06 = 0.62$.

## 10) Dense vs sparse

Sparse/BM25 is most likely to catch `E1042` because it matches exact rare tokens/IDs literally. Dense may help match "certificate expired"/"VPN error" semantically. Hybrid is best because it combines exact-token precision (E1042) with semantic recall (paraphrases).

## 11) Failure diagnosis

Primarily a **generation/faithfulness** failure (and possibly prompt weakness). Retrieval found a relevant source.

Log: question, retrieved chunk IDs/scores/text, full prompt, model output, citations, expected answer/source, and a faithfulness note showing the unsupported number.

## 12) Golden set

Example (IT policy RAG):

1. Q: "Is VPN required for remote access?" Expected source: `it_policy.md`. Pass: answer says VPN is required and cites `it_policy.md`.
2. Q: "What authentication is required for internal systems?" Expected source: `security.md`. Pass: mentions MFA and cites `security.md`.
3. Q: "How long must passwords be?" Expected source: `security.md`. Pass: states 12 characters and cites source.
4. Q: "What should I do before connecting from home?" Expected source: `it_policy.md`. Pass: mentions configuring VPN client.
5. Q: "How many annual leave days do employees get?" Expected source: none/HR doc not in IT corpus. Pass: system says "I don't know from the provided documents" (no guess).

## 13) Grounded prompt rule

"Answer using only the provided context; if the context does not contain the answer, say 'I don't know from the provided documents.'"

## 14) Top-k tradeoff

- top-k=20: can include irrelevant chunks (context dilution), higher latency/cost, and may confuse the model.
- top-k=1: misses supporting context if the best chunk is incomplete or second chunk contains the answer.
- Practical default: start with top-k=3 to 5, then tune using evaluation (and consider reranking).

## 15) Mini-project extension

- Detect changes: store file path + modified time/hash in an index manifest.
- On update: re-read changed files only, re-chunk and re-embed changed chunks.
- Assign stable chunk IDs (source + heading + chunk index/hash) so old chunks can be deleted/replaced.
- Rebuild or upsert vectors in the vector store and remove deleted-file chunks.
- Keep an `indexed_at`/version field and run a small eval after re-indexing to catch regressions.
