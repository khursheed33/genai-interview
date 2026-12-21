# Full-Stack GenAI Product — Integration Capstone

## Goal

Build and operate a small, portfolio-ready web product that demonstrates software engineering fundamentals and one carefully scoped GenAI feature. Example product: a personal study-notes assistant with saved notes, search, and optional grounded Q&A.

## What to implement

### Frontend

- React + TypeScript application with responsive, keyboard-accessible screens.
- Sign-in/session flow appropriate to the deployment target.
- Search/list/detail form states: loading, empty, success, validation, and server error.
- API client with typed responses and runtime validation at the network boundary.

### Backend

- Python API with versioned routes, request/response schemas, authentication, and authorization.
- Relational data model, migrations, transaction boundaries, pagination, and indexes for actual query patterns.
- Application/service layer separated from HTTP handlers and persistence details.
- Structured errors, request IDs, rate limits, timeouts, and health/readiness endpoints.

### GenAI feature

- Answer only from documents or records the signed-in user is authorized to access.
- Use retrieval with source IDs/citations and an explicit unsupported-answer behavior.
- Validate structured model outputs and keep provider/runtime behind an adapter.
- Apply token, latency, and cost budgets; make model/prompt/index versions traceable.
- Evaluate at least 20 cases covering grounded answers, missing evidence, malformed output, privacy boundaries, and provider failures.

### Delivery and operations

- Dockerized API and local database development with documented environment setup.
- CI for formatting/lint, type checks, unit/integration tests, dependency/image checks, and smoke tests.
- Deployment path to one chosen target: Azure, AWS, or GCP; explain equivalents for the other two.
- Infrastructure-as-code or a documented managed-service setup, with identity, secret, quota, cost, and teardown decisions.
- Logs, metrics, traces, SLO, dashboards/runbook, rollback strategy, and migration compatibility.
- Kubernetes deployment only if you can justify its operational value over a managed app/container service.

## Acceptance criteria

- A new developer can start the app from documented instructions.
- A user cannot read or retrieve another user's data by changing an identifier.
- API and frontend handle normal, invalid, unauthorized, unavailable, and slow responses.
- Migrations can be applied safely and the previous application version remains compatible during rollout.
- Evaluation reports groundedness/citation validity separately from latency/token use and policy violations.
- CI has a deliberate failing test proving that a critical gate blocks promotion.
- No credentials, personal documents, or private prompts are committed or written to normal logs.
- README includes architecture diagram, setup, test, deploy, operate, cost, limitations, and teardown instructions.

## Suggested milestones

1. Write requirements, threat model, API contract, and first architecture decision record.
2. Implement database schema and Python API with tests.
3. Build React screens against the API contract.
4. Add Docker Compose and CI.
5. Add observability and deployment on one cloud provider.
6. Add the GenAI feature behind an interface, then evaluate and trace it.
7. Review failure cases, reduce unnecessary complexity, and prepare a short demo.

## Suggested references

- [Software Engineering Track](../../software_engineering/README.md)
- [Python Application Engineering](../../software_engineering/topics/16_python_engineering/README.md)
- [GenAI Application Engineering](../../software_engineering/topics/17_genai_engineering/README.md)
- [DevOps and Cloud](../../software_engineering/topics/12_devops_cloud/README.md)
- [GenAI harness, traceability, and evaluation](../../modules/10_agents_and_tool_use/lessons/08_genai_harness_traceability_and_evaluation.md)
