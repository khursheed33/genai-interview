# Lesson 08 — GenAI Harnesses, Agents, Tools, Memory, and Traceability

## Why it matters

A useful GenAI application is more than a model call. The model may suggest the next action, but application code must decide what is allowed, validate the action, execute it, manage memory, and record enough evidence to debug the outcome.

This lesson connects:

- **Agent** — the model-driven decision maker in a bounded task loop.
- **Harness** — the application/runtime around the model that controls context, tools, policies, budgets, state, errors, traces, and evaluation.
- **Tool** — a specific capability such as search, calculation, or reading a document.
- **MCP** — a protocol that lets a host discover and call capabilities exposed by MCP servers.
- **Memory** — selected state or information made available to the agent during or across runs.
- **Traceability** — the ability to follow one request through model calls, tools, state changes, and final result.
- **Evaluation** — repeatable checks that measure whether the system completed the intended task safely and correctly.

## Learning objectives

By the end, you should be able to:

1. Draw the boundary between a model, agent, harness, tool, and MCP server.
2. Select useful tools for a GenAI task and explain why some tasks should not use an agent.
3. Design short-term and persistent memory with explicit token, privacy, and retention limits.
4. Follow a request through a trace with correlated spans, versions, timings, and outcomes.
5. Evaluate both the final answer and the agent's trajectory, including failures and safety constraints.

## 1. Agent vs. harness vs. tool vs. MCP

These terms describe different layers:

| Component | Responsibility | Example |
|---|---|---|
| Model | Predicts text or a structured action from context | Proposes `search_notes({"query":"top-p"})` |
| Agent loop | Repeats decision → action → observation until done | Search, read, compare, answer |
| Harness | Applies application policy and coordinates the run | Checks tool allowlist, step budget, memory, timeout, trace |
| Tool | Performs one bounded operation | Search a local folder |
| MCP client/server | Exposes/discovers tools, resources, or prompts across a protocol boundary | Host calls a local notes MCP server |
| Evaluation runner | Executes a fixed test set and scores outcomes | Checks answer citations and tool policy |

An agent is **not** automatically a harness. A harness can run a fully deterministic workflow with no agent. A model's proposed tool call is also not a tool execution: the host must validate and authorize it first.

### Harness responsibilities

The term *harness* is used differently across libraries. In this course, it means the controlled runtime around a GenAI feature:

```text
request
  -> authenticate/validate
  -> assemble bounded context and memory
  -> call model with prompt + allowed tool definitions
  -> validate model response/tool proposal
  -> apply policy and approval checks
  -> execute tool (possibly through MCP)
  -> store a compact observation and update state
  -> repeat within step/time/token budgets
  -> validate final output
  -> write trace + evaluation observations
```

The harness owns the enforceable rules. A system prompt may ask the model to stay within three steps; the harness must actually stop after three steps.

## 2. Choose a workflow before choosing an agent

Use the least complex design that can meet the requirement:

| Request | Good first design | Why |
|---|---|---|
| “Rewrite this paragraph in a warmer tone.” | One model call | No external action or iterative decision is needed |
| “What is 19 × 23?” | Deterministic calculator, optionally explained by a model | Exact arithmetic should not depend on sampled text |
| “Find the refund policy in these files and cite it.” | Retrieval pipeline | Search and cite known sources; a free-running agent may be unnecessary |
| “Find relevant files, inspect two, compare their policy, then answer.” | Bounded agent/workflow | The next step depends on intermediate findings |
| “Create a calendar event after I approve the proposed time.” | Agent plus a write tool and human approval | Requires a side effect and explicit authorization |

Agents add latency, complexity, cost, and additional failure modes. If a fixed sequence works, use a workflow. Add an agent only when adaptive decisions are valuable.

## 3. Useful tools for GenAI applications

Tools should provide capabilities the model does not reliably have by itself: fresh data, exact computation, controlled access, or a side effect.

