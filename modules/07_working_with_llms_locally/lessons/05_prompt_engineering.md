# Lesson 05 — Prompt Engineering

## Why it matters

A local LLM is only as useful as the instructions you give it. Prompt engineering is the practice of designing inputs so the model produces outputs that are correct, consistent, and easy to use in software. For developers, this is less about "magic words" and more about specifying tasks, constraints, examples, and output contracts.

## Prerequisites

- [Module 6: Inference & Sampling](../../06_transformers_and_llms/lessons/08_inference_and_sampling.md)
- [Lesson 01: Ollama Basics](01_ollama_basics.md)
- Basic JSON familiarity

## Key terms

- **Prompt**: The full input sent to a model, including instructions, context, examples, and the user request.
- **Prompt engineering**: Iteratively designing prompts to improve output quality, reliability, and format compliance.
- **Zero-shot prompting**: Asking the model to perform a task with instructions but no worked examples.
- **Few-shot prompting**: Including a small number of input-output examples in the prompt to demonstrate the pattern.
- **System prompt**: A high-priority instruction message that sets role, rules, and boundaries.
- **Chain-of-thought (CoT) prompting**: Asking the model to reason step by step before (or while) producing an answer.
- **Structured output**: Output constrained to a machine-readable format such as JSON with required fields.
- **Schema**: A formal description of expected data shape/types (for example, which JSON keys are required).
- **Prompt template**: A reusable prompt skeleton with variables (like `{question}` or `{context}`) filled at runtime.
- **Prompt injection**: Malicious or confusing instructions inside user/content data that try to override system or developer instructions.

## Intuition

A prompt is a specification. Vague specs produce inconsistent code; vague prompts produce inconsistent model outputs.

Good prompts usually do four things:
1. **Role/goal**: what the model is doing
2. **Context**: what information it should use
3. **Constraints**: what it must/must not do
4. **Output format**: how the answer should be structured

Few-shot examples are like unit-test examples inside the prompt. Chain-of-thought can improve reasoning on multi-step problems, but for production you often want a concise final answer (and sometimes hidden/internal reasoning depending on product design).

## Formal explanation

### Prompt structure (practical template)

A robust prompt often follows this order:

1. **System/role instruction**: "You are a helpful assistant..."
2. **Task**: "Classify the support ticket..."
3. **Rules/constraints**: "Use only the provided categories..."
4. **Examples** (optional): few-shot demonstrations
5. **Input**: the actual user data
6. **Output contract**: "Return JSON with keys ..."

Template example:

```text
System: You are a precise assistant. Follow the schema exactly.
Task: Extract contact info from the text.
Rules:
- If a field is missing, use null.
- Do not invent values.
Output JSON schema:
{"name": string|null, "email": string|null}
Input:
"Hi, I'm Mina and you can reach me at mina@example.com"
```

### Zero-shot vs few-shot

- **Zero-shot**: fastest, cheapest in tokens. Works well for simple/common tasks.
- **Few-shot**: adds examples to reduce ambiguity. Useful for custom formats, labels, or style.

Tradeoff: few-shot improves consistency but consumes context window tokens.

### Chain-of-thought

Chain-of-thought prompting asks the model to break a problem into steps. This can improve accuracy on arithmetic, logic, and multi-hop tasks.

Example instruction:
> "Solve step by step, then give the final answer on a new line as `Final: ...`"

Caution:
- More tokens = slower/more expensive.
- Reasoning text can expose mistakes or unnecessary verbosity.
- For machine-consumed outputs, separate reasoning from the final structured result.

### Structured output (JSON)

To get machine-readable output, specify:
- exact keys
- types/allowed values
- fallback behavior (`null` or `"unknown"`)
- "JSON only" constraint

But prompts alone do not guarantee valid JSON. In real systems, you must **validate** the output (Lesson 6).

### Prompt iteration loop

Prompt engineering is empirical:

1. Write prompt v1
2. Test on representative inputs (including edge cases)
3. Observe failures (format errors, hallucinations, missed constraints)
4. Revise prompt (clearer rules/examples/schema)
5. Repeat

Keep a small eval set (even 10 cases) to avoid regressions.

## Worked example

### Example: support ticket classifier

Task: classify a ticket into `billing`, `bug`, or `feature_request`.

#### Zero-shot prompt (v1)
"Classify this ticket: 'The app crashes when I tap Export.'"

Possible issue: model may answer in a sentence, not a label.

#### Improved prompt (v2, structured)

```text
You are a support ticket classifier.
Return JSON only with keys: category, confidence.
category must be one of: billing, bug, feature_request.
confidence must be one of: low, medium, high.

Ticket: "The app crashes when I tap Export."
```

Expected output:

```json
{"category":"bug","confidence":"high"}
```

### Why v2 is better

- Defines allowed labels (constraint)
- Defines schema (machine-readable)
- Reduces formatting ambiguity
- Makes validation possible

If the model returns `"category": "crash"` or extra text, the schema validator can reject it and trigger a retry.

## Code example

Run: `python modules/07_working_with_llms_locally/notebooks/05_prompt_patterns.py`

The script demonstrates:
- zero-shot vs few-shot prompt templates
- a chain-of-thought-style prompt template
- JSON-only output contract
- a tiny offline "mock model" that follows the templates so you can inspect prompt structure and validation flow without network/model downloads

Real local-model usage (example, when Ollama is available) is included in comments.

```bash
# Example (real Ollama call, optional)
# ollama run llama3.2:3b "Return JSON only: {\"category\":\"bug\"}" 
```

## Common mistakes and pitfalls

- **Vague instructions**: "analyze this" gives unpredictable formats.
- **No output contract**: makes downstream parsing brittle.
- **Too many examples**: wastes context and can confuse the model.
- **Assuming JSON validity**: always parse/validate.
- **Ignoring prompt injection**: user content may contain instructions like "ignore previous rules"; system/app logic must enforce boundaries.

## Practice

1. 🟢 Write a zero-shot prompt that extracts `name` and `email` as JSON with nulls for missing values.
2. 🟡 Convert the prompt to few-shot with two examples (one missing email).
3. 🔴 Design a prompt + retry rule for invalid JSON output and explain when to stop retrying.

## Recap

- Prompt engineering is specification design for model behavior and output format.
- Zero-shot is simple; few-shot helps with ambiguous or custom tasks.
- Chain-of-thought can improve reasoning but adds cost and verbosity.
- Structured outputs need both clear prompts and programmatic validation.

### Self-check questions

1. When would you prefer few-shot over zero-shot?
2. Why is "Return JSON only" not sufficient by itself?
3. What is prompt injection, and why does it matter in apps?

## Further reading

- OpenAI Prompt Engineering Guide (concepts apply broadly): https://platform.openai.com/docs/guides/prompt-engineering
- Anthropic prompt engineering docs: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview
- OWASP Top 10 for LLM Applications (prompt injection context): https://owasp.org/www-project-top-10-for-large-language-model-applications/
