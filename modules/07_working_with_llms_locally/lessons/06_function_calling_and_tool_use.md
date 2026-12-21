# Lesson 06 — Function Calling and Tool Use

## Why it matters

LLMs are good at language, but real applications need actions: calculations, database lookups, file search, API calls. Tool (function) calling gives the model a structured way to request an action, while your code stays in control of execution. This pattern is the foundation of reliable assistants and agents.

## Prerequisites

- [Lesson 05: Prompt Engineering](05_prompt_engineering.md)
- [Module 1: Python for AI](../../01_python_for_ai/README.md) (basic Python functions and data handling)
- Basic JSON schema thinking

## Key terms

- **Tool**: A function or capability your program exposes to the model (e.g., calculator, file search).
- **Function calling**: A model output pattern where the model requests a tool by name with structured arguments.
- **Tool schema**: A description of a tool's name, purpose, and argument types/requirements.
- **Argument validation**: Checking that tool arguments match the schema before execution.
- **Tool execution**: Running the requested tool in code and returning the result to the assistant loop.
- **Tool result**: The structured output produced by a tool (success data or error).
- **Orchestration loop**: The control flow that alternates between model decisions and tool executions until a final answer is ready.
- **Step limit**: A maximum number of tool-calling iterations to prevent infinite loops or runaway behavior.
- **Allowlist**: A list of tools explicitly permitted; anything else is rejected.
- **Safe execution**: Running tools with strict validation, permissions, and limits to reduce harm and bugs.

## Intuition

Treat the model like a junior assistant that can *suggest* actions but not directly touch your systems. It fills out a request form:

- "Tool name: `calculator`"
- "Arguments: `{"expression":"(12*3)+4"}`"

Your code checks the form (schema + allowlist), runs the tool if valid, and gives the result back. The model then writes the final answer for the user.

This separation is what makes tool use debuggable and safer than letting a model execute arbitrary code.

## Formal explanation

### Tool-calling contract

A minimal contract has three message-like stages:

1. **User request**: "What is (12*3)+4?"
2. **Model tool call** (structured): `{"tool":"calculator","arguments":{"expression":"(12*3)+4"}}`
3. **Tool result + final answer**:
   - tool result: `{"ok":true,"result":40}`
   - assistant final: `"The answer is 40."`

### Schema validation (why it's required)

The model can produce invalid arguments (missing keys, wrong types, unknown tool). Before execution, validate:
- tool name is in allowlist
- arguments is an object
- required keys exist
- value types are correct
- no unexpected unsafe fields (optional but recommended)

If validation fails, return a structured error to the loop (or ask model to retry).

### Orchestration loop

Pseudocode:

```text
messages = [system, user]
for step in range(max_steps):
    model_output = model(messages)
    if model_output is final_answer: return it
    if model_output is tool_call:
        validate(tool_call)
        result = execute(tool_call)
        messages += [tool_call, tool_result]
        continue
return "Stopped: step limit reached"
```

The step limit is critical. Without it, malformed loops can run forever.

### Safe execution basics

- **Allowlist tools** (never execute arbitrary names)
- **Validate arguments** before execution
- **Restrict tool capabilities** (e.g., calculator only supports math chars)
- **Timeout/step limits** for loops
- **Return structured errors** so the model can recover or fail cleanly
- **Log tool calls** for debugging and audits

For this lesson, "safe execution" means a small local sandbox: no shell commands, no network, and only two explicit tools (`calculator`, `search_docs` over inline data).

## Worked example

### Example: "What is (12*3)+4, and where is the Ollama lesson?"

Step 1 (user): asks a two-part question.

Step 2 (model): calls `calculator` with `{"expression":"(12*3)+4"}`.
- Validator checks tool name allowed ✅
- Validator checks `expression` is a string ✅
- Calculator evaluates safely -> `40`

Step 3 (model): calls `search_docs` with `{"query":"ollama lesson"}`
- Validator checks schema ✅
- Tool searches an inline local index and returns `modules/07_working_with_llms_locally/lessons/01_ollama_basics.md`

Step 4 (model): produces final answer combining both tool results.

### Validation failure example

Model emits:
`{"tool":"calculator","arguments":{"expression":"__import__('os').system('rm -rf /')"}}`

Validator/executor should reject because expression contains disallowed characters. The tool returns a safe error:
`{"ok": false, "error": "Expression contains unsupported characters"}`

No dangerous code runs.

## Code example

Run: `python modules/07_working_with_llms_locally/notebooks/06_tool_calling_assistant.py`

The script builds a tiny offline assistant loop with:
- a tool schema registry
- strict argument validation
- a safe calculator tool
- a local file-search tool over an inline dictionary "index"
- a step limit
- a final answer path

It simulates model outputs (no LLM download, no network) so you can see the control flow clearly.

```python
# Core idea (simplified)
call = {"tool": "calculator", "arguments": {"expression": "(12*3)+4"}}
validate_tool_call(call, TOOL_SCHEMAS)
result = TOOLS[call["tool"]](**call["arguments"])
```

## Common mistakes and pitfalls

- **Executing before validating**: never trust model-produced arguments.
- **No allowlist**: a "tool name" from the model should not be executed blindly.
- **No step limit**: loops can get stuck.
- **Unstructured tool errors**: makes recovery/debugging harder.
- **Mixing tool output with user-facing answer**: keep tool results structured; final answer should be clear and separate.

## Practice

1. 🟢 Define a JSON schema for a `search_docs` tool with required `query` string.
2. 🟡 Write three invalid tool calls and explain which validation rule each violates.
3. 🔴 Extend the assistant design with a `get_time` tool schema (no execution needed) and describe how the allowlist and validator change.

## Recap

- Tool calling turns model suggestions into controlled, structured actions.
- The safe pattern is: model proposes -> code validates -> code executes -> model summarizes.
- Schemas, allowlists, and step limits are basic safety requirements, not optional extras.
- Small offline simulations are a good way to learn the orchestration pattern before using real LLM APIs.

### Self-check questions

1. Why is validation required even if the prompt asks for correct JSON?
2. What does a step limit protect you from?
3. Why should tool execution be allowlisted?

## Further reading

- OpenAI Function Calling guide: https://platform.openai.com/docs/guides/function-calling
- Anthropic tool use docs: https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview
- JSON Schema reference: https://json-schema.org/learn/getting-started-step-by-step
