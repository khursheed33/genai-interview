# Module 7 Quiz — Working with LLMs Locally

## Questions

### 1) Ollama local API

What is the main role of Ollama in a local workflow?

- A. A GPU driver
- B. A local model runtime/server for running and serving models
- C. A Python package manager
- D. A vector database

### 2) Modelfile

What does a Modelfile primarily define?

- A. Model base/settings like system prompt and parameters
- B. macOS system permissions
- C. Database schema
- D. Git commit history

### 3) Streaming

Why should a streaming client check the `done` flag?

- A. To increase model size
- B. To know when the response is complete
- C. To quantize weights
- D. To tokenize text

### 4) Transformers local flow

Which order is correct?

- A. Generate -> decode -> load tokenizer -> tokenize
- B. Load tokenizer/model -> tokenize -> generate -> decode
- C. Decode -> tokenize -> load model -> generate
- D. Load model only -> decode

### 5) Device mismatch

If model is on MPS and input tensors are on CPU, what should you do?

- A. Ignore it
- B. Move inputs/model to the same device
- C. Increase temperature
- D. Convert to JSON

### 6) MLX-LM

MLX-LM is especially suited for:

- A. Apple Silicon local inference workflows
- B. Windows-only CUDA training
- C. Browser CSS rendering
- D. SQL indexing

### 7) TTFT vs throughput

TTFT measures:

- A. Total model disk size
- B. Time until the first generated token appears
- C. Number of model layers
- D. Dataset accuracy

### 8) GGUF

GGUF is best described as:

- A. A model file format for local LLM inference
- B. A JavaScript framework
- C. A loss function
- D. A database index

### 9) Quantization math

A 7B model at 4-bit weights is approximately:

- A. 0.35 GB
- B. 3.5 GB
- C. 35 GB
- D. 350 GB

### 10) Context and memory

Increasing context length usually:

- A. Reduces KV-cache memory
- B. Has no memory effect
- C. Increases memory/runtime requirements
- D. Changes the tokenizer vocabulary

### 11) Prompting

Which is most useful for machine-readable output?

- A. "Be creative"
- B. A structured schema/JSON contract
- C. No instructions
- D. Random examples only

### 12) Few-shot prompting

Few-shot prompting means:

- A. Using a smaller GPU
- B. Providing a few input/output examples in the prompt
- C. Training for a few epochs
- D. Reducing quantization bits

### 13) Tool calling

Before executing a tool call from a model, you should:

- A. Execute immediately
- B. Validate tool name and arguments against a schema/allowlist
- C. Ask the model to run shell commands
- D. Disable logs

### 14) Step limit

A step limit in a tool loop mainly prevents:

- A. Correct answers
- B. Infinite or runaway tool-calling loops
- C. JSON parsing
- D. Tokenization

### 15) Safe calculator tool

Why reject `__import__('os').system('...')` in a calculator tool?

- A. It is too fast
- B. It is not valid math and is unsafe/unallowlisted behavior
- C. It uses too many tokens
- D. It is a GGUF file

---

## Answer Key

1. **B** — Ollama runs/serves local models.
2. **A** — Modelfiles configure base model and runtime behavior.
3. **B** — `done` indicates stream completion.
4. **B** — Tokenizer/model, tokenize, generate, decode.
5. **B** — Tensors must be on the same device.
6. **A** — MLX-LM targets Apple Silicon.
7. **B** — TTFT is first-token latency.
8. **A** — GGUF is a local LLM model file format.
9. **B** — 7,000,000,000 * 4 / 8 bytes = 3.5 GB.
10. **C** — Larger context means larger KV cache/buffers.
11. **B** — Structured contracts improve parseability.
12. **B** — Few-shot includes examples.
13. **B** — Validate before execution.
14. **B** — Limits protect against runaway loops.
15. **B** — It's unsafe and outside calculator scope.
