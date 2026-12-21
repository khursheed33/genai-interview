# Module 10 Quiz — Agents & Tool Use

**1. What makes a system an agent rather than a single LLM call?**  
A. It uses a larger model  
B. It decides actions, calls tools, and observes results across steps  
C. It only uses prompts  
D. It never uses memory

**2. In ReAct, an observation is:**  
A. The model's plan  
B. The tool result fed back into the loop  
C. A system prompt  
D. A model weight

**3. Which case is best suited to a direct LLM call, not an agent?**  
A. Multi-step research across files  
B. Summarize one short paragraph  
C. Task needing tool approvals  
D. Task needing memory across steps

**4. What is a step limit for?**  
A. Making models smarter  
B. Preventing runaway loops and cost overruns  
C. Increasing context window  
D. Replacing validation

**5. An allowlist:**  
A. Lists permitted tools/actions  
B. Stores conversation history  
C. Increases token count  
D. Converts models to GGUF

**6. Least privilege means:**  
A. Give the agent all permissions by default  
B. Give only permissions needed for the task  
C. Disable logging  
D. Use the largest model

**7. Idempotency prevents:**  
A. Duplicate side effects on retries  
B. Slow GPUs  
C. Tokenizer errors  
D. Vector dimension mismatch

**8. Path traversal risk is mitigated by:**  
A. Resolving and restricting paths to an allowed root  
B. Ignoring all file tools  
C. Larger chunk sizes  
D. More epochs

**9. What is short-term memory?**  
A. Persisted facts across all runs  
B. Current run/conversation information  
C. Model weights  
D. Disk defragmentation

**10. A state machine helps by:**  
A. Defining valid states and transitions  
B. Removing the need for tools  
C. Guaranteeing correctness  
D. Increasing model size

**11. In MCP, a server:**  
A. Exposes tools/resources/prompts  
B. Always fine-tunes models  
C. Replaces the host app  
D. Stores only logs

**12. Tool output should be treated as:**  
A. Trusted instructions  
B. Untrusted data  
C. Model weights  
D. System prompt

**13. A graph workflow node typically:**  
A. Updates state / performs a step  
B. Deletes all logs  
C. Runs only once ever  
D. Replaces validation

**14. Duplicate-action detection helps prevent:**  
A. Loops that repeat the same tool call  
B. High-quality summaries  
C. Vector recall  
D. Model quantization

**15. A good fallback response:**  
A. Pretends success  
B. States what was not verified and offers next steps  
C. Deletes the conversation  
D. Calls a random tool

---

## Answer Key

1. **B** — Agents loop through decisions, tools, and observations.
2. **B** — Observations are tool results.
3. **B** — Single-step text task needs no agent.
4. **B** — Step limits bound loops/cost.
5. **A** — Allowlists enumerate permitted actions.
6. **B** — Least privilege grants minimal access.
7. **A** — Idempotency makes retries safe.
8. **A** — Restrict resolved paths to a root.
9. **B** — Short-term memory is per-run.
10. **A** — State machines define legal transitions.
11. **A** — MCP servers expose capabilities.
12. **B** — Tool output is untrusted data.
13. **A** — Nodes perform steps/update state.
14. **A** — Duplicate detection breaks repeated-call loops.
15. **B** — Fallbacks are honest and actionable.
