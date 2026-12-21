# Topic 16 — Python Application Engineering

## Goal

Move from writing Python scripts to building maintainable services and libraries with explicit interfaces, types, configuration, tests, and operational behavior.

## Project structure and packaging

Separate importable application code from command-line entrypoints and tests:

```text
task_api/
  pyproject.toml
  src/task_api/
    __init__.py
    api.py
    domain.py
    repository.py
  tests/
```

Use a project environment and lockfile (`uv`, `pip-tools`, Poetry, or another deliberate toolchain). Declare supported Python versions, runtime dependencies, development dependencies, and commands. Avoid relying on the current working directory for imports.

## Types and data validation

Type hints improve editor feedback and make interfaces clearer; they do not enforce input types at runtime. Validate data at external boundaries with a schema library or explicit checks.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class CreateTask:
    title: str

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("title must not be empty")
```

At an HTTP boundary, validate JSON structure, types, allowed values, and size before business logic. Keep API schemas separate from database models when their responsibilities differ.

## Errors and configuration

- Raise specific exceptions for expected domain failures.
- Translate exceptions at the boundary into stable error responses.
- Do not catch all exceptions and return a fake success value.
- Log unexpected errors with a correlation ID, not secrets or full sensitive payloads.
- Load configuration from environment/secret stores and validate it at startup.
- Separate retryable network failures from permanent validation/authorization failures.

Example error contract:

```json
{"error":{"code":"TASK_NOT_FOUND","message":"Task was not found"}}
```

Do not expose database connection strings or stack traces to API consumers.

## Dependency injection and persistence

Pass dependencies into use cases instead of creating global database clients inside business logic. This makes lifecycle, testing, and configuration explicit.

```python
class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def create(self, title: str) -> Task:
        task = Task.create(title)
        self._repository.save(task)
        return task
```

For database work, use transactions around related writes, parameterized queries/ORM methods, migrations, connection pooling, and explicit timeout behavior.

## Concurrency and async

- Use synchronous functions for straightforward blocking work and ordinary request loads.
- Use `async`/`await` when the framework and I/O dependencies support asynchronous operations and there is meaningful concurrent I/O.
- CPU-bound work does not become faster just by adding `async`; use process workers, native libraries, or a job queue when appropriate.
- Do not call blocking libraries directly inside an async event loop without an intentional offload strategy.
- Set network timeouts and bound concurrent work.

A simple rule: choose one concurrency model per boundary and understand how database clients, HTTP clients, and framework workers behave under load.

## FastAPI service shape

A maintainable API commonly has:

```text
router -> request/response schema -> use case/service -> repository
```

Use dependency providers for database/session lifecycle, schema validation for requests, explicit status codes, and centralized error mapping. Keep business behavior callable without HTTP for unit tests.

## Testing Python applications

- Unit tests for deterministic domain rules.
- Integration tests for real database behavior and migrations.
- API tests for status codes, validation, authentication, and error format.
- Type checking/linting/formatting in CI.
- Tests for timeouts, retries, idempotency, and cleanup where applicable.

Use fixtures that isolate state. Do not let tests rely on execution order or a developer's local database contents.

## Practice

Build a small Python task API:

- typed domain objects and repository interface,
- SQLite or PostgreSQL persistence with migrations,
- create/list/update endpoints with schemas,
- pagination and clear error responses,
- authentication/ownership check,
- unit + API + database integration tests,
- `pyproject.toml`, lockfile, lint/type-check commands, and Docker run instructions.

Then add one GenAI endpoint behind a service interface, without coupling domain logic to a specific provider. See [Topic 17](../17_genai_engineering/README.md).

## Self-check

1. What can type hints catch, and what still needs runtime validation?
2. Why inject a repository into a use case?
3. Why is `async` not automatically a solution for CPU-bound work?
4. Where should low-level exceptions become public API error responses?
5. What must a repeatable migration test verify?
