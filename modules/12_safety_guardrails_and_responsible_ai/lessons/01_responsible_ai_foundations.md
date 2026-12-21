# Lesson 01 — Responsible AI Foundations

## Why it matters

AI systems can cause harm even when they "work." Responsible AI practices help you identify who is affected, what can go wrong, and how to document and reduce risk.

## Prerequisites

- [Module 11: Why Evaluation Matters](../../11_evaluation_and_observability/lessons/01_why_evaluation_matters.md)

## Key terms

- **Harm**: Negative impact on people or society.
- **Bias**: Systematic skew in data, model, or system behavior.
- **Fairness**: Reasonable, just treatment across groups; definition depends on context.
- **Privacy**: Protecting personal information from unwanted disclosure or use.
- **Transparency**: Making system behavior and limits understandable to users.
- **Accountability**: Clear ownership and processes for decisions/impacts.
- **Model card**: Document describing a model's purpose, data, limits, and evaluation.
- **Datasheet**: Documentation of a dataset's provenance, composition, and use.
- **License**: Legal terms governing use of a model/data/code.
- **Stakeholder**: Person/group affected by the system.

## Intuition

Before asking "can we build it?", ask "who could it hurt, and how would we know?"

## Formal explanation

Common harm categories:
- representational harm (stereotypes/slurs)
- allocative harm (unfair denial of opportunities)
- privacy harm (leaking personal data)
- safety harm (dangerous advice/actions)
- environmental cost (energy use)

Risk assessment:
1. Identify stakeholders.
2. Identify failure modes.
3. Estimate likelihood/severity.
4. Choose mitigations.
5. Document and monitor.

## Worked example

A résumé screening tool fine-tuned on historical hiring data may learn to downrank a protected group (allocative harm). Mitigations: audit group metrics, remove proxies, human review, transparent rejection reasons, and documented limits.

## Code example

Run: `python modules/12_safety_guardrails_and_responsible_ai/notebooks/01_risk_register.py`

The script builds a tiny risk register with severity and mitigations.

## Common mistakes and pitfalls

- **Fairness through blindness**: ignoring sensitive attributes can hide proxy bias.
- **One fairness metric fits all**: context matters.
- **No documentation**: no accountability.
- **Ignoring licenses**: legal risk.
- **Only model-level focus**: data and deployment also cause harm.

## Practice

1. 🟢 Define harm, bias, and transparency.
2. 🟡 Why can ignoring sensitive attributes still be unfair?
3. 🔴 Create a 5-row risk register for a local support chatbot.

## Recap

- Responsible AI is about people, not just metrics.
- Document risks, data, limits, and owners.
- Use context-specific fairness definitions.

### Self-check questions

1. What is a model card?
2. Name two harm categories.
3. Why check licenses?

## Further reading

- Model Cards: https://arxiv.org/abs/1810.03993
- Datasheets for Datasets: https://arxiv.org/abs/1803.09010
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
