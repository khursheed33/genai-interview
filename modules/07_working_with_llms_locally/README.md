# Module 7 — Working with LLMs Locally

## Goals

- Run and reason about local LLM workflows on a Mac using Ollama, Hugging Face Transformers, and MLX-LM.
- Understand model files, quantized formats (especially GGUF), and the memory/latency tradeoffs that matter on 24 GB Apple Silicon.
- Write prompts that are clear, testable, and structured for reliable outputs.
- Understand tool/function calling as a controlled contract: schema, validation, execution, and final response.
- Build small offline simulations that teach the same API and control-flow patterns used by real local LLM stacks.

## Prerequisites

- [Module 0 — Setup & Tooling](../00_setup_and_tooling/README.md) (Python env, Ollama/MLX awareness, verification mindset).
- [Module 6 — Transformers & LLMs](../06_transformers_and_llms/README.md) (tokens, logits, sampling, quantization basics, model families).

## Estimated Time

8–12 hours

## Lessons

| # | Lesson | File | Time |
|---|---|---|---:|
| 1 | Ollama Basics | [lessons/01_ollama_basics.md](lessons/01_ollama_basics.md) | 1.5 hr |
| 2 | Hugging Face Transformers Local | [lessons/02_huggingface_transformers_local.md](lessons/02_huggingface_transformers_local.md) | 2.0 hr |
| 3 | MLX-LM on Apple Silicon | [lessons/03_mlx_lm.md](lessons/03_mlx_lm.md) | 1.5 hr |
| 4 | llama.cpp and GGUF | [lessons/04_llama_cpp_and_gguf.md](lessons/04_llama_cpp_and_gguf.md) | 2.0 hr |
| 5 | Prompt Engineering | [lessons/05_prompt_engineering.md](lessons/05_prompt_engineering.md) | 1.5 hr |
| 6 | Function Calling and Tool Use | [lessons/06_function_calling_and_tool_use.md](lessons/06_function_calling_and_tool_use.md) | 2.0 hr |

## Checkpoint

- Mini-project: build a local-assistant design note plus a runnable offline demo that (1) selects a model format for a 24 GB Mac with a memory calculation, (2) uses a structured prompt that requests JSON output, (3) validates a tool call against a schema, (4) executes a safe local tool with a step limit, and (5) returns a final user-facing answer. Use `notebooks/06_tool_calling_assistant.py` as the starting point.

## What You Can Build After This

- A local LLM script that can talk to an Ollama-style API contract (or an offline simulation when services/models are unavailable).
- A prompt template library for zero-shot, few-shot, chain-of-thought, and structured JSON outputs.
- A tiny tool-using assistant loop with schema validation and safe execution limits.
- A practical model-selection checklist for running 3B–8B quantized models on Apple Silicon.

## Files

- `lessons/` — lesson notes
- `notebooks/` — runnable Python scripts (offline simulations with small inline data; real commands shown as comments)
- `exercises/07_exercises.md` — practice problems
- `solutions/07_solutions.md` — full solutions
- `quiz.md` — 15-question multiple-choice quiz with answer key
