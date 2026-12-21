# Local GenAI Assistant

## Goal

Build a local chat assistant that runs through Ollama or MLX-LM, streams responses, and manages a bounded conversation context without sending prompts to a hosted API.

## What to implement

- A model/runtime selection setting with a sensible small instruct-model default.
- A chat interface or CLI with separate system, user, assistant, and tool roles.
- Correct chat-template handling through the selected runtime.
- Streaming output, cancellation, and a configurable maximum generated-token limit.
- Conversation history trimming based on the model tokenizer and context budget.
- Clear handling for model unavailable, timeout, empty output, and context overflow.
- A visible local-only privacy statement and a way to clear conversation history.

## Example interaction

User: `Explain why a 4-bit model may be useful on my laptop. Use three bullets.`

The app should pass role-structured messages to the runtime, stream the answer, stop at the model/runtime's end-of-turn condition, and report approximate prompt/output token counts when available.

## Acceptance criteria

- No remote model API is used.
- Conversation history stays within a configurable token budget; it must not be trimmed by character count alone.
- The app distinguishes an incomplete stream from a successful completed response.
- A health/status command reports whether the local runtime and selected model are reachable.
- Tests cover context trimming, empty input, runtime failure, cancellation, and response completion.

## Suggested implementation order

1. Implement a runtime adapter and a mock adapter for tests.
2. Add role-aware conversation state and input validation.
3. Add streaming and stop/cancel behavior.
4. Add token-aware history management.
5. Test against a small local instruct model and document memory/latency tradeoffs.

## Constraints

- Keep model installation and license selection explicit.
- Do not log full conversations by default.
- Do not present local inference as inherently safe; include a basic content/safety policy and clear limitations.
