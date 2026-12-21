# Lesson 04 — Memory & State

## Why it matters

Agent quality depends on what it remembers. Too little state causes repetition; too much state causes context bloat and privacy issues.

## Prerequisites

- [Lesson 02 — ReAct & Planning](02_react_and_planning.md)
- [Module 7: Prompt Engineering](../../07_working_with_llms_locally/lessons/05_prompt_engineering.md)

## Key terms

- **State**: Current structured data the agent uses (goal, history, results).
- **Short-term memory**: Information kept in the current conversation/run.
- **Long-term memory**: Information persisted across runs.
- **Conversation history**: Ordered messages in the current session.
- **State machine**: Explicit states and allowed transitions.
- **Checkpoint**: Saved state at a point in time.
- **Context compaction**: Reducing history to fit the context window.
- **Summary memory**: Compressed summary of older conversation.
- **Key-value memory**: Stored facts indexed by keys.
- **PII (Personally Identifiable Information)**: Information that identifies a person.

## Intuition

Short-term memory is your desk during a task. Long-term memory is your filing cabinet. Keep the desk clear and the cabinet organized.

## Formal explanation

State can be modeled as:

$$
S_t = \{goal, step, history, artifacts, tool\_results, flags\}
$$

Transitions are controlled:

```text
IDLE -> PLANNING -> ACTING -> OBSERVING -> FINISHED/ERROR
```

### Compaction

When history grows:
1. keep last N messages verbatim
2. summarize older messages
3. store important facts as key-value entries

### Privacy

Do not persist secrets/PII by default. Provide deletion and retention policies.

## Worked example

Agent has 20 tool outputs. Context limit is near. It:
- keeps last 4 messages
- summarizes steps 1-16 into 3 bullet points
- stores `summary_path` as artifact
- continues with same goal

## Code example

Run: `python modules/10_agents_and_tool_use/notebooks/04_memory_state.py`

The script demonstrates a state machine plus simple summarization/compaction.

## Common mistakes and pitfalls

- **Unlimited history**: context overflow and higher cost.
- **No state transitions**: agent acts in invalid states.
- **Persisting secrets**: privacy/security risk.
- **No checkpoint**: can't resume after failure.
- **Summaries lose citations**: hard to verify.

## Practice

1. 🟢 Difference between short-term and long-term memory?
2. 🟡 When should you compact history?
3. 🔴 Design a state machine for a tool-using research agent.

## Recap

- Keep structured state, not just message history.
- Compact long histories and persist only appropriate data.
- Use explicit state transitions for reliability.

### Self-check questions

1. What is a checkpoint?
2. Why use a state machine?
3. What is PII?

## Further reading

- LangGraph persistence: https://langchain-ai.github.io/langgraph/how-tos/persistence/
- MemGPT paper: https://arxiv.org/abs/2310.08560
- OpenAI memory concepts: https://platform.openai.com/docs/assistants/overview