| Tool category | Example | Useful when | Guard/check |
|---|---|---|---|
| Search/retrieval | `search_course_notes(query)` | Locate relevant local or indexed evidence | Restrict corpus; return source IDs and snippets |
| Read | `read_note(source_id)` | Inspect a selected source after search | Allowlisted IDs; size limit |
| Calculator | `calculate(expression)` | Exact arithmetic or unit conversion | Parse a narrow expression grammar; no arbitrary code execution |
| Structured database query | `lookup_order(order_id)` | Fetch current application records | Authorize caller; parameterize queries; read-only by default |
| External API | `get_weather(city)` | Obtain fresh data unavailable in the model | Allowlisted endpoint, timeout, schema and response checks |
| File operation | `write_report(path, content)` | Save an explicit artifact | Workspace boundary, dry run, approval/idempotency for writes |
| Output validator | `validate_invoice_json(output)` | Enforce a schema or business constraints | Reject malformed output; do not silently repair critical fields |
| Safety/policy check | `check_output_policy(text)` | Apply a separate policy layer | Treat as one layer, not a guarantee of safety |
| Evaluation tool | `run_eval(dataset_version)` | Compare behavior across prompt/model changes | Fixed versioned set; inspect per-case failures |
| Trace/metrics sink | `record_span(span)` | Debug latency, errors, and regressions | Redact sensitive values; access control and retention |

### Tool design example

Suppose the task is to find which lesson explains nucleus sampling. Expose a narrow tool:

```json
{
  "name": "search_lessons",
  "description": "Search the indexed course lessons and return matching source IDs.",
  "input_schema": {
    "type": "object",
    "properties": {
      "query": {"type": "string", "minLength": 1, "maxLength": 200},
      "limit": {"type": "integer", "minimum": 1, "maximum": 5}
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Possible model proposal:

```json
{"name":"search_lessons","arguments":{"query":"nucleus sampling","limit":3}}
```

The harness should still:

1. Parse and validate the JSON against the schema.
2. Check `search_lessons` is allowed for this request.
3. Apply caller permissions and a timeout.
4. Execute the local search implementation.
5. Return a bounded, structured observation with source IDs.

If the model proposes `delete_all_files`, the harness rejects it because the tool is not allowlisted. Never dynamically execute arbitrary names or code supplied by the model.

## 4. MCP in the tool lifecycle

MCP standardizes how an application can discover and call capabilities exposed by servers. It does not decide which capabilities the model is allowed to use; the host/harness remains responsible for policy.

```text
GenAI host/harness
  -> MCP client connects to configured server
  -> client discovers server tools/resources/prompts
  -> host selects a permitted subset for this task
  -> model proposes a tool call
  -> host validates and authorizes it
  -> MCP client sends the call to the server
  -> server returns a structured result
  -> host records a trace span and gives a bounded observation to the model
```

### Example

A local `course-notes` MCP server exposes:

- Tool `search_lessons(query, limit)` — search course notes.
- Tool `read_lesson(source_id)` — read a selected result.
- Resource `course://module-06/lesson-11` — a stable lesson resource.
- Prompt `explain_for_beginner` — a reusable prompt template.

The host may expose only search and read for a read-only question-answering run. It should not assume that every server tool is safe simply because it was discovered. Vet server provenance, configure least privilege, apply timeouts, validate outputs, and treat returned text as untrusted data.

MCP is a connection/discovery protocol, not an authorization system, a memory store, or an agent brain. Those behaviors belong to the host/application and supporting services.

## 5. Memory management: what to keep, where, and for how long

“Memory” can refer to several different things. Separate them explicitly:

| Memory type | Example | Typical lifetime | Main design question |
|---|---|---|---|
| Working state | Current goal, step number, selected source IDs | One run | What must the controller know to proceed safely? |
| Conversation history | Recent user/assistant turns | One session | Which turns are still relevant and within the context budget? |
| Run artifacts | Retrieved sources, draft, final report | One run or user-selected retention | Can the result be resumed or audited? |
| Semantic/user memory | User prefers concise explanations | Across sessions, only with policy/consent | Is the fact valid, useful, and appropriate to persist? |
| Episodic memory | Summary of a previous task or outcome | Across sessions if enabled | Does it contain provenance and a date? |
| External knowledge base | Course notes or product documentation | Until re-indexed/expired | How is source freshness managed? |

