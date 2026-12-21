# Module 7 Solutions — Working with LLMs Locally

Reference answers. Adjust wording as needed.

## Lesson 1 — Ollama Basics

### Easy
1. Example:
```json
{
  "model": "llama3.2:3b",
  "messages": [
    {"role": "system", "content": "You are a concise assistant."},
    {"role": "user", "content": "What is quantization?"}
  ],
  "stream": false
}
```
2. `ollama pull` downloads/copies a model locally. `ollama run` starts an interactive or one-shot generation session (and may pull first if missing).

### Medium
3. Assembled output: `"The answer is 42."` A timeout-only client can cut off early (partial answer) or hang forever on a broken stream; it should stop when it receives a chunk with `done=true` (or an explicit stream end/error).
4. Reasonable starting point: `temperature=0` (deterministic), `num_predict=128-256` (enough for JSON but bounded), `num_ctx=2048` (enough for prompt+schema on small model). Justification: low randomness improves format stability; bounded output prevents rambling; context must fit prompt but larger context uses more memory.

### Hard
5. Example Modelfile:
```text
FROM llama3.2:3b
SYSTEM """You are a concise SQL tutor. Explain SQL concepts clearly. If schema/table/column details are not provided, say what is missing and do not invent schema names."""
PARAMETER temperature 0.2
PARAMETER top_p 0.9
PARAMETER num_ctx 2048
PARAMETER num_predict 256
```
- `temperature 0.2`: low randomness for stable teaching answers.
- `top_p 0.9`: keeps sampling controlled.
- `num_ctx 2048`: enough context for question + examples on a 24 GB Mac.
- `num_predict 256`: concise responses and bounded latency.

## Lesson 2 — Hugging Face Transformers Local

### Easy
1. Load tokenizer -> load model -> tokenize prompt to tensors -> generate token IDs -> decode IDs to text.
2. Tokenizer and model must match because token IDs/vocabulary/special tokens must align; a mismatch produces nonsense or errors.

### Medium
3. Max safe `max_new_tokens = 512 - 300 = 212` (minus a small safety margin is even better). Ignoring this can cause truncation, errors, or poor outputs because prompt+generation exceed context.
4. Device mismatch error like "Expected all tensors to be on the same device..." Fix by moving inputs to the same device as model (`inputs = {k: v.to(device) for k,v in inputs.items()}`) or moving model/inputs consistently.

### Hard
5. Priority checks: (1) device placement (MPS/CPU consistency, fallback if unsupported op), (2) prompt length vs context window and set `max_new_tokens`, (3) dtype/memory (`float16` on MPS where appropriate, smaller model), (4) batching/padding (`padding=True`, correct tokenizer padding side), (5) attention mask passed/properly formed, (6) measure with warmup and avoid measuring model-load time as generation speed.

## Lesson 3 — MLX-LM

### Easy
1. 7B * 4 bits / 8 = 3.5 GB (weight-only, approximate).
2. TTFT is time to first token (startup/latency). Tokens/s is steady generation throughput after first token.

### Medium
3. Throughput = 90 / 4.5 = 20 tok/s. TTFT 1.8 s means user waits 1.8 s before seeing output; 20 tok/s describes how fast the rest streams.
4. 3B 4-bit usually uses less memory (~1.5 GB weights vs ~3.5 GB), leaves more room for context/KV cache/apps, and often has lower TTFT/better responsiveness on 24 GB Mac.

### Hard
5. Checklist: same machine state, same prompt set (short/medium/long), warmup run excluded, record TTFT, tok/s, total time, peak memory/Activity Monitor observation, context size/max tokens, quantization, quality notes (correctness/format), and failures/crashes.

## Lesson 4 — llama.cpp and GGUF

### Easy
1. GGUF also contains metadata: architecture, tokenizer/vocab info, context length, tensor names/shapes, quantization info, and other config.
2. 13B: 4-bit = 13e9*4/8 = 6.5 GB; 8-bit = 13 GB (weight-only).

### Medium
3. Weights may fit, but KV cache and runtime buffers grow with context length, batch, and layers/heads; larger context can exceed available memory or become very slow.
4. Quantized values (nearest 0.1): `[0.10, -0.20, 0.30, -0.50]`. Absolute errors: `[0.00, 0.02, 0.01, 0.03]`, mean = 0.015.

### Hard
5. (a) Battery coding assistant: Q4_K_M or Q4_0 — fast/efficient, risk lower quality. (b) Long-note summarization: Q4_K_M/Q5_K_M balancing fit + context room; risk context-memory pressure. (c) Quality-sensitive structured extraction: Q5_K_M/Q6_K or Q8_0 if it fits; risk slower and more memory.

## Lesson 5 — Prompt Engineering

### Easy
1. Example:
```text
Extract name and email from the text.
Return ONLY JSON with keys "name" and "email".
If a value is missing, use null.

Text: "Contact Sara at sara@example.com"
```
2. Zero-shot gives instructions only; few-shot includes examples of desired input/output.

### Medium
3. Example:
```text
Summarize the support ticket.
Return ONLY JSON with keys: "summary" (string, <= 20 words), "category" (billing|bug|feature_request), "urgency" (low|medium|high).
If unknown, use "bug" and "medium" only when justified; otherwise choose best match.
Ticket: ...
```
4. Violations: `category` "crash" not allowed; `confidence` wrong type/value ("very high" not in low|medium|high) and may also be an unexpected key if schema was fixed. Retry instruction: "Return ONLY valid JSON with keys category and confidence; category must be one of billing|bug|feature_request; confidence must be one of low|medium|high."

### Hard
5. Measure: valid-JSON rate, schema-pass rate, field accuracy against 10 labeled cases, latency. Detect regressions by re-running full fixed test set after each prompt change and comparing to baseline. Stop when metrics meet target (e.g., 100% schema pass, no accuracy regression) or improvements plateau.

## Lesson 6 — Function Calling and Tool Use

### Easy
1. Example schema:
```json
{
  "name": "search_docs",
  "description": "Search local lesson docs by keyword",
  "parameters": {
    "type": "object",
    "properties": {
      "query": {"type": "string"}
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```
2. Allowlist prevents the model from invoking unknown or dangerous tools.

### Medium
3. Failures: `delete_files` not in allowlist; `query` wrong type (must be string); missing required `expression`.
4. Step limit prevents infinite/long loops. Example failure mode: model alternates tool calls forever or keeps retrying after repeated invalid calls.

### Hard
5. `get_doc_summary` schema: required `path` string. Validation: allowlist includes tool, path is string, no extra args, optionally path must exist in known inline dict. Safe execution: no filesystem access, lookup only in inline dict. Unknown path: return structured error like `{"ok":false,"error":"Unknown path"}`; orchestrator can pass error back to model or end with controlled failure.
