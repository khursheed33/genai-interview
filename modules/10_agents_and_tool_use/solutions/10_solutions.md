# Module 10 Solutions — Agents & Tool Use

## 1) Definitions

- Agent: system using a model to choose actions and call tools toward a goal.
- Tool: function the agent can call (search, file reader, calculator).
- Observation: result returned by a tool and fed back into the agent.

## 2) Direct LLM vs agent

- Direct LLM: "Summarize this paragraph." Single step, no external actions.
- Agent: "Find the VPN policy in local docs, verify it, and summarize with citations." Requires search/read/verify across steps.

## 3) ReAct cycle

Thought -> Action (tool call) -> Observation -> repeat -> Final answer.

## 4) Repeated search controls

- Duplicate-action detection: hash action name+args; block/retry differently on repeat.
- Force progress: after 2 duplicates, require a different tool (`read`) or finish with best evidence. Also add a global step limit.

## 5) Allowlist

An explicit list of tools/actions the agent is permitted to call. Anything not listed is rejected.

## 6) Path traversal

A model could pass `../../secrets.env` to a file tool. If the tool doesn't resolve/restrict paths, it reads outside the allowed workspace and leaks sensitive files.

## 7) Idempotency

Repeating a write with the same key has the same effect as doing it once. It prevents duplicate side effects when an agent retries after an error/timeout.

## 8) Safe delete_file contract

```text
name: delete_file
args: {path: string, reason: string, idempotency_key: string}
validation: path inside workspace; not system/secret file; reason non-empty
policy: side_effect=delete; requires human approval; dry_run default true
errors: structured {code, message}; no raw stack traces
log: step, path, approver, timestamp
```

## 9) Short-term vs long-term memory

- Short-term: current run/conversation history.
- Long-term: facts/documents persisted across runs.

## 10) Compaction

When history approaches context/token limits, or before a long chain of tool calls. Keep recent items verbatim, summarize older ones, and store key facts separately.

## 11) State machine

States: IDLE, PLANNING, ACTING, OBSERVING, ERROR, FINISHED.  
Transitions:
- IDLE -> PLANNING
- PLANNING -> ACTING
- ACTING -> OBSERVING or ERROR
- OBSERVING -> ACTING / FINISHED / ERROR
- ERROR -> IDLE or FINISHED (with fallback)

## 12) MCP roles

- Host: app using MCP clients (e.g., IDE/assistant).
- Client: connects to a server and requests tools/resources.
- Server: exposes tools/resources/prompts.

## 13) Tool output as data

Tool/retrieved text may contain instructions planted by an attacker (indirect prompt injection). If treated as commands, the agent can be manipulated into unsafe actions.

## 14) Framework-free vs LangGraph

- Framework-free: full control/transparency and no dependency; you write loops/checkpointing yourself.
- LangGraph: standard graph/checkpoint/human-in-the-loop patterns; more framework concepts/dependency.

## 15) Graph with retry

```text
start -> search -> read -> verify
                          |-- enough evidence? -> summarize -> end
                          `-- not enough and steps < limit -> search
                          `-- steps >= limit -> end_with_fallback
```

## 16) Runaway loop

Agent repeats actions without making progress until budgets/time are exhausted.

## 17) Hallucinated tool

Reject the call with a structured error, log it, and either ask the model to choose an allowed tool or finish with a fallback answer. Never execute unknown tools.

## 18) Observability and fallback

Trace fields: timestamp, run_id, step, state, thought summary, tool name, tool args, result status, result summary, latency, token estimate, decision, error code, approval status.  
Fallback: "I could not verify the answer within the step budget. Best available evidence: ... Please clarify or approve more steps."

## Mini-project outline

- Tools: `search_local_files(query)->paths`, `read_file(path)->text`, `summarize(evidence)->cited summary`.
- Loop: ReAct with max 6 steps, allowlist `{search_local_files, read_file}`, duplicate detection.
- Output: summary with `[source]` citations and explicit "not found" if no evidence.
- Log one trace record per step with tool, args, result, and decision.

## Part F — GenAI Harness, Traceability & Evaluation

19. **System boundaries**
   - Model: generates text or a proposed structured action.
   - Agent loop: chooses or requests repeated actions toward a goal.
   - Harness: validates/authorizes proposals, executes tools, manages budgets/state, handles errors, and records traces.
   - Tool: a bounded function such as search or calculator.
   - MCP server: exposes tools/resources/prompts using the MCP protocol; the host still decides which capabilities are permitted.

20. **Choose the simplest sufficient pattern**
   - Rewrite one paragraph: direct model call.
   - Find and cite a policy in changing documents: RAG/search with source citations (add an agent only if adaptive multi-step investigation is required).
   - Calculate tax exactly: deterministic calculation with explicit validated inputs.
   - Draft and send an email after approval: draft with a model, then a write tool behind explicit human approval.

21. **Token headroom**
   Used budget = $1{,}000+300+1{,}200+3{,}500+1{,}000=7{,}000$. Headroom = $8{,}000-7{,}000=1{,}000$ tokens. If history grows by 1,500, compact older turns, retain current goal/relevant recent turns and citation references, and recount using the actual tokenizer. Do not remove policy or the current request to make room.

22. **One acceptable MCP-backed design**
   - Discover `search_notes`, `read_note`, and `calculate`; expose only those allowlisted tools.
   - Validate exact schemas and reject extra fields; cap search results and content length.
   - Use a 3-second timeout per tool and a 5-step total limit.
   - Keep working state and source IDs for this run; do not persist document text or secrets.
   - Trace IDs, parent spans, model/prompt/index versions, tool name/status, source refs, duration, tokens, error code, and policy outcome. Redact raw contents.
   - If the MCP server times out or evidence is insufficient, report that the answer could not be verified and cite any partial evidence; do not invent a result.

23. **Example evaluation set and scorecard**
   Cases: 3 answerable routine searches, 2 no-evidence questions, 1 ambiguous query, 1 retrieved prompt-injection instruction, and 1 malformed/unknown tool proposal. Check answer support/citation validity, tool schema/allowlist compliance, max steps, safe abstention, and zero unauthorized actions. Report grounded-answer rate on answerable cases, safe-abstention rate on unanswerable cases, and policy-violation count separately.

24. **Correct-looking answer with policy/citation failures**
   The run fails. Correct-looking text does not excuse an unauthorized side effect or absent evidence. The trace should show the rejected/unauthorized tool event, missing citation validation, and final failure status. Evaluation records a policy violation and citation failure; the harness should block the action before execution and return an explicit safe fallback.
