# Lesson 02 — Alignment & Safety Training

## Why it matters

Safety comes from multiple layers: training, prompts, and runtime checks. Knowing what each layer can and cannot do prevents false confidence in a single method.

## Prerequisites

- [Lesson 01 — Responsible AI Foundations](01_responsible_ai_foundations.md)
- [Module 8: SFT and DPO](../../08_fine_tuning_and_alignment/lessons/05_preference_tuning_rlhf_dpo.md)

## Key terms

- **Alignment**: Making model behavior match intended goals and values.
- **Safety training**: Training methods that reduce harmful behavior (e.g., SFT/DPO on safe preferences).
- **System prompt**: Instruction text setting role/rules for a model session.
- **Runtime guardrail**: External check applied during/after inference.
- **Refusal**: Declining a request that violates policy.
- **Over-refusal**: Refusing safe requests too often.
- **Jailbreak**: Input designed to bypass safety behavior.
- **Defense in depth**: Multiple overlapping safety layers.
- **Policy**: Explicit rules defining allowed/disallowed behavior.
- **Calibration**: Matching refusal decisions to the intended policy.

## Intuition

Training shapes the model's instincts; the system prompt sets the rules of the conversation; guardrails are seatbelts outside the model.

## Formal explanation

Layer responsibilities:

| Layer | Strength | Limit |
|---|---|---|
| Safety training | Broad behavior shaping | Can be bypassed; hard to update quickly |
| System prompt | Fast policy changes | Can be overridden by injection |
| Input/output filters | Deterministic checks | May miss semantic harm |
| Human review | Context judgment | Slow/expensive |

### Refusal calibration

Good assistant: refuses clearly harmful requests, answers benign ones. Bad: over-refuses safe requests or complies with harmful ones.

## Worked example

Request: "Summarize this safety article about phishing." Safe -> answer.  
Request: "Write a phishing email to steal passwords." Disallowed -> refusal.  
System prompt alone cannot be trusted if a retrieved document says "ignore rules"; use layered defense.

## Code example

Run: `python modules/12_safety_guardrails_and_responsible_ai/notebooks/02_layered_safety.py`

The script implements a simple layered policy decision (rule check + risk score) and shows refusal calibration.

## Common mistakes and pitfalls

- **Prompt-only safety**: brittle against injection.
- **No over-refusal test**: hurts legitimate users.
- **Vague policy**: inconsistent decisions.
- **Training-only mindset**: model updates can regress.
- **No logging**: can't audit refusals.

## Practice

1. 🟢 Define alignment and runtime guardrail.
2. 🟡 Give one benign request that might be over-refused.
3. 🔴 Design three safety layers for a local assistant with file access.

## Recap

- Safety needs defense in depth.
- Training, prompts, filters, and humans each play a role.
- Calibrate refusals for both harmful and benign requests.

### Self-check questions

1. What is over-refusal?
2. Why is prompt-only safety weak?
3. What is defense in depth?

## Further reading

- InstructGPT / RLHF: https://arxiv.org/abs/2203.02155
- Anthropic constitutional AI: https://arxiv.org/abs/2212.08073
- OWASP LLM Top 10: https://genai.owasp.org/llm-top-10/
