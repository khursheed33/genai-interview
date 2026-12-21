# Lesson 02 — ReAct & Planning

## Why it matters

Agents need a control pattern. **ReAct** alternates reasoning and acting so each decision uses fresh tool results. Planning adds an explicit high-level plan before acting.

## Prerequisites

- [Lesson 01 — What Are Agents?](01_what_are_agents.md)

## Key terms

- **ReAct**: A pattern that interleaves reasoning, acting (tool calls), and observing.
- **Thought**: The model's short reasoning note before an action.
- **Action**: The tool call chosen by the model.
- **Observation**: Tool output fed back into the agent.
- **Plan**: A short ordered list of steps.
- **Task decomposition**: Splitting a goal into smaller steps.
- **Replanning**: Updating the plan after new observations.
- **Step budget**: Maximum loop iterations.
- **Terminal state**: A final state where the agent stops (done or failed).
- **Reflection**: Explicit self-check after an observation.

## Intuition

ReAct is "think, try, look, adjust". Planning is "make a rough map before walking".

```text
Thought -> Action -> Observation -> Thought -> Action -> ... -> Final
```

## Formal explanation

ReAct state at step $t$:

$$
S_t = (goal, history_{t}, plan_t)
$$

where history contains prior thoughts/actions/observations.

Planning variants:
- **Plan-then-execute**: write a plan first, then follow it.
- **Replan**: revise plan when observations contradict assumptions.
- **Reflexion**: add reflection after failures.

Practical control: cap steps and enforce tool allowlists.

## Worked example

Goal: "What is the VPN rule and which doc mentions MFA?"

Step 1 Thought: Search for VPN. Action: `search(query="vpn")`. Observation: `it_policy.md`.
Step 2 Thought: Read doc. Action: `read(path="it_policy.md")`. Observation: "VPN is required for remote access."
Step 3 Thought: Need MFA. Action: `search(query="MFA")`. Observation: `security.md`.
Step 4 Thought: Read doc. Action: `read(path="security.md")`. Observation: "Use MFA..."
Step 5 Action: `finish` with cited answer.

## Code example

Run: `python modules/10_agents_and_tool_use/notebooks/02_react_loop.py`

The script uses a deterministic toy "decider" (no model downloads) to show the loop, thoughts, actions, observations, and final answer.

## Common mistakes and pitfalls

- **Long thoughts leak confusion**: keep them short.
- **No replanning**: stuck when first assumption is wrong.
- **Repeating the same action**: detect duplicates.
- **Too many steps**: add budget checks.
- **Hidden tool errors**: log and expose them.

## Practice

1. 🟢 List the ReAct cycle in order.
2. 🟡 Why might an agent need to replan?
3. 🔴 Add duplicate-action detection to a ReAct loop design.

## Recap

- ReAct interleaves reasoning, action, and observation.
- Planning can improve structure; replanning handles surprises.
- Budgets and duplicate checks keep loops safe.

### Self-check questions

1. What is an action in ReAct?
2. What triggers replanning?
3. Why cap steps?

## Further reading

- ReAct: https://arxiv.org/abs/2210.03629
- Reflexion: https://arxiv.org/abs/2303.11366
- LangGraph concepts: https://langchain-ai.github.io/langgraph/concepts/low_level/
