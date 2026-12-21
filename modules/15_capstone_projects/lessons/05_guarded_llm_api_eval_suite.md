# Capstone 5 — Guarded LLM API and Evaluation Suite

Package a local LLM service behind a FastAPI API with input/output safety checks, evaluation tests, observability, and Docker deployment.

## Deliverables

- FastAPI request/response schemas
- `/health` and generation endpoints
- Input and output guardrails
- Red-team set and policy decisions
- Regression/evaluation suite
- Dockerfile and run instructions

## Acceptance checks

- The API returns predictable validation and policy status codes.
- CI rejects failed lint, unit, health, or eval smoke checks.
- Logs are structured and do not record secrets or unnecessary PII.
- The README documents model/runtime limits and safe deployment assumptions.