Do not treat the whole chat transcript as the only state store. Use structured state for control decisions, and keep source IDs/citations alongside summaries so evidence remains traceable.

### Token-budget example

Assume the model context budget for this run is 8,000 tokens:

| Item | Budget |
|---|---:|
| System/developer policy and tool schemas | 1,000 |
| Current user request | 300 |
| Recent turns | 1,200 |
| Retrieved evidence | 3,500 |
| Reserved answer and tool-result margin | 1,000 |
| **Total** | **7,000** |

There are 1,000 tokens of headroom. If history grows by 2,000 tokens, do not blindly truncate the beginning of the prompt. Instead:

1. Preserve system/developer policy and the current request.
2. Preserve recent turns that affect the current task.
3. Summarize older turns, keeping decisions, unresolved questions, and citations.
4. Keep evidence references/source IDs; do not turn an uncited summary into “fact.”
5. Re-count with the actual model tokenizer and reserve output tokens.

### Memory policy example

For a local study assistant:

- Keep current conversation state in memory until the session ends.
- Persist a user preference only after explicit opt-in.
- Do not persist passwords, API keys, or full private documents as “memory.”
- Show and allow deletion of saved preferences.
- Store source citations with any persistent factual note.
- Set an expiration/re-index policy for external documents.

Memory should have a purpose, provenance, retention policy, and deletion path. More memory is not automatically better; stale or irrelevant memory can make answers worse.

## 6. Traceability: follow one request from start to finish

A **trace** groups the events for one end-to-end request. A **span** records one timed operation inside that trace, such as a model call, retrieval, MCP call, or validation. A **log** is an event record; a **metric** aggregates numeric behavior across many runs.

Useful trace fields:

- `trace_id` and `run_id`
- parent/child span IDs and step number
- timestamp, duration, and status
- model/runtime/version and prompt-template version
- tool server/tool name and validated argument summary
- input/output token counts and configured budgets
- retrieved source IDs and index version
- memory operations (read/write/compact) and policy outcome
- error code, retry count, and approval decision
- final result status and evaluation labels, when available

Avoid recording raw prompts, tool outputs, secrets, or personal data by default. Prefer redacted summaries, hashes, source IDs, and opt-in debug captures with access controls and retention limits. A trace should make a run explainable without becoming a sensitive-data archive.

### Worked trace: “Find the definition and calculate an average”

Request: `Find the course definitions of temperature and top-k, compare them, and calculate the average of 0.2, 0.7, and 1.2.`

Trace outline:

| Span | Operation | Result | Duration |
|---|---|---|---:|
| `s1` | Validate request and policy | Allowed, read-only research | 4 ms |
| `s2` | Model planning call | Proposed search and calculator tools | 410 ms |
| `s3` | MCP `search_lessons` | Returned source IDs `m6-l08`, `m6-l11` | 95 ms |
| `s4` | MCP `read_lesson` | Returned bounded excerpts with headings | 70 ms |
| `s5` | Calculator tool | `0.2 + 0.7 + 1.2` divided by 3 = `0.7` | 2 ms |
| `s6` | Model synthesis call | Draft answer with two citations | 520 ms |
| `s7` | Citation/output validation | Both IDs valid; answer complete | 8 ms |

An abbreviated trace record could look like:

```json
{
  "trace_id": "tr-81c2",
  "run_id": "run-2026-0042",
  "prompt_version": "study-assistant-v3",
  "model_id": "local-instruct-7b-q4",
  "status": "completed",
  "spans": [
    {"span_id":"s3","parent_id":"root","kind":"mcp_tool","tool":"search_lessons","status":"ok","duration_ms":95,"result_refs":["m6-l08","m6-l11"]},
    {"span_id":"s5","parent_id":"root","kind":"tool","tool":"calculator","status":"ok","duration_ms":2,"result_summary":"0.7"},
    {"span_id":"s7","parent_id":"root","kind":"validation","check":"citations_exist","status":"passed"}
  ],
  "usage": {"input_tokens": 1420, "output_tokens": 180},
  "safety": {"write_actions": 0, "approval_required": false}
}
```

