# Tool-Using Research Assistant

## Goal

Build a local assistant that can search and read a chosen folder of notes and use a calculator, then produce a concise report with citations. The model proposes tool calls; application code validates and executes them.

Study [Module 10 Lesson 08](../../modules/10_agents_and_tool_use/lessons/08_genai_harness_traceability_and_evaluation.md) first for the harness/MCP boundaries, memory policy, trace example, and evaluation approach.

## What to implement

- A small allowlist of tools: search files, read a selected file, and calculate basic arithmetic.
- A strict schema for each tool's name and arguments.
- A controller that checks tool name, argument types, path scope, and call limits before execution.
- A bounded agent loop with maximum steps, timeout, and clear tool-error observations.
- Final report with citations to file paths and a record of which tools were called.
- A mock model/tool adapter so controller tests do not require a live model.
- A trace for each run with model/prompt version, spans, tool outcomes, source references, token counts, and redacted result summaries.
- A small versioned evaluation set that checks answer support, citation validity, policy compliance, and step budget.

## Example task

`Find my notes about temperature and top-k, compare their definitions, and calculate the average of 0.2, 0.7, and 1.2.`

The assistant should search the allowed notes directory, read only matched files, calculate `0.7`, and cite the source paths for the comparison.

## Acceptance criteria

- The agent cannot read outside the configured notes directory.
- Unknown tools, malformed arguments, repeated loops, and timeouts fail safely and visibly.
- Tool outputs are treated as data and cannot silently replace system policy.
- All actions are read-only; there is no arbitrary shell or code execution tool.
- Tests cover path traversal attempts, invalid schemas, denied calls, tool errors, and maximum-step exhaustion.

## Suggested implementation order

1. Implement the tools and their input schemas without an LLM.
2. Add controller policy and unit tests.
3. Add a model adapter and a bounded tool-call loop.
4. Add citations and a compact execution trace.
5. Run adversarial tests with misleading instructions inside searched files.

## Constraints

- Use least privilege and read-only access.
- Require explicit human confirmation before adding any future write-capable tool.
- Never execute model-generated text as a command.
