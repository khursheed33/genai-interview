# Lesson 06 — Workflows: LangGraph & Framework-Free

## Why it matters

Agent systems are workflows with state. You can implement them directly in Python or with a framework like **LangGraph**. Understanding the raw pattern first makes frameworks easier and safer.

## Prerequisites

- [Lesson 04 — Memory & State](04_memory_and_state.md)
- [Lesson 05 — MCP](05_mcp_model_context_protocol.md)

## Key terms

- **Workflow**: Ordered steps with branches and state updates.
- **Graph**: Nodes (steps) connected by edges (transitions).
- **Node**: A function that updates state.
- **Edge**: A transition between nodes, sometimes conditional.
- **LangGraph**: A framework for stateful, graph-based LLM workflows.
- **Framework-free**: Implemented directly with plain Python.
- **Conditional edge**: Branch based on state.
- **Checkpointing**: Saving graph state to resume later.
- **Human-in-the-loop**: Pause for approval.
- **Determinism**: Same inputs/state produce same outputs.

## Intuition

A graph makes the workflow visible:

```text
start -> plan -> tool -> check --> (need more? -> tool) --> finish
```

## Formal explanation

A graph workflow defines:
- state schema
- node functions `next_state = node(state)`
- edges/conditions
- stop condition

Framework-free loop:

```python
while not done and steps < limit:
    state = step(state)
```

LangGraph conceptual example (reference only):

```python
from langgraph.graph import StateGraph, END
# Define state, nodes, edges, then compile and run.
```

Choose framework-free when:
- workflow is small
- you need full control/transparency

Choose LangGraph when:
- branching/checkpointing/human approval grows
- team wants standard structure

## Worked example

Research graph:
- `search` -> `read` -> `verify` -> branch:
  - if enough evidence -> `summarize`
  - else -> `search` again
- stop after 6 steps.

## Code example

Run: `python modules/10_agents_and_tool_use/notebooks/06_graph_workflow.py`

The script implements a tiny state graph in pure Python, with conditional branching and a step limit.

## Common mistakes and pitfalls

- **Hidden state mutations**: hard to debug; prefer explicit updates.
- **Cycles without limits**: infinite loops.
- **Framework magic before fundamentals**: harder to debug.
- **No checkpoint for long runs**: restart from scratch.
- **No approval pause for risky nodes**: unsafe actions.

## Practice

1. 🟢 What are nodes and edges in a workflow graph?
2. 🟡 When would you use LangGraph over plain Python?
3. 🔴 Draw a graph for "search -> read -> verify -> summarize" with a retry branch.

## Recap

- Agent workflows are stateful graphs.
- Plain Python is enough for small loops; LangGraph helps as complexity grows.
- Always include stop conditions and explicit state updates.

### Self-check questions

1. What is a conditional edge?
2. Why use checkpoints?
3. What does a node do?

## Further reading

- LangGraph docs: https://langchain-ai.github.io/langgraph/
- Workflow patterns: https://arxiv.org/abs/2308.08155
- State machine concepts: https://en.wikipedia.org/wiki/Finite-state_machine
