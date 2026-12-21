"""Module 10 Notebook 06: Framework-free state graph workflow (offline).

Run:
    python modules/10_agents_and_tool_use/notebooks/06_graph_workflow.py
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class GraphState:
    question: str
    results: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    node: str = "search"
    steps: int = 0
    answer: str | None = None


def node_search(state: GraphState) -> GraphState:
    state.results.append("it_policy.md" if "vpn" in state.question.lower() else "none")
    state.node = "read"
    return state


def node_read(state: GraphState) -> GraphState:
    if state.results and state.results[-1] == "it_policy.md":
        state.evidence.append("VPN is required for remote access.")
    state.node = "verify"
    return state


def node_verify(state: GraphState) -> GraphState:
    if state.evidence:
        state.node = "summarize"
    else:
        state.node = "search"
    return state


def node_summarize(state: GraphState) -> GraphState:
    state.answer = f"{state.evidence[0]} [it_policy.md]"
    state.node = "end"
    return state


NODES = {
    "search": node_search,
    "read": node_read,
    "verify": node_verify,
    "summarize": node_summarize,
}


def run_graph(question: str, max_steps: int = 8) -> GraphState:
    state = GraphState(question=question)
    while state.node != "end" and state.steps < max_steps:
        state.steps += 1
        state = NODES[state.node](state)
    return state


def main() -> None:
    print("=== Framework-free graph workflow ===")
    state = run_graph("What is the VPN rule?", max_steps=8)
    print("nodes visited:", state.steps)
    print("results:", state.results)
    print("evidence:", state.evidence)
    print("answer:", state.answer)

    # Failure path: no evidence, verify loops back to search until step limit.
    bad = run_graph("unknown topic", max_steps=5)
    print("\nno-evidence case:")
    print("steps:", bad.steps, "final node:", bad.node, "answer:", bad.answer)

    assert state.answer and "VPN is required" in state.answer
    assert bad.steps == 5 and bad.node != "end"
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
