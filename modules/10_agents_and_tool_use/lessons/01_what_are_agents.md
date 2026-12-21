# Lesson 01 — What Are Agents?

## Why it matters

An LLM by itself responds once. An **agent** can observe, decide, act with tools, and repeat. This enables multi-step tasks, but also introduces new failure modes and costs.

## Prerequisites

- [Module 7: Tool Calling Assistant](../../07_working_with_llms_locally/notebooks/06_tool_calling_assistant.py)
- [Module 9: RAG Fundamentals](../../09_rag_and_vector_search/lessons/01_rag_fundamentals.md)

## Key terms

- **Agent**: A system that uses a model to choose actions and call tools to reach a goal.
- **Autonomy**: How much freedom the system has to choose its own next action.
- **Tool**: A function the agent can call (search, file reader, calculator, API).
- **Action**: A tool call produced by the agent.
- **Observation**: The result returned by a tool.
- **Loop**: Repeated decide-act-observe cycle.
- **State**: Information the agent keeps across steps.
- **Step limit**: Maximum number of loop iterations.
- **Deterministic control flow**: Fixed logic written by the developer.
- **Bounded autonomy**: Agent freedom constrained by rules, budgets, and allowed tools.

## Intuition

Think of a chef:
- A plain LLM is like asking for a recipe.
- An agent can check the fridge, fetch ingredients, and cook, step by step.
- Bounded autonomy means a recipe with clear limits and safety checks.

## Formal explanation

Agent loop:

```text
goal + state -> model decides next action -> tool executes -> observation -> update state -> repeat
```

Stop conditions:
- goal achieved
- step/token/time budget exhausted
- tool error threshold reached
- human approval required/denied

### When agents help

- Multi-step tasks with tool interactions
- Tasks where the next step depends on previous results
- Workflows needing memory and branching

### When agents are the wrong tool

- Single-step Q&A (use a direct LLM call)
- Tasks with fully known deterministic steps (write normal code)
- High-risk tasks without audit/approval

## Worked example

Goal: "Summarize VPN policy from local docs."

Naive chain: retrieve doc -> summarize (RAG; no agent needed).

Agent case: "Find the VPN doc, read it, verify the issue, then summarize with citations." It may:
1. search files for `vpn`
2. read `it_policy.md`
3. decide more context needed
4. read `security.md`
5. summarize

Each action consumes a step. Step limit 6 prevents runaway loops.

## Code example

Run: `python modules/10_agents_and_tool_use/notebooks/01_agent_loop.py`

```python
# Pseudocode
for step in range(max_steps):
    action = decide(state, question)
    if action.name == "finish":
        break
    observation = call_tool(action.name, action.args)
    state.append(observation)
```

## Common mistakes and pitfalls

- **Unbounded loops**: costs and confusion grow.
- **Too much autonomy**: unsafe actions.
- **No observability**: impossible to debug.
- **Using an agent for a simple task**: extra latency and failure surface.
- **Tool errors treated as facts**: corrupts reasoning.

## Practice

1. 🟢 Define agent, tool, observation.
2. 🟡 When is a direct LLM call better than an agent?
3. 🔴 Design stop conditions for an agent with a 5-minute time budget.

## Recap

- Agents decide and act across multiple steps.
- Bounded autonomy keeps them useful and safe.
- Prefer simple pipelines when tasks are single-step or deterministic.

### Self-check questions

1. What is an observation?
2. Why use a step limit?
3. Name one case where an agent is not appropriate.

## Further reading

- ReAct paper (Yao et al., 2022): https://arxiv.org/abs/2210.03629
- OpenAI function calling guide: https://platform.openai.com/docs/guides/function-calling
- LangChain agents concepts: https://python.langchain.com/docs/concepts/agents/
