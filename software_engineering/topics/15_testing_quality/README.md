# Topic 15 — Testing and Software Quality

## Goal

Choose tests that provide fast, trustworthy feedback at the right boundary. Quality is not a high line-coverage number; it is confidence that important behavior works and failures are diagnosable.

## Test levels

| Level | Scope | Example |
|---|---|---|
| Unit | One function/class with dependencies controlled | Task title validation |
| Integration | Real collaboration across a boundary | Repository and test database |
| Contract | Producer/consumer agreement | OpenAPI response schema matches client |
| End-to-end | Critical path through running components | Browser creates task through real API |
| Load/performance | Behavior under expected load | P95 latency at target concurrency |
| Security | Permission and abuse cases | User A cannot read User B's task |
| GenAI evaluation | Behavior across fixed examples | RAG answer grounded and citations valid |

Keep most tests fast and deterministic. Use fewer end-to-end tests for the highest-value user flows.

## Test pyramid and test doubles

```text
       few end-to-end tests
      integration/contract tests
  many focused unit tests
```

A **fake** is a lightweight working implementation (for example, in-memory repository). A **stub** returns prearranged responses. A **mock** verifies interactions. Use doubles to isolate a boundary, but keep integration tests that verify the real database/API contract; excessive mocking can make tests pass while production wiring is broken.

## Example: test behavior, not private implementation

For `POST /tasks`, tests should cover:

- valid request returns `201` and a persisted task,
- missing title returns a clear `422` response,
- unauthenticated request is rejected,
- one user cannot access another user's task,
- database failure returns a safe error and is observable.

Do not assert the exact sequence of internal helper calls unless that sequence is itself a contract.

## Contract and migration testing

For a React client and Python API:

1. Define an API schema (OpenAPI or equivalent).
2. Validate example requests/responses against the schema.
3. Generate or maintain typed client contracts.
4. Run consumer/provider contract tests in CI.
5. Test backward compatibility during rolling deployments.

A TypeScript interface alone does not validate JSON received over the network. Validate at runtime at the API boundary.

## Test data and flakiness

- Use isolated, deterministic test data.
- Avoid relying on real external services in unit tests.
- Use a local test service or contract mock for integration.
- Control clocks/randomness where necessary.
- Ensure cleanup runs even when a test fails.
- A retry may hide flakiness; find the underlying timing/shared-state problem.

## Quality checks in CI

A practical pull-request gate:

```text
format/lint -> type check -> unit tests -> integration/contract tests
            -> security/dependency scan -> build image -> smoke test
```

Add gates proportionate to risk. A failed gate must return a nonzero exit code. Keep logs readable and preserve the first actionable failure.

## GenAI testing

LLM outputs are not always byte-for-byte deterministic. Test a GenAI feature with multiple complementary checks:

- deterministic schema and permission checks,
- golden examples and rubric-based scoring,
- source/citation validity for RAG,
- tool selection and trajectory constraints for agents,
- safety/refusal cases,
- latency/token/cost budgets,
- manual review of representative and failed cases.

For example, a RAG test can require a valid source citation and verify that the cited passage supports the answer. A string comparison to one exact phrasing is usually too brittle.

Record model, prompt, retrieval index, decoding settings, and test-set versions with each run. Keep critical policy checks separate from average quality metrics: a high score must not cancel an unauthorized action.

## Practice

Create a feature with one API endpoint and a React form. Add:

1. unit tests for business rules,
2. integration test against a real test database,
3. API contract validation,
4. component tests for loading/success/error states,
5. one browser test for the main journey,
6. CI gate and a deliberate failure proving the gate exits nonzero.

For an optional GenAI endpoint, add 10 fixed cases: answerable, unanswerable, malformed structured output, citation error, tool error, and safety cases. Report metrics and inspect failures.

## Self-check

1. Why can 100% line coverage still miss a serious defect?
2. When is a real database integration test needed?
3. What behavior should be asserted at an API contract boundary?
4. Why is retrying a flaky test not a complete fix?
5. How do you test an LLM without requiring exact same wording every run?
