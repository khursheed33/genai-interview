"""Module 10 Notebook 01: Minimal agent loop (offline simulation).

Run:
    python modules/10_agents_and_tool_use/notebooks/01_agent_loop.py
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Action:
    name: str
    args: dict


@dataclass
class State:
    goal: str
    step: int = 0
    observations: list[str] = field(default_factory=list)
    done: bool = False


def tool_search(query: str) -> str:
    data = {"vpn": "it_policy.md", "mfa": "security.md"}
    for key, value in data.items():
        if key in query.lower():
            return f"found: {value}"
    return "no results"


def tool_read(path: str) -> str:
    files = {
        "it_policy.md": "VPN is required for remote access.",
        "security.md": "Use MFA for all internal systems.",
    }
    return files.get(path, "file not found")


TOOLS = {"search": tool_search, "read": tool_read}


def decide(state: State) -> Action:
    """Toy decider: deterministic, no model download."""
    joined = " ".join(state.observations).lower()
    if "found: it_policy.md" not in joined:
        return Action("search", {"query": "vpn"})
    if "vpn is required for remote access" not in joined:
        return Action("read", {"path": "it_policy.md"})
    if "found: security.md" not in joined:
        return Action("search", {"query": "mfa"})
    if "use mfa for all internal systems" not in joined:
        return Action("read", {"path": "security.md"})
    return Action("finish", {})


def run_agent(goal: str, max_steps: int = 8) -> State:
    state = State(goal=goal)
    while not state.done and state.step < max_steps:
        state.step += 1
        action = decide(state)
        if action.name == "finish":
            state.done = True
            break
        if action.name not in TOOLS:
            state.observations.append(f"error: unknown tool {action.name}")
            continue
        result = TOOLS[action.name](**action.args)
        state.observations.append(f"step {state.step} {action.name}: {result}")
    return state


def main() -> None:
    state = run_agent("Summarize VPN and MFA policy", max_steps=8)
    print("=== Agent trace ===")
    print(f"goal: {state.goal}")
    for obs in state.observations:
        print("-", obs)
    print(f"done: {state.done}, steps: {state.step}")

    assert state.step <= 8
    assert state.done
    assert any("found: it_policy.md" in o for o in state.observations)
    assert any("found: security.md" in o for o in state.observations)
    assert any("VPN is required for remote access" in o for o in state.observations)
    assert any("Use MFA for all internal systems" in o for o in state.observations)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
