# Module 10 — Agents & Tool Use

## Goals

- Define agents and choose when bounded autonomy helps.
- Implement a ReAct-style loop with a frozen step limit.
- Design tool schemas, validation, idempotency, and least-privilege access.
- Separate short-term and long-term memory/state.
- Explain MCP concepts and implement a local tool-use workflow.
- Handle loops, hallucinated tool calls, prompt injection via tool outputs, and human review.
- Build a GenAI harness that manages bounded context, memory, tools/MCP, traceability, and repeatable evaluation.

## Prerequisites

- [Module 7 — Working with LLMs Locally](../07_working_with_llms_locally/README.md)
- [Module 9 — RAG & Vector Search](../09_rag_and_vector_search/README.md)

## Estimated time

- 12–16 hours

## Lessons

| # | Lesson | File |
|---|---|---|
| 1 | What Are Agents? | [lessons/01_what_are_agents.md](lessons/01_what_are_agents.md) |
| 2 | ReAct & Planning | [lessons/02_react_and_planning.md](lessons/02_react_and_planning.md) |
| 3 | Tool Calling Deep Dive | [lessons/03_tool_calling_deep_dive.md](lessons/03_tool_calling_deep_dive.md) |
| 4 | Memory & State | [lessons/04_memory_and_state.md](lessons/04_memory_and_state.md) |
| 5 | MCP (Model Context Protocol) | [lessons/05_mcp_model_context_protocol.md](lessons/05_mcp_model_context_protocol.md) |
| 6 | Workflows: LangGraph & Framework-Free | [lessons/06_workflows_langgraph_and_framework_free.md](lessons/06_workflows_langgraph_and_framework_free.md) |
| 7 | Reliability & Failure Modes | [lessons/07_reliability_and_failure_modes.md](lessons/07_reliability_and_failure_modes.md) |
| 8 | GenAI Harness, Traceability & Evaluation | [lessons/08_genai_harness_traceability_and_evaluation.md](lessons/08_genai_harness_traceability_and_evaluation.md) |

## Checkpoint

- Mini-project: local "research & summarize" agent that searches local files, reads documents, and produces a cited summary with step limits. The runnable offline demo uses deterministic "model decisions" and real local file tools.

## What you can build after this

- A small tool-using agent with explicit control flow, memory, and guardrails.
- A traceable agent harness with validated tool calls, bounded memory, MCP integration, and an evaluation scorecard.

## Runtime note

- All notebooks run offline on CPU with tiny inline/local files.
- Real MCP/LangGraph/Ollama commands may be shown as commented examples, but no model download or service is required to run the scripts.

## Files

- `lessons/`
- `notebooks/`
- `exercises/10_exercises.md`
- `solutions/10_solutions.md`
- `quiz.md`
