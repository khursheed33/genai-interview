# Module 7 Exercises — Working with LLMs Locally

## Lesson 1 — Ollama Basics

### 🟢 Easy
1. Write a valid JSON request body for `POST /api/chat` with a system message and one user question.
2. What is the difference between `ollama pull` and `ollama run`?

### 🟡 Medium
3. A streaming response returns these chunks in order: `"The "`, `"answer "`, `"is 42."`, then `done=true`. Show the assembled output and explain what bug would happen if a client stopped only after a timeout instead of checking `done`.
4. You need deterministic JSON extraction on a 24 GB Mac. Pick values for `temperature`, `num_predict`, and `num_ctx` (reasonable starting points) and justify each.

### 🔴 Hard
5. Design a Modelfile for a local "SQL tutor" assistant that should be concise, avoid making up schema details, and default to low-randomness outputs. Include at least 3 parameters and explain each choice.

---

## Lesson 2 — Hugging Face Transformers Local

### 🟢 Easy
1. List the 5-step local generation flow (tokenizer/model to decoded text).
2. Why should the tokenizer and model come from the same model ID/path?

### 🟡 Medium
3. A prompt uses 300 tokens and the model context window is 512 tokens. What is the maximum safe `max_new_tokens`? What could go wrong if you ignore this?
4. A script loads a model on `mps` but keeps inputs on CPU. What error do you expect, and how do you fix it?

### 🔴 Hard
5. Debug plan: a local Transformers generation script is slow, sometimes crashes on long prompts, and returns poor batched outputs. List the checks/fixes you would apply (device, dtype, context, padding, attention mask, batching), in priority order.

---

## Lesson 3 — MLX-LM

### 🟢 Easy
1. Compute the weight-only memory for a 7B model at 4-bit precision.
2. What is the difference between TTFT and tokens per second?

### 🟡 Medium
3. A model generates 90 tokens in 4.5 seconds after the first token appears. The first token arrived after 1.8 seconds. Compute tok/s and explain what each metric tells you.
4. Why can a 3B 4-bit model be a better default than a 7B 4-bit model on a 24 GB Mac for interactive use?

### 🔴 Hard
5. Create a benchmarking checklist for comparing two MLX-LM models on the same Mac. Include warmup, prompt set, TTFT, tok/s, memory observations, and output-quality notes.

---

## Lesson 4 — llama.cpp and GGUF

### 🟢 Easy
1. What does a GGUF file contain besides model weights?
2. Compute weight-only memory for a 13B model at 4-bit and 8-bit.

### 🟡 Medium
3. A 7B 4-bit model's weights fit easily, but generation fails when you increase context length from 2048 to 16384. Explain why.
4. Given original values `[0.10, -0.22, 0.31, -0.47]` and quantization step `0.1` (nearest step), compute quantized values and mean absolute error.

### 🔴 Hard
5. Choose a GGUF quantization level for each case and justify: (a) battery-powered laptop coding assistant, (b) local summarization of long notes, (c) quality-sensitive structured extraction. Include at least one risk/tradeoff per case.

---

## Lesson 5 — Prompt Engineering

### 🟢 Easy
1. Write a zero-shot prompt that extracts `name` and `email` from text and returns JSON with nulls for missing values.
2. What is the difference between zero-shot and few-shot prompting?

### 🟡 Medium
3. Convert this vague prompt into a structured prompt with constraints and an output schema: "Summarize this support ticket."
4. A model returns `{"category":"crash","confidence":"very high"}` for a classifier that allows `billing|bug|feature_request` and `low|medium|high`. Identify all schema violations and propose a retry instruction.

### 🔴 Hard
5. Design a prompt iteration mini-experiment for a JSON extraction task with 10 test cases. Specify what you measure, how you detect regressions, and when you stop iterating.

---

## Lesson 6 — Function Calling and Tool Use

### 🟢 Easy
1. Define a tool schema (JSON-style) for a `search_docs` tool with a required `query` string.
2. Why should tool execution use an allowlist?

### 🟡 Medium
3. For each tool call below, name the validation rule that fails:
   - `{"tool":"delete_files","arguments":{"query":"ollama"}}`
   - `{"tool":"search_docs","arguments":{"query":123}}`
   - `{"tool":"calculator","arguments":{}}`
4. Explain why a step limit is necessary in a tool-calling loop. Give one failure mode it prevents.

### 🔴 Hard
5. Extend the offline assistant design with a third tool `get_doc_summary` that takes `path` (string) and returns a summary from an inline dict. Specify the schema, validation rules, safe-execution constraints, and how the orchestrator should handle an unknown path.
