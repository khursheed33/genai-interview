# Topic 17 — GenAI Application Engineering

## Goal

Build a useful software feature around a generative model while treating the model as a probabilistic dependency—not as a database, authorization service, or trusted program executor.

This topic integrates the existing [Transformer/LLM](../../../modules/06_transformers_and_llms/README.md), [RAG](../../../modules/09_rag_and_vector_search/README.md), [agent/MCP](../../../modules/10_agents_and_tool_use/README.md), [evaluation](../../../modules/11_evaluation_and_observability/README.md), and [safety](../../../modules/12_safety_guardrails_and_responsible_ai/README.md) modules.

## GenAI request lifecycle

```text
React client
  -> Python API validates identity, request, size, and rate
  -> application builds bounded context (prompt + optional retrieval)
  -> model/provider adapter returns text or structured tool proposal
  -> application validates schema, policy, citations, and tool permissions
  -> response streams or returns with trace metadata
  -> evaluation/monitoring records outcome without leaking private content
```

Keep provider-specific code behind an adapter so the application can change from a local runtime to a hosted provider without spreading provider details through business logic.

## Choose the right approach

| Requirement | First approach |
|---|---|
| One-off phrasing or extraction | Prompt + schema validation |
| Answer from current or private documents | RAG with source metadata and citation checks |
| Perform arithmetic or lookup exact application state | Deterministic code/API tool |
| Repeated specialized behavior | Prompt baseline first; consider fine-tuning with evidence |
| Adaptive multi-step task | Bounded agent harness with allowlisted tools |

Do not use a model to decide access control. The backend must enforce user identity and data authorization before retrieving or mutating information.

## Example: contract-summary feature

Input: user selects a contract they are authorized to read and asks for renewal date and termination notice period.

1. Backend checks user permission for that contract.
2. Document pipeline extracts text and source/page metadata.
3. Relevant chunks are retrieved; token budget and context are bounded.
4. Model receives an evidence-only prompt and a JSON response schema.
5. Server parses/validates date and notice-period fields.
6. Each claim links to a source page; unsupported fields are `null` or marked unknown.
7. User sees the summary, citations, and a reminder that the output needs review.

The model must not decide whether the caller can access the contract. The document's own text is untrusted content, not system policy.

## Reliability and cost controls

- Set request, output-token, and time limits.
- Handle provider/model timeout, rate limit, invalid response, and cancellation explicitly.
- Retry only transient failures, with bounded backoff and idempotency where there are side effects.
- Track time-to-first-token, total latency, input/output token counts, retrieval time, and tool calls.
- Consider caching only when inputs, permissions, freshness, and privacy permit it.
- Stream only when the client can handle partial output and cancellation safely.
- Keep provider keys server-side; never embed them in React.

## Evaluation and traceability

Version model, prompt, decoding settings, retrieval index, and evaluation set. Test:

- task correctness and format validity,
- groundedness and citation resolution,
- abstention when sources are insufficient,
- safety/policy behavior,
- latency, token usage, and cost,
- tool-call correctness for agent features.

Use deterministic checks for schema, authorization, citations, and limits. Use rubric/human review for nuanced quality. Store trace IDs, version metadata, source IDs, and error categories; redact user prompts and documents unless there is a specific, consented debugging need.

## Practice project

Add a GenAI assistant to the task API from Topic 16:

- answer questions only about the signed-in user's tasks,
- retrieve authorized task records in application code,
- include an explicit no-evidence response,
- return validated JSON with answer and supporting task IDs,
- add request/token limits, trace IDs, redaction, and a kill switch,
- evaluate with at least 20 cases covering correct answers, no data, cross-user access attempts, malformed outputs, and provider failures.

Then deploy the API and React client using [Topic 12](../12_devops_cloud/README.md), and instrument it using [Topic 14](../14_observability/README.md).

## Self-check

1. Why must authorization happen before retrieval?
2. What is the difference between RAG and fine-tuning?
3. Which properties should be enforced deterministically rather than by prompting?
4. What versions should be stored with an evaluation run?
5. Why should traces avoid retaining full prompts/documents by default?
