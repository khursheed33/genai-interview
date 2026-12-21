"""Module 10 Notebook 04: State machine + history compaction (offline).

Run:
    python modules/10_agents_and_tool_use/notebooks/04_memory_state.py
"""

from __future__ import annotations

from dataclasses import dataclass, field

ALLOWED = {
    "IDLE": {"PLANNING"},
    "PLANNING": {"ACTING"},
    "ACTING": {"OBSERVING", "ERROR"},
    "OBSERVING": {"ACTING", "FINISHED", "ERROR"},
    "ERROR": {"IDLE"},
    "FINISHED": set(),
}


@dataclass
class AgentMemory:
    goal: str
    state: str = "IDLE"
    history: list[str] = field(default_factory=list)
    facts: dict[str, str] = field(default_factory=dict)
    steps: int = 0

    def transition(self, new_state: str) -> None:
        if new_state not in ALLOWED.get(self.state, set()):
            raise ValueError(f"invalid transition {self.state} -> {new_state}")
        self.state = new_state

    def add(self, event: str) -> None:
        self.history.append(event)
        self.steps += 1

    def compact(self, keep_last: int = 4) -> str:
        """Summarize older history; keep recent items verbatim."""
        if len(self.history) <= keep_last:
            return "no compaction needed"
        old = self.history[:-keep_last]
        recent = self.history[-keep_last:]
        summary = f"Summary of {len(old)} earlier steps: " + "; ".join(old[:3]) + " ..."
        self.history = [summary] + recent
        return summary


def main() -> None:
    mem = AgentMemory(goal="Research local VPN policy")
    mem.transition("PLANNING")
    mem.add("plan: search, read, summarize")
    mem.transition("ACTING")
    mem.add("action: search('vpn') -> it_policy.md")
    mem.transition("OBSERVING")
    mem.add("observation: VPN required for remote access")
    mem.facts["vpn_rule"] = "VPN is required for remote access."

    for i in range(8):
        mem.add(f"filler observation {i}")

    print("=== State machine ===")
    print("current state:", mem.state)
    print("history length before compaction:", len(mem.history))

    summary = mem.compact(keep_last=3)
    print("compaction:", summary)
    print("history length after compaction:", len(mem.history))
    print("facts:", mem.facts)

    # Invalid transition demonstration.
    mem.transition("ACTING")
    try:
        mem.transition("FINISHED")  # invalid from ACTING
    except ValueError as e:
        print("invalid transition caught:", e)

    assert mem.facts["vpn_rule"].startswith("VPN is required")
    assert len(mem.history) <= 4
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
