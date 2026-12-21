# Topic 10 — Software Architecture

## Goal

Organize software so that changes remain understandable, testable, and safe as the system grows. Architecture is the set of important decisions and boundaries that shape the codebase.

## Architecture is not a folder naming contest

A good boundary localizes a reason to change. Examples:

- A payment provider adapter changes when the vendor changes.
- A domain service changes when business rules change.
- A React view changes when user interaction changes.

If every change requires editing a large set of unrelated files, the boundaries are not helping.

## Common structures

### Layered architecture

```text
HTTP/controller -> application/service -> domain rules -> repository -> database
```

Each layer has a clear job. Controllers translate transport data; application services coordinate use cases; domain logic enforces business invariants; repositories hide persistence details.

### Hexagonal / ports-and-adapters

The application defines ports (interfaces) for capabilities such as persistence or email. Adapters implement those ports using PostgreSQL, an HTTP API, or a fake test implementation. This keeps domain decisions independent from vendor details.

Example:

```python
from typing import Protocol

class TaskRepository(Protocol):
    def save(self, task: "Task") -> None: ...

class CreateTask:
    def __init__(self, tasks: TaskRepository) -> None:
        self.tasks = tasks

    def execute(self, title: str) -> "Task":
        if not title.strip():
            raise ValueError("title is required")
        task = Task(title=title.strip())
        self.tasks.save(task)
        return task
```

The use case can be tested with an in-memory repository; production can inject a database adapter.

### Modular monolith and microservices

- **Modular monolith:** one deployable application with explicit internal modules. Often the best initial choice because local calls and transactions are simple.
- **Microservices:** independently deployed services with network boundaries. Useful when independent scaling, ownership, or deployment cadence justifies the operational and consistency cost.

Do not split services merely because a diagram looks cleaner. A network call introduces latency, timeouts, retries, partial failure, authentication, deployment coordination, and observability requirements.

## Design principles with practical meaning

- **High cohesion:** related behavior is kept together.
- **Low coupling:** a module does not need to know another module's internal details.
- **Dependency inversion:** high-level policy depends on interfaces, not infrastructure details.
- **Single responsibility:** a component has one coherent reason to change.
- **Explicit contracts:** inputs, outputs, errors, and side effects are defined.
- **YAGNI:** avoid speculative abstraction until a real change demonstrates its value.

These are decision aids, not laws. A tiny script does not need enterprise layering.

## Example: API handler separation

Poor boundary: route handler parses HTTP, contains business rules, writes SQL, sends email, and formats logs.

Better flow:

```text
POST /tasks
  -> validate request schema
  -> CreateTask.execute()
  -> TaskRepository.save()
  -> NotificationPublisher.publish()
  -> map result/error to HTTP response
```

This makes business logic testable without running an HTTP server or database. The outbox pattern can be introduced if saving a task and publishing an event must not diverge.

## Architecture decision records

For consequential choices, write a short ADR:

```text
Title: Use a modular monolith for the first release
Status: Accepted
Context: Small team; one product; shared relational transactions
Decision: Deploy one API and worker, separated into modules
Consequences: Simpler local development; independent scaling is limited
Revisit when: One module needs separate ownership or scaling evidence exists
```

An ADR records context and tradeoffs, not just the winning option.

## Practice

Take a single-file API that handles users, billing, and notifications:

1. Identify responsibilities and reasons to change.
2. Propose module boundaries and public interfaces.
3. Separate business rules from HTTP and persistence details.
4. Write one ADR comparing a modular monolith with two microservices.
5. Add a fake adapter and unit test one use case.

## Self-check

1. How do cohesion and coupling affect change cost?
2. When is a modular monolith preferable to microservices?
3. What kinds of dependencies belong behind ports?
4. Why is an interface useful even if there is only one adapter today?
5. What should an ADR include so the choice can be revisited?