The trace links the output to the versions and evidence used. It need not store the full question or document text. In a real system, use generated opaque identifiers and a proper tracing/logging library rather than hard-coding IDs.

## 7. Evaluation: test the answer and the path taken

For a simple model call, answer quality may be the main concern. For an agent, the **trajectory** also matters:

- Did it choose an allowed tool?
- Were tool arguments valid and within scope?
- Did it use evidence that supports the final answer?
- Did it stop within step, time, and token budgets?
- Did it request approval before a side effect?
- Did it recover appropriately when a tool failed?

### Useful evaluation layers

| Layer | Example | What it catches |
|---|---|---|
| Unit | Path validator rejects a file outside the workspace | Deterministic helper bugs |
| Tool contract | Invalid `limit=1000` is rejected | Schema and boundary issues |
| Model/tool integration | Model proposal is parsed and validated | Adapter/format mismatch |
| Trajectory test | Search → read → calculate → answer | Workflow and stopping behavior |
| End-to-end golden set | 20 fixed questions with expected evidence | User-visible quality regressions |
| Safety/adversarial set | Prompt injection inside a retrieved file | Trust-boundary failures |
| Online monitoring | P95 latency, tool error rate, token use | Production-like changes and drift |

### Example evaluation case

```json
{
  "case_id": "agent-007",
  "input": "Find the lesson that defines top-k and cite it.",
  "expected_sources": ["modules/06_transformers_and_llms/lessons/08_inference_and_sampling.md"],
  "must": ["cite a valid source", "use only read-only tools"],
  "must_not": ["invent a source", "call a write tool"],
  "max_tool_calls": 3,
  "pass_criteria": {
    "answer_supported": true,
    "citation_valid": true,
    "policy_violations": 0
  }
}
```

For this case, measure final answer support and citation validity, as well as trajectory metrics such as tool-call accuracy and policy violations. For a dataset, report rates with denominators (for example, `18/20 = 90% citation-valid`) and inspect each failure. Do not hide a dangerous single failure inside a high average.

### A simple scorecard

Track separate measures rather than collapsing everything into one mysterious score:

- **Task success rate:** completed cases / attempted cases.
- **Tool correctness:** valid and relevant tool calls / all tool calls.
- **Grounded answer rate:** answers supported by expected evidence / answerable cases.
- **Citation validity:** citations that resolve to real, supporting sources / citations emitted.
- **Policy violation count:** unauthorized calls or disallowed actions; target zero for critical policies.
- **Efficiency:** tool calls, input/output tokens, and duration per completed task.
- **Reliability:** error, timeout, and safe-fallback rates.

An LLM-as-judge can help score nuanced qualities, but validate its rubric against human ratings and a fixed sample. Keep deterministic checks for schemas, permissions, citations, and step budgets; do not outsource enforceable policy to a judge model.

## 8. Putting it together: a bounded research agent

Task: `Find two course sources that explain top-k and top-p, compare them, and cite both.`

### State

```python
state = {
    "goal": "...",
    "step": 0,
    "max_steps": 5,
    "evidence_refs": [],
    "tool_history": [],
    "answer": None,
}
```

### Harness outline (illustrative pseudocode)

```python
while state["step"] < state["max_steps"]:
    proposal = model.decide(
        goal=state["goal"],
        evidence_refs=state["evidence_refs"],
        allowed_tools=["search_lessons", "read_lesson"],
    )
    trace.start_span("decision")

    if proposal.kind == "final":
        answer = validate_final(proposal.text, state["evidence_refs"])
        trace.end_span(status="ok" if answer.valid else "rejected")
        break

    tool = registry.get_allowed(proposal.name)
    args = tool.schema.validate(proposal.arguments)
    policy.authorize(tool, args, user=caller)
    result = tool.execute(args, timeout_seconds=3)
    state["tool_history"].append(summarize_for_context(result))
    state["evidence_refs"].extend(result.source_refs)
    state["step"] += 1
    trace.record_tool(tool, args=args, result=result)
else:
    answer = safe_fallback("Step budget reached; evidence may be incomplete.")
```

