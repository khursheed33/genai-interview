# Lesson 03 — Tool Calling Deep Dive

## Why it matters

Tool calls are where agents touch the real world. Poor schemas or permissions can cause wrong actions, broken data, or security incidents.

## Prerequisites

- [Lesson 02 — ReAct & Planning](02_react_and_planning.md)
- [Module 7: Tool Calling Assistant](../../07_working_with_llms_locally/notebooks/06_tool_calling_assistant.py)

## Key terms

- **Tool schema**: Description of a tool's name, purpose, arguments, and types.
- **Argument validation**: Checking tool arguments before execution.
- **Allowlist**: Explicit list of permitted tools/actions.
- **Least privilege**: Giving an agent only the permissions it needs.
- **Idempotency**: Repeating the same operation has the same effect as doing it once.
- **Side effect**: A change caused by a tool (write file, send message, delete data).
- **Dry run**: Previewing an action without applying side effects.
- **Human-in-the-loop**: Requiring human approval before risky actions.
- **Error contract**: A consistent format for tool errors.
- **Rate limit**: Cap on how often a tool can be called.

## Intuition

An agent's tool call is like a form submitted by a junior assistant. Validate the form, check permissions, and confirm before destructive actions.

## Formal explanation

A tool definition should include:
- name
- purpose
- parameter names/types
- required vs optional parameters
- side-effect level (read/write/delete)
- example call

Validation pipeline:

```text
model output -> parse JSON -> validate schema -> allowlist check -> permission check -> dry run (optional) -> execute -> structured result
```

### Idempotency

For write tools, include an idempotency key so retries do not duplicate effects.

Example: `write_file(path, content, key=run_id)` can check if the same write already happened.

## Worked example

Tool: `read_file(path)`

Schema:
```json
{"name":"read_file","parameters":{"path":"string"}}
```

Call with `{"path":"../secrets.env"}`. Problems:
- outside allowed directory
- secret file

Fix: resolve path, restrict to workspace root, reject secret extensions.

## Code example

Run: `python modules/10_agents_and_tool_use/notebooks/03_tool_validation.py`

```python
def validate_path(path, root):
    resolved = (root / path).resolve()
    if root.resolve() not in resolved.parents and resolved != root.resolve():
        raise ValueError("path outside allowed root")
    return resolved
```

## Common mistakes and pitfalls

- **Trusting model-generated paths**: path traversal risk.
- **No schema validation**: wrong argument types crash tools.
- **Delete tools with no approval**: irreversible mistakes.
- **Returning raw exceptions to the model**: leaks internals/confuses loop.
- **No idempotency**: retries duplicate side effects.

## Practice

1. 🟢 What is an allowlist?
2. 🟡 Why is idempotency useful for write tools?
3. 🔴 Design a safe `delete_file` tool contract.

## Recap

- Tool schemas and validation are the agent's safety boundary.
- Use allowlists, least privilege, and approvals for risky actions.
- Return structured errors and support idempotency.

### Self-check questions

1. What is a side effect?
2. Why validate paths?
3. What does least privilege mean?

## Further reading

- OpenAI function calling: https://platform.openai.com/docs/guides/function-calling
- JSON Schema: https://json-schema.org/
- OWASP LLM Top 10: https://genai.owasp.org/llm-top-10/
