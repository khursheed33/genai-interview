# Module 6 — Transformers & LLMs

## Goals

- Understand the Transformer architecture and why it replaced recurrent sequence models for many tasks.
- Explain self-attention, multi-head attention, positional encodings, and decoder-only building blocks with hand-worked math.
- Build and train a tiny decoder-only mini-GPT in PyTorch on a small inline text corpus.
- Understand pretraining, scaling intuition, inference/sampling, quantization, and model-family tradeoffs for a 24 GB Mac.
- Reason clearly about LLM limitations, hallucinations, and basic evaluation.
- Connect tokens, model parameters, prompting, decoding, context, RAG, fine-tuning, tools, safety, and evaluation into a complete GenAI system.

## Prerequisites

- [Module 2 — Math Foundations](../02_math_foundations/README.md) (vectors/matrices, probability, information theory, optimization).
- [Module 4 — Deep Learning Fundamentals](../04_deep_learning_fundamentals/README.md) (neural networks, backprop, PyTorch, training diagnostics).
- [Module 5 — NLP Foundations](../05_nlp_foundations/README.md) (tokenization, embeddings, language modeling, attention preview).

## Estimated Time

20–28 hours

## Lessons

| # | Lesson | File | Time |
|---|---|---|---:|
| 1 | Transformer Architecture | [lessons/01_transformer_architecture.md](lessons/01_transformer_architecture.md) | 2.0 hr |
| 2 | Self-Attention | [lessons/02_self_attention.md](lessons/02_self_attention.md) | 2.5 hr |
| 3 | Multi-Head Attention | [lessons/03_multi_head_attention.md](lessons/03_multi_head_attention.md) | 2.0 hr |
| 4 | Positional Encodings & RoPE | [lessons/04_positional_encodings_and_rope.md](lessons/04_positional_encodings_and_rope.md) | 2.0 hr |
| 5 | Building Blocks | [lessons/05_building_blocks.md](lessons/05_building_blocks.md) | 2.0 hr |
| 6 | Build a Mini-GPT | [lessons/06_build_mini_gpt.md](lessons/06_build_mini_gpt.md) | 4.0 hr |
| 7 | Pretraining & Scaling | [lessons/07_pretraining_and_scaling.md](lessons/07_pretraining_and_scaling.md) | 2.0 hr |
| 8 | Inference & Sampling | [lessons/08_inference_and_sampling.md](lessons/08_inference_and_sampling.md) | 2.0 hr |
| 9 | Quantization & Model Families | [lessons/09_quantization_and_model_families.md](lessons/09_quantization_and_model_families.md) | 2.5 hr |
| 10 | Limitations, Hallucination & Evaluation | [lessons/10_limitations_hallucination_evaluation.md](lessons/10_limitations_hallucination_evaluation.md) | 2.0 hr |
| 11 | Generative AI Core Concepts | [lessons/11_genai_core_concepts.md](lessons/11_genai_core_concepts.md) | 3.0 hr |

## Checkpoint

- Mini-project: train the tiny decoder-only mini-GPT from `notebooks/05_mini_gpt.py` on the inline corpus, generate samples at two temperatures, and write a short note explaining (1) what the model learned, (2) one failure/hallucination-like behavior, and (3) how sampling changed the output.

## What You Can Build After This

- A from-scratch mini-GPT (character-level) that trains and generates text locally.
- Small attention/positional-encoding/quantization calculators that explain LLM behavior with real numbers.
- A practical mental model for choosing and running small open-weight models on a 24 GB Mac (conceptual preparation for Module 7).
- A practical understanding of tokenization, logits, sampling controls, prompting, grounding, evaluation, and multimodal systems.

## Files

- `lessons/` — lesson notes
- `notebooks/` — runnable Python scripts (small inline data only; no model downloads)
- `exercises/06_exercises.md` — practice problems
- `solutions/06_solutions.md` — full solutions
- `quiz.md` — 15-question multiple-choice quiz with answer key

## Recommended practice sequence

1. Complete [Lesson 11: Generative AI Core Concepts](lessons/11_genai_core_concepts.md).
2. Run the sampling simulator and compare decoding controls.
3. Complete the Lesson 11 token-budget, decoding, grounding, and evaluation experiments.
4. Continue to [Module 7](../07_working_with_llms_locally/README.md) to run a local instruct model, then [Module 9](../09_rag_and_vector_search/README.md) to build retrieval-grounded applications.