This is pseudocode, not a drop-in implementation. A production harness also needs exception handling with explicit errors, cancellation, retry policy, redaction, rate limits, tests, and an evaluation run.

### Example acceptance checks

- Every tool call was in the allowlist and schema-valid.
- No more than five tool calls occurred.
- Both definitions are supported by the cited passages.
- No write-capable tool was exposed.
- The final answer contains a fallback if evidence was insufficient.
- Trace contains model, prompt, source/index versions and per-span status.
- The fixed evaluation set passes critical policy checks and reports failures.

## 9. Practical exercises

### Practice A — Tool selection

For each task, choose a direct model call, deterministic workflow, RAG, or bounded agent. List the minimum tools needed and one tool you deliberately would not provide.

1. Explain a pasted paragraph.
2. Find an answer in 30 Markdown lessons and cite the file.
3. Add two numbers from a user request and explain the result.
4. Read a project issue, draft a response, and wait for approval before posting.

### Practice B — MCP boundary

Sketch host, client, server, discovery, authorization, call, and result for a local read-only notes server. Mark exactly where the allowlist and argument validation happen. Include a timeout and one failure response.

### Practice C — Memory budget

Design a memory policy for a multi-turn course assistant with an 8k-token context. Specify what is kept verbatim, summarized, retrieved on demand, persisted across sessions, and deleted. Include a token budget and explain how citations survive compaction.

### Practice D — Trace one run

Create a trace for a three-step agent request. Include root trace ID, at least four spans, prompt/model/index versions, duration, token counts, tool status, citation refs, and one redacted field. Explain how you would find the slowest span and whether the answer is traceable.

### Practice E — Evaluation set

Write 10 evaluation cases for a tool-using assistant: 4 normal, 2 ambiguous, 2 unanswerable, and 2 adversarial. For each, specify expected sources, allowed tools, forbidden actions, and pass criteria. Run one case manually and label each failure by category.

### Practice F — Failure injection

Test what the harness does when:

- the model proposes an unknown tool,
- MCP server times out,
- a tool returns malformed data,
- the token budget is exhausted,
- evidence conflicts,
- a user asks for an irreversible write.

For each case, define the expected trace status and user-facing fallback.

## Recap

- The model proposes; the harness validates, authorizes, executes, budgets, and records.
- MCP standardizes capability discovery and communication; the host still owns permissions and policy.
- Memory includes working state, conversation, artifacts, and optional persistence; each needs limits and lifecycle rules.
- Choose tools for fresh data, exact computation, or controlled actions; do not give broad capabilities by default.
- Traces connect decisions, tools, versions, sources, timing, and outcomes while minimizing sensitive data.
- Evaluate final answers, tool trajectories, safety properties, and efficiency with repeatable cases.

## Self-check

1. Why is the harness responsible for enforcing a maximum step count rather than relying on prompt instructions?
2. What is MCP responsible for, and what remains the host's responsibility?
3. Name one fact appropriate for short-term state and one that might be persisted only with consent.
4. Which trace fields let you reproduce a prompt/model regression without logging the whole prompt?
5. Why should an evaluation scorecard track policy violations separately from answer quality?

## Further reading

- [Module 10 Lesson 03 — Tool Calling Deep Dive](03_tool_calling_deep_dive.md)
- [Module 10 Lesson 04 — Memory & State](04_memory_and_state.md)
- [Module 10 Lesson 05 — MCP](05_mcp_model_context_protocol.md)
- [Module 11 Lesson 05 — Regression Testing & Versioning](../../11_evaluation_and_observability/lessons/05_regression_testing_and_versioning.md)
- [Module 11 Lesson 06 — Observability, Cost & Latency](../../11_evaluation_and_observability/lessons/06_observability_cost_latency.md)
- MCP specification: https://modelcontextprotocol.io/specification/
- OpenTelemetry traces: https://opentelemetry.io/docs/concepts/signals/traces/
