"""
Lesson 06 demo: tiny tool-calling assistant loop (offline simulation).

Features:
- tool schema registry
- strict argument validation
- allowlisted tools (calculator, search_docs)
- safe calculator (restricted characters)
- step limit
- final answer path

No network, no external model. The "model" is a scripted policy for teaching.

Run:
    python modules/07_working_with_llms_locally/notebooks/06_tool_calling_assistant.py
"""

from __future__ import annotations

import ast
import json
import operator
from typing import Any, Callable


# --- Local "documents" index for the search tool (inline data only) ---
DOC_INDEX = {
    "ollama basics": "modules/07_working_with_llms_locally/lessons/01_ollama_basics.md",
    "transformers local": "modules/07_working_with_llms_locally/lessons/02_huggingface_transformers_local.md",
    "mlx lm": "modules/07_working_with_llms_locally/lessons/03_mlx_lm.md",
    "gguf quantization": "modules/07_working_with_llms_locally/lessons/04_llama_cpp_and_gguf.md",
    "prompt engineering": "modules/07_working_with_llms_locally/lessons/05_prompt_engineering.md",
    "tool calling": "modules/07_working_with_llms_locally/lessons/06_function_calling_and_tool_use.md",
}


# --- Tool schemas (simple JSON-schema-like dicts for teaching) ---
TOOL_SCHEMAS: dict[str, dict[str, Any]] = {
    "calculator": {
        "description": "Evaluate a simple math expression.",
        "parameters": {
            "type": "object",
            "required": ["expression"],
            "properties": {
                "expression": {"type": "string"},
            },
            "additionalProperties": False,
        },
    },
    "search_docs": {
        "description": "Search local lesson docs by keyword.",
        "parameters": {
            "type": "object",
            "required": ["query"],
            "properties": {
                "query": {"type": "string"},
            },
            "additionalProperties": False,
        },
    },
}


class ToolValidationError(ValueError):
    pass


def validate_tool_call(call: dict[str, Any], schemas: dict[str, dict[str, Any]]) -> None:
    if not isinstance(call, dict):
        raise ToolValidationError("Tool call must be an object")
    for key in ["tool", "arguments"]:
        if key not in call:
            raise ToolValidationError(f"Missing key: {key}")

    tool_name = call["tool"]
    if tool_name not in schemas:
        raise ToolValidationError(f"Tool not allowed: {tool_name}")

    args = call["arguments"]
    schema = schemas[tool_name]["parameters"]
    if not isinstance(args, dict):
        raise ToolValidationError("arguments must be an object")

    required = schema.get("required", [])
    for req in required:
        if req not in args:
            raise ToolValidationError(f"Missing required argument: {req}")

    if schema.get("additionalProperties") is False:
        allowed = set(schema.get("properties", {}).keys())
        extra = set(args.keys()) - allowed
        if extra:
            raise ToolValidationError(f"Unexpected arguments: {sorted(extra)}")

    props = schema.get("properties", {})
    for name, prop in props.items():
        if name in args and prop.get("type") == "string" and not isinstance(args[name], str):
            raise ToolValidationError(f"Argument '{name}' must be a string")


