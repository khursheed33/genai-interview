# Lesson 01 — Ollama Basics

## Why it matters

Ollama is one of the simplest ways to run open-weight LLMs locally on a Mac. It handles model downloads, a local server, a CLI, and an HTTP API so you can go from "I have a model idea" to a working prompt in minutes. Understanding its model format, parameters, and API contract lets you prototype local AI features before building more custom Python pipelines.

## Prerequisites

- [Module 0: MLX and Ollama](../../00_setup_and_tooling/lessons/05_mlx_and_ollama.md)
- [Module 6: Inference & Sampling](../../06_transformers_and_llms/lessons/08_inference_and_sampling.md)
- [Module 6: Quantization & Model Families](../../06_transformers_and_llms/lessons/09_quantization_and_model_families.md)

## Key terms

- **Ollama**: A local LLM runtime and model manager that can download, run, and serve models through a CLI and local HTTP API.
- **Model tag**: A name (and optional version/size tag) identifying a model in Ollama, such as `llama3.2:3b`.
- **Pull**: Downloading a model's manifest and blobs to the local machine so it can run without re-downloading.
- **Modelfile**: A text recipe that defines how Ollama should build/run a model, including base model, system prompt, parameters, and template settings.
- **System prompt**: Instructions given to the model that set behavior, role, or constraints before user messages.
- **Parameter**: A runtime generation setting (like temperature or max tokens) that changes model behavior without changing model weights.
- **Context window**: The maximum number of tokens the model can consider at once (prompt plus generated tokens, depending on implementation).
- **REST API**: An HTTP interface where clients send requests (often JSON) to endpoints and receive JSON responses.
- **Streaming**: Returning output incrementally in chunks as tokens are generated, instead of waiting for the full response.
- **Endpoint**: A specific URL path for an API action, such as `/api/generate` or `/api/chat`.

## Intuition

Think of Ollama as a local "model service" on your laptop. Instead of calling a cloud API, your script calls `http://localhost:11434`. The model still does the same core job from Module 6—predict next tokens—but Ollama wraps the operational details: loading weights, applying a prompt template, exposing an API, and streaming tokens back.

A Modelfile is like a Dockerfile for model behavior: it does not train the model, but it packages configuration choices (base model, default system prompt, temperature) into a reusable local artifact.

## Formal explanation

### Ollama workflow

The common lifecycle is:

1. **Pull a model**: fetch model artifacts.
2. **Run or serve**: load model into memory and generate.
3. **Configure**: set parameters per request or via Modelfile.
4. **Integrate**: call the local REST API from scripts/apps.

Typical CLI commands (real commands, run only when Ollama is installed):

```bash
# List local models
ollama list

# Download a small model (example)
ollama pull llama3.2:3b

# Interactive chat
ollama run llama3.2:3b

# One-shot prompt
ollama run llama3.2:3b "Explain quantization in one sentence"

# Start server (usually auto-started by app install)
ollama serve
```

### Modelfile (conceptual)

A Modelfile defines defaults. Example:

```text
FROM llama3.2:3b
SYSTEM "You are a concise Python tutor."
PARAMETER temperature 0.2
PARAMETER num_ctx 4096
```

This means: start from the `llama3.2:3b` model, apply a tutor system prompt, and set default generation parameters.

### REST API contract

Ollama exposes a local API (default `http://localhost:11434`). Two common endpoints:

- `POST /api/generate` — prompt in, completion out (single prompt style)
- `POST /api/chat` — message list in, assistant message out (chat style)

A minimal generate request body:

```json
{
  "model": "llama3.2:3b",
  "prompt": "Write a haiku about caching.",
  "stream": false,
  "options": {"temperature": 0.2, "num_predict": 80}
}
```

A minimal chat request body:

```json
{
  "model": "llama3.2:3b",
  "messages": [
    {"role": "system", "content": "You are helpful."},
    {"role": "user", "content": "What is a token?"}
  ],
  "stream": false
}
```

### Streaming

When `"stream": true`, the server sends multiple JSON objects (chunked over time). Each chunk contains a partial response and a flag like `done`. The client must:

1. read chunks in order,
2. append `response`/message content,
3. stop when `done` is true.

Streaming improves perceived latency because the user sees text sooner, even if total generation time is similar.

### Parameters (practical)

- **temperature**: randomness (lower = more deterministic).
- **top_p / top_k**: sampling filters (from Module 6).
- **num_predict**: max tokens to generate.
- **num_ctx**: context window size used by runtime/model config.

## Worked example

### Example 1: estimate a safe local setup

You have a 24 GB Mac and want a local coding assistant.

- Choose `llama3.2:3b` in 4-bit quantized form (small, fast enough for interactive use).
- Rough memory intuition (weights only): 3B parameters * 4 bits / 8 = 1.5 GB for weights, plus runtime overhead (KV cache, buffers, OS/apps). In practice you should budget several GB total.
- Set `num_ctx=4096` for moderate files and `temperature=0.2` for code explanations.

This is a reasoned choice, not a guarantee: actual memory use depends on runtime, context length, and quantization implementation.

### Example 2: streaming chunks

Suppose a streamed response arrives as 3 chunks:

1. `{"response":"Local ", "done":false}`
2. `{"response":"LLMs ", "done":false}`
3. `{"response":"rock.", "done":true}`

The client concatenates in order: `"Local " + "LLMs " + "rock." = "Local LLMs rock."`

If you mishandle order or ignore `done`, you get corrupted output or hanging loops.

## Code example

Run: `python modules/07_working_with_llms_locally/notebooks/01_ollama_api_mock.py`

The script simulates the Ollama `/api/generate` contract offline (no server required). It:
- builds a request payload,
- validates required fields,
- simulates non-streaming and streaming responses,
- prints assembled output.

Real Ollama commands are included as comments in the script and in this lesson.

```bash
# Real API call example (requires Ollama running and model pulled)
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:3b",
  "prompt": "Give 3 bullet points on prompt engineering.",
  "stream": false
}'
```

## Common mistakes and pitfalls

- **Confusing model name with availability**: `model` in the request must be pulled locally (or available to the runtime).
- **Forgetting streaming handling**: streaming responses are chunks, not one final JSON string.
- **Setting context too large**: large `num_ctx` increases memory use and can slow generation.
- **Using high temperature for structured tasks**: JSON extraction and tool calls usually need low temperature.
- **Assuming Ollama trains models**: Ollama runs/serves models; training/fine-tuning is a different workflow (Module 8).

## Practice

1. 🟢 Write a valid `/api/chat` JSON request with a system prompt and one user message.
2. 🟡 Given 4 streamed chunks (with one out-of-order bug), reconstruct the intended text and identify the bug.
3. 🔴 Design a Modelfile for a "SQL tutor" that is concise, uses low randomness, and supports a 4096-token context.

## Recap

- Ollama packages local model running behind a CLI and REST API.
- Modelfiles capture reusable defaults (base model, system prompt, parameters).
- The key integration skill is understanding the request/response contract, including streaming.
- Good parameter choices (temperature, context, max tokens) matter as much as model choice for many tasks.

### Self-check questions

1. What is the difference between `ollama run` and calling `/api/generate`?
2. Why does streaming require chunk assembly logic?
3. Which parameter would you lower first for more deterministic JSON output?

## Further reading

- Ollama documentation: https://ollama.com/docs
- Ollama API docs: https://github.com/ollama/ollama/blob/main/docs/api.md
- Ollama Modelfile reference: https://github.com/ollama/ollama/blob/main/docs/modelfile.md
