# Software Engineering Track

This track complements the AI/ML curriculum with practical engineering skills for building, reviewing, testing, deploying, and operating production software. It is designed to prepare for software engineering roles that use Python, React/TypeScript, cloud platforms, containers, and GenAI services.

## How to use this track

- Topics 01–08 are recorded as completed in the supplied [GenAI interview topic list](https://github.com/khursheed33/genai-interview/tree/dev/topics). Those are treated as prior learning, not as content copied into this repository.
- Topics 09–15 below provide the missing engineering domains.
- Topics 16–17 deepen Python application engineering and GenAI application engineering because those are central to the target role.
- Read each topic, complete the practice work, then build the integration capstone in `PROJECTS/`.
- The existing `modules/` curriculum remains the source for ML mathematics, model internals, RAG, agents, safety, and evaluation.

## Learning path

| Topic | Subject | Core outcome | Practice estimate |
|---|---|---|---:|
| 01–08 | Programming, APIs, backend, auth/security, networking, databases, caching, messaging | Prerequisite topics listed as done in the supplied topic list | Review as needed |
| 09 | [System Design](topics/09_system_design/README.md) | Design a service from requirements, load, data, and reliability needs | 8–12 hr |
| 10 | [Software Architecture](topics/10_software_architecture/README.md) | Structure code around clear boundaries and evolve it safely | 6–10 hr |
| 11 | [Frontend & Full Stack](topics/11_frontend_fullstack/README.md) | Build accessible, typed React applications backed by APIs | 12–18 hr |
| 12 | [DevOps & Cloud](topics/12_devops_cloud/README.md) | Build, containerize, deploy, and operate services on Azure, AWS, or GCP | 12–20 hr |
| 13 | [Scripting & Linux](topics/13_scripting_linux/README.md) | Diagnose and automate routine development and operations tasks | 4–6 hr |
| 14 | [Observability](topics/14_observability/README.md) | Trace requests and reason from logs, metrics, and SLOs | 6–10 hr |
| 15 | [Testing & Quality](topics/15_testing_quality/README.md) | Build confidence with focused tests, contracts, and quality gates | 8–12 hr |
| 16 | [Python Application Engineering](topics/16_python_engineering/README.md) | Build maintainable, typed, packaged Python services | 10–16 hr |
| 17 | [GenAI Application Engineering](topics/17_genai_engineering/README.md) | Integrate LLMs into reliable, evaluated, observable applications | 10–16 hr |
| — | [Full-stack GenAI integration capstone](../PROJECTS/fullstack_genai_product/README.md) | Demonstrate a complete product lifecycle | 30–60 hr |

These are practice estimates, not guarantees; build and review a working project rather than racing through the reading.
Topics 09–17 plus the integration capstone represent approximately **106–180 hours**, excluding review time for prerequisite topics 01–08.

## Expected engineering habits

- State assumptions and acceptance criteria before implementation.
- Prefer simple, explicit components and typed interfaces.
- Validate all external input; authorize every data access and side effect.
- Keep secrets out of source control, logs, and client-side bundles.
- Write the smallest useful tests at the right boundary.
- Observe latency, errors, and resource use; make failures diagnosable.
- Document operational steps, tradeoffs, and known limitations.

## Suggested order

1. Revisit topics 01–08 when a prerequisite is rusty.
2. Complete topics 09–10 before choosing service boundaries.
3. Study topic 15 alongside feature implementation, not only at the end.
4. Build the React client and Python API from topics 11 and 16.
5. Apply topic 12 to containerize and deploy it.
6. Add observability from topic 14.
7. Add a GenAI feature from topic 17 and validate it with the existing GenAI modules.

For cloud depth, choose one provider (Azure, AWS, or GCP) for the capstone deployment. Learn the shared concepts and service mappings for the other two, rather than trying to operate three production stacks at once.

## Completion project

Build one small full-stack product with:

- React + TypeScript frontend
- Python API with validated schemas and tests
- Database-backed CRUD with migrations
- Authentication/authorization appropriate to the data
- A Dockerized local development setup
- CI checks and a documented Azure, AWS, or GCP deployment path
- Logs, metrics, traces, health/readiness checks, and an operational runbook
- One optional GenAI feature with grounded answers, safety controls, evaluation cases, and token/latency tracking

Do not deploy cloud resources just to complete a lesson. Use local simulations or free-tier resources only after reviewing current pricing, quotas, data handling, and cleanup steps.
