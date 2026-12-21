# Module 10 Exercises — Agents & Tool Use

## Part A — Agents and ReAct

1. 🟢 Define agent, tool, and observation.
2. 🟡 Give one case where a direct LLM call is better than an agent, and one where an agent helps.
3. 🟡 Write the ReAct cycle in order.
4. 🔴 A ReAct agent repeats `search("vpn")` three times. Propose two controls to prevent this.

## Part B — Tools and safety

5. 🟢 What does an allowlist do?
6. 🟡 Why is path traversal a risk for a file-reading tool?
7. 🟡 Explain idempotency for a write tool.
8. 🔴 Design a safe `delete_file(path)` tool contract with validation and approval.

## Part C — Memory and state

9. 🟢 Difference between short-term and long-term memory?
10. 🟡 When should an agent compact its history?
11. 🔴 Define a state machine for a research agent (states + allowed transitions).

## Part D — MCP and workflows

12. 🟢 Define MCP host, client, server.
13. 🟡 Why treat tool output as data, not instructions?
14. 🟡 Compare framework-free vs LangGraph workflows. Give one pro/con each.
15. 🔴 Draw a graph workflow with a retry branch and a step limit.

## Part E — Reliability

16. 🟢 What is a runaway loop?
17. 🟡 What should happen when the model invents a tool name?
18. 🔴 Design observability fields for an agent trace (at least 8 fields) and a fallback response.

## Mini-project checkpoint

Build (on paper or in code) a "research & summarize" agent:
- tools: `search_local_files`, `read_file`, `summarize`
- constraints: max 6 steps, allowlist, duplicate detection
- output: cited summary
- logs: trace with step number, tool, args, result, decision

## Part F — GenAI Harness, Traceability & Evaluation

19. 🟢 Explain the difference between a model, an agent loop, a harness, a tool, and an MCP server.
20. 🟡 Choose direct model call, workflow, RAG, or bounded agent for each: rewrite one paragraph; find and cite a policy in changing documents; calculate tax exactly; draft an email and wait for approval before sending.
21. 🟡 An 8,000-token context reserves 1,000 tokens for policy/tools, 300 for the request, 1,200 for recent turns, 3,500 for evidence, and 1,000 for output. How much headroom remains? What should the harness do if conversation history grows by 1,500 tokens?
22. 🔴 Design a three-tool MCP-backed research harness. Specify discovery, allowlist, schema validation, timeout, memory policy, max steps, trace fields, and a safe fallback.
23. 🔴 Build 8 evaluation cases for an agent: 3 normal, 2 unanswerable, 1 ambiguous, and 2 adversarial. Define answer checks, trajectory checks, and one policy metric.
24. 🔴 A run returns a plausible answer but used an unauthorized write tool and has no citation. Explain why answer correctness alone is insufficient and define the evaluation/trace outcome.
