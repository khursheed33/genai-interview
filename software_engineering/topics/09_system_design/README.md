# Topic 09 — System Design

## Goal

Turn product requirements into an architecture that meets user, reliability, security, latency, and cost needs. System design is a process of making tradeoffs, not drawing a fashionable diagram.

## A repeatable design sequence

1. **Clarify the product:** users, core flows, read/write patterns, data sensitivity, and failure expectations.
2. **Write functional requirements:** what the system must do.
3. **Write non-functional requirements (NFRs):** availability, latency, throughput, durability, privacy, and cost.
4. **Estimate scale:** requests, data growth, peak/average ratio, and concurrent work.
5. **Choose boundaries:** client, API, application services, data stores, queues, and external dependencies.
6. **Walk through a request:** identify the synchronous path and any asynchronous work.
7. **Analyze failure modes:** timeouts, retries, duplicate messages, partial writes, dependency outages.
8. **Add security and observability:** identity, authorization, audit, logs, metrics, and traces.
9. **State tradeoffs and evolution:** what is simple now and what signal would justify changing it.

## Worked capacity example

Assume a service has 50,000 daily active users, each making 20 requests/day:

$$
50{,}000 \times 20 = 1{,}000{,}000 \text{ requests/day}
$$

Average rate:

$$
1{,}000{,}000 / 86{,}400 \approx 11.6 \text{ requests/second}
$$

If the peak is 8 times the average, design for about `93 requests/second` before adding headroom. This is a starting estimate, not a sizing guarantee: request mix, payload size, database work, and latency targets determine actual capacity.

Suppose each user creates 3 records/day at 2 KB each:

$$
50{,}000 \times 3 \times 2\text{ KB} = 300\text{ MB/day}
$$

At 365 days this is roughly 110 GB before indexes, replicas, backups, and metadata. The estimate suggests retention and storage growth need explicit treatment.

## Architecture sketch

For a task-management application:

```text
Browser (React)
  -> HTTPS API (Python)
       -> auth + request validation
       -> task service / business rules
       -> relational database
       -> queue -> worker -> email provider
```

The HTTP request should usually save the task and enqueue a notification, then return. Sending email synchronously couples API availability and latency to the mail provider. The asynchronous design adds queue/worker operations and requires idempotency and retry handling.

## Important decisions and tradeoffs

### Relational database vs. document store

Choose a relational database when relationships, transactions, constraints, and flexible querying are important. Choose a document store when records are naturally aggregate-shaped and access patterns favor retrieving whole documents. Do not select a database by trend alone; state query shapes and consistency needs.

### Cache vs. source of truth

A cache can reduce repeated reads, but it introduces invalidation, stale data, and cache-outage behavior. For example, cache a public product catalog for 60 seconds; do not make a cache the only durable copy of a payment record.

### Synchronous vs. asynchronous

- Synchronous: caller waits for a result; good for quick validation and reads.
- Asynchronous: caller receives an accepted/job ID; good for slow, retryable work.
- Use a queue when work must survive process restarts, be retried, or be load-levelled.

### Availability and failure budgets

An uptime target of 99.9% allows approximately:

$$
0.001 \times 30 \times 24 \times 60 \approx 43.2\text{ minutes downtime/month}
$$

The target drives redundancy, deployment strategy, alerting, and cost. A higher availability target is not free.

## Practice

Design a URL shortener or issue tracker. Include:

- 3 functional requirements and 3 NFRs with measurable targets.
- A rough request/storage estimate and explicit assumptions.
- One architecture diagram and one request sequence.
- Data model and consistency requirements.
- A failure table for database, queue, and external API outages.
- Security boundaries, observability fields, and a cost/complexity tradeoff.

## Self-check

1. Why estimate peak rather than only average traffic?
2. What does a queue improve, and what new failure modes does it add?
3. When is a cache unsafe or unnecessary?
4. Which requirement would make you choose a relational transaction?
5. What evidence would justify splitting a monolith into services?
