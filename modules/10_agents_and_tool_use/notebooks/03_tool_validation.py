"""Module 10 Notebook 03: Tool schema validation and path safety (offline).

Run:
    python modules/10_agents_and_tool_use/notebooks/03_tool_validation.py
"""

from __future__ import annotations

from pathlib import Path

ALLOWED_TOOLS = {"read_file"}
ROOT = Path(__file__).resolve().parent / "outputs" / "agent_workspace"


def validate_call(name: str, args: dict) -> dict:
    """Validate a tool call against an allowlist and simple schema."""
    if name not in ALLOWED_TOOLS:
        raise ValueError(f"tool not allowed: {name}")
    if not isinstance(args, dict):
        raise ValueError("args must be a dict")
    if set(args) != {"path"}:
        raise ValueError("read_file expects exactly one arg: path")
    if not isinstance(args["path"], str) or not args["path"]:
        raise ValueError("path must be a non-empty string")
    return args


def safe_resolve(path_str: str, root: Path = ROOT) -> Path:
    """Resolve path and ensure it stays inside root."""
    root_r = root.resolve()
    candidate = (root_r / path_str).resolve()
    if candidate != root_r and root_r not in candidate.parents:
        raise ValueError("path outside allowed root")
    return candidate


def read_file(path: str) -> str:
    p = safe_resolve(path)
    if not p.is_file():
        return "error: file not found"
    return p.read_text(encoding="utf-8")


def execute_tool(name: str, args: dict) -> str:
    try:
        validated = validate_call(name, args)
    except ValueError as e:
        return f"validation_error: {e}"
    try:
        return read_file(validated["path"])
    except ValueError as e:
        return f"validation_error: {e}"


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / "notes.md").write_text("VPN is required for remote access.", encoding="utf-8")

    calls = [
        ("read_file", {"path": "notes.md"}),
        ("delete_file", {"path": "notes.md"}),  # not allowed
        ("read_file", {"path": "../../etc/hosts"}),  # path traversal
        ("read_file", {"path": 123}),  # bad type
    ]

    print("=== Tool validation results ===")
    results = []
    for name, args in calls:
        result = execute_tool(name, args)
        results.append(result)
        print(f"{name}({args}) -> {result}")

    assert results[0].startswith("VPN is required")
    assert results[1].startswith("validation_error: tool not allowed")
    assert results[2].startswith("validation_error: path outside")
    assert results[3].startswith("validation_error: path must")
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