# --- Safe calculator implementation ---
_ALLOWED_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_ALLOWED_UNARY_OPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _eval_ast(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _eval_ast(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BIN_OPS:
        left = _eval_ast(node.left)
        right = _eval_ast(node.right)
        return float(_ALLOWED_BIN_OPS[type(node.op)](left, right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY_OPS:
        return float(_ALLOWED_UNARY_OPS[type(node.op)](_eval_ast(node.operand)))
    raise ValueError("Unsupported expression")


def calculator(expression: str) -> dict[str, Any]:
    allowed_chars = set("0123456789+-*/(). %")
    if not expression.strip():
        return {"ok": False, "error": "Expression is empty"}
    if any(ch not in allowed_chars for ch in expression):
        return {"ok": False, "error": "Expression contains unsupported characters"}
    try:
        tree = ast.parse(expression, mode="eval")
        result = _eval_ast(tree)
    except Exception as exc:
        return {"ok": False, "error": f"Invalid expression: {exc}"}
    return {"ok": True, "result": result}


def search_docs(query: str) -> dict[str, Any]:
    q = query.lower().strip()
    matches = []
    for key, path in DOC_INDEX.items():
        if q in key or any(token in key for token in q.split()):
            matches.append({"title": key, "path": path})
    # Deduplicate while preserving order
    seen = set()
    unique = []
    for m in matches:
        if m["path"] in seen:
            continue
        seen.add(m["path"])
        unique.append(m)
    return {"ok": True, "query": query, "matches": unique[:3]}


TOOLS: dict[str, Callable[..., dict[str, Any]]] = {
    "calculator": calculator,
    "search_docs": search_docs,
}


def execute_tool_call(call: dict[str, Any]) -> dict[str, Any]:
    validate_tool_call(call, TOOL_SCHEMAS)
    tool_name = call["tool"]
    args = call["arguments"]
    return TOOLS[tool_name](**args)


# --- Offline scripted "model" for demonstration ---
def mock_model_step(user_question: str, history: list[dict[str, Any]]) -> dict[str, Any]:
    """Return either a tool call or a final answer based on simple rules."""
    has_calc = any(h.get("type") == "tool_result" and h.get("tool") == "calculator" for h in history)
    has_search = any(h.get("type") == "tool_result" and h.get("tool") == "search_docs" for h in history)

    if "(12*3)+4" in user_question and not has_calc:
        return {"type": "tool_call", "tool": "calculator", "arguments": {"expression": "(12*3)+4"}}
    if "ollama" in user_question.lower() and not has_search:
        return {"type": "tool_call", "tool": "search_docs", "arguments": {"query": "ollama lesson"}}

    # Final answer once tool results are available.
    calc_result = next(
        (h["result"] for h in history if h.get("type") == "tool_result" and h.get("tool") == "calculator"),
        None,
    )
    search_result = next(
        (h["result"] for h in history if h.get("type") == "tool_result" and h.get("tool") == "search_docs"),
        None,
    )
    answer_parts = []
    if calc_result and calc_result.get("ok"):
        answer_parts.append(f"(12*3)+4 = {int(calc_result['result'])}.")
    if search_result and search_result.get("ok") and search_result["matches"]:
        answer_parts.append(f"Ollama lesson: {search_result['matches'][0]['path']}")
    if not answer_parts:
        answer_parts.append("I could not complete the request with the available tools.")
    return {"type": "final", "answer": " ".join(answer_parts)}


def run_assistant(user_question: str, max_steps: int = 4) -> dict[str, Any]:
    history: list[dict[str, Any]] = []
    for step in range(1, max_steps + 1):
        model_output = mock_model_step(user_question, history)
        print(f"\nStep {step} model output:")
        print(json.dumps(model_output, indent=2))

        if model_output["type"] == "final":
            return {"ok": True, "answer": model_output["answer"], "steps": step, "history": history}

        if model_output["type"] == "tool_call":
            call = {"tool": model_output["tool"], "arguments": model_output["arguments"]}
            try:
                result = execute_tool_call(call)
            except Exception as exc:
                result = {"ok": False, "error": str(exc)}
            history.append({"type": "tool_call", **call})
            history.append({"type": "tool_result", "tool": call["tool"], "result": result})
            print("Tool result:")
            print(json.dumps(result, indent=2))
            continue

        return {"ok": False, "error": "Unknown model output type", "history": history}

    return {"ok": False, "error": "Step limit reached", "history": history}


def main() -> None:
    print("=== Tool-calling assistant demo (offline) ===")
    question = "What is (12*3)+4, and where is the Ollama lesson?"
    print("User question:", question)

    result = run_assistant(question, max_steps=4)
    print("\n=== Final result ===")
    print(json.dumps({"ok": result["ok"], "answer": result.get("answer"), "steps": result.get("steps")}, indent=2))

    print("\n=== Validation failure demo ===")
    bad_call = {
        "tool": "calculator",
        "arguments": {"expression": "__import__('os').system('echo hacked')"},
    }
    print("Bad tool call:", json.dumps(bad_call))
    print("Execution result:", json.dumps(execute_tool_call(bad_call), indent=2))

    # The bad call passes schema validation (it's a string) but fails safe execution.
    # Also show a schema-level failure:
    bad_schema_call = {"tool": "search_docs", "arguments": {"query": 123}}
    try:
        validate_tool_call(bad_schema_call, TOOL_SCHEMAS)
    except Exception as exc:
        print("Schema validation error:", exc)


if __name__ == "__main__":
    main()
