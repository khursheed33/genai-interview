"""Module 10 Notebook 02: ReAct-style loop with think/act/observe (offline).

Run:
    python modules/10_agents_and_tool_use/notebooks/02_react_loop.py
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Step:
    kind: str
    content: str


@dataclass
class AgentState:
    goal: str
    steps: list[Step] = field(default_factory=list)
    plan: list[str] = field(default_factory=list)
    done: bool = False


def tool_search(query: str) -> str:
    if "vpn" in query.lower():
        return "it_policy.md"
    if "mfa" in query.lower():
        return "security.md"
    return "none"


def tool_read(path: str) -> str:
    files = {
        "it_policy.md": "VPN is required for remote access.",
        "security.md": "Use MFA for all internal systems.",
    }
    return files.get(path, "missing file")


def observed_text(state: AgentState) -> str:
    return " ".join(s.content for s in state.steps if s.kind == "observation").lower()


def react_decide(state: AgentState) -> tuple[str, Step, dict]:
    observed = observed_text(state)
    if "it_policy.md" not in observed:
        return ("search", Step("thought", "Find the VPN policy document."), {"query": "vpn"})
    if "vpn is required for remote access" not in observed:
        return ("read", Step("thought", "Read the VPN policy document."), {"path": "it_policy.md"})
    if "security.md" not in observed:
        return ("search", Step("thought", "Find the MFA policy document."), {"query": "mfa"})
    if "use mfa for all internal systems" not in observed:
        return ("read", Step("thought", "Read the MFA policy document."), {"path": "security.md"})
    return ("finish", Step("thought", "Have enough evidence to answer."), {})


def main() -> None:
    state = AgentState(
        goal="What is the VPN rule and which doc mentions MFA?",
        plan=["find VPN doc", "read VPN doc", "find MFA doc", "read MFA doc", "summarize"],
    )
    tools = {"search": tool_search, "read": tool_read}
    seen_actions: set[str] = set()
    step_count = 0
    max_steps = 8

    print("=== ReAct trace ===")
    print("Goal:", state.goal)
    print("Plan:", state.plan)

    while not state.done and step_count < max_steps:
        step_count += 1
        tool_name, thought, args = react_decide(state)
        state.steps.append(thought)

        if tool_name == "finish":
            state.done = True
            state.steps.append(
                Step(
                    "final",
                    "VPN is required for remote access. MFA is required for internal systems. [it_policy.md, security.md]",
                )
            )
            break

        key = f"{tool_name}:{sorted(args.items())}"
        if key in seen_actions:
            state.steps.append(Step("observation", "duplicate action detected; forcing finish"))
            state.done = True
            break
        seen_actions.add(key)

        result = tools[tool_name](**args)
        state.steps.append(Step("action", f"{tool_name}({args})"))
        state.steps.append(Step("observation", result))

    for s in state.steps:
        print(f"[{s.kind}] {s.content}")

    final_steps = [s for s in state.steps if s.kind == "final"]
    assert state.done
    assert final_steps and "VPN is required" in final_steps[0].content
    assert step_count <= max_steps
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
