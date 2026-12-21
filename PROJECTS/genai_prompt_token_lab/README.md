# GenAI Prompt and Token Laboratory

## Goal

Build a small interactive or command-line laboratory that makes tokenization, context budgeting, and decoding behavior visible. This is a learning tool, not a benchmark or a claim that one generation setting is universally best.

## What to implement

1. Accept a text prompt and show its token count using the tokenizer paired with a selected local model.
2. Show the difference between characters, whitespace-delimited words, and model tokens for ordinary text, code, punctuation, emoji, and a non-English sample.
3. Display next-token logits or probabilities when the chosen runtime exposes them. If it does not, explain the limitation and use the Module 6 simulator for controlled probability examples.
4. Expose greedy decoding, temperature, top-k, top-p, maximum output tokens, and stop conditions as explicit settings.
5. Provide an experiment mode that holds model and prompt constant while changing one decoding setting at a time.
6. Save a local CSV or JSONL report with prompt version, model/runtime identifier, token counts, settings, output, and latency. Do not save secrets or private prompt data by default.

## Example experiment

Prompt: `Write a four-line description of a rainy city at night.`

Run the same prompt with:

- greedy / temperature near zero,
- temperature 0.7,
- temperature 1.2,
- top-k 5,
- top-p 0.9.

Discuss repetition, variety, relevance, and length. Do not treat different random samples as a statistically reliable model comparison.

## Acceptance criteria

- Token counts come from the selected tokenizer, not an estimated word-to-token multiplier.
- UI or CLI labels distinguish `top_k` candidate count from `top_p` cumulative probability.
- Invalid settings are rejected with a clear message.
- A fixed seed is used when supported and the report says when output remains nondeterministic.
- Include at least five prompts and a short written interpretation of results.

## Suggested implementation order

1. Start with offline synthetic logits and implement sampling controls.
2. Add tokenizer counting for one installed model.
3. Add a local inference runtime only after the experiment/report shape is stable.
4. Add comparison tables and context-budget warnings.

## Constraints

- Keep all prompts and reports local.
- Do not commit model weights, API keys, or personal prompt data.
- Document that temperature and sampling change selection behavior, not model knowledge or truth.
