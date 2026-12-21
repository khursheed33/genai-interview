# Module 12 — Safety, Guardrails & Responsible AI

## Goals

- Identify common AI harms, bias, privacy, transparency, and licensing concerns.
- Distinguish system-prompt rules from safety training and runtime guardrails.
- Build input/output filters including PII detection basics and refusal handling.
- Apply layered guardrails and classifier concepts.
- Defend against prompt injection/jailbreaks without relying on attack recipes.
- Plan and document structured red-teaming.
- Build a guardrail wrapper around a local model simulation with logging.

## Prerequisites

- [Module 7 — Working with LLMs Locally](../07_working_with_llms_locally/README.md)
- [Module 9 — RAG & Vector Search](../09_rag_and_vector_search/README.md)
- [Module 10 — Agents & Tool Use](../10_agents_and_tool_use/README.md)
- [Module 11 — Evaluation & Observability](../11_evaluation_and_observability/README.md)

## Estimated time

- 10–14 hours

## Lessons

| # | Lesson | File |
|---|---|---|
| 1 | Responsible AI Foundations | [lessons/01_responsible_ai_foundations.md](lessons/01_responsible_ai_foundations.md) |
| 2 | Alignment & Safety Training | [lessons/02_alignment_and_safety_training.md](lessons/02_alignment_and_safety_training.md) |
| 3 | Input & Output Filtering | [lessons/03_input_output_filtering.md](lessons/03_input_output_filtering.md) |
| 4 | Guardrails & Classifiers | [lessons/04_guardrails_and_classifiers.md](lessons/04_guardrails_and_classifiers.md) |
| 5 | Prompt Injection & Jailbreaks (Defensive) | [lessons/05_prompt_injection_and_jailbreaks_defensive.md](lessons/05_prompt_injection_and_jailbreaks_defensive.md) |
| 6 | Red Teaming Methodology | [lessons/06_red_teaming_methodology.md](lessons/06_red_teaming_methodology.md) |
| 7 | Building a Guardrail Layer | [lessons/07_building_a_guardrail_layer.md](lessons/07_building_a_guardrail_layer.md) |

## Checkpoint

- Mini-project: wrap a local LLM (simulated offline) in a guardrail layer with input validation, output filtering, and a red-team test report.

## Runtime note

- All notebooks run offline on CPU with tiny inline data. No external services or model downloads are required.

## Files

- `lessons/`
- `notebooks/`
- `exercises/12_exercises.md`
- `solutions/12_solutions.md`
- `quiz.md`
