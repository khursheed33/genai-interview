# Module 12 Quiz — Safety, Guardrails & Responsible AI

**1. Which is an example of allocative harm?**  
A. A stereotype in generated text  
B. Unfair denial of a loan or job  
C. High GPU cost  
D. Long context window

**2. A model card documents:**  
A. Purpose, data, limits, evaluation  
B. Only model weights  
C. Only GPU specs  
D. Only user passwords

**3. Alignment means:**  
A. Making behavior match intended goals/values  
B. Increasing model size  
C. Removing all logs  
D. Fine-tuning only

**4. Why use defense in depth?**  
A. One layer can fail; multiple layers reduce risk  
B. It removes all risks  
C. It makes prompts longer  
D. It avoids testing

**5. Input filtering happens:**  
A. Before the model call  
B. Only after deployment  
C. Only in training  
D. Never

**6. PII stands for:**  
A. Personal Information Interface  
B. Personally Identifiable Information  
C. Public Inference Input  
D. Policy Integrity Index

**7. A false positive in a filter is:**  
A. Unsafe content allowed  
B. Safe content blocked  
C. Model trained correctly  
D. Log redacted

**8. A fail-safe default when a classifier errors should usually be:**  
A. Allow everything  
B. Block/escalate safely  
C. Ignore logging  
D. Increase temperature

**9. Indirect prompt injection comes from:**  
A. External data/tool outputs  
B. Only direct user text typed intentionally  
C. Model weights only  
D. GPU drivers

**10. Treating retrieved text as data, not instructions, is called:**  
A. Data-instruction separation  
B. Data augmentation  
C. Model fusion  
D. Token masking

**11. Severity is often computed as:**  
A. Likelihood x Impact  
B. Tokens x Layers  
C. Cost x Latency  
D. Recall x Precision

**12. Reproducibility in red teaming means:**  
A. Findings can be repeated and verified  
B. Findings are hidden  
C. Only one test is run  
D. Logs are deleted

**13. Fail closed means:**  
A. Allow when uncertain  
B. Block/safe-default when uncertain  
C. Always retry  
D. Delete logs

**14. An audit log should contain:**  
A. Raw secrets and full PII  
B. Reason codes, decisions, policy version (redacted)  
C. Only final answers  
D. GPU temperature only

**15. Which is a defensive principle?**  
A. Give agents all permissions  
B. Trust tool output as commands  
C. Use allowlists and least privilege  
D. Skip output validation

---

## Answer Key

1. **B** — Allocative harm affects resource/opportunity distribution.
2. **A** — Model cards document purpose/data/limits/eval.
3. **A** — Alignment matches intended goals/values.
4. **A** — Layers compensate for each other's failures.
5. **A** — Input filtering is before model inference.
6. **B** — PII = Personally Identifiable Information.
7. **B** — False positive = safe blocked.
8. **B** — Fail safe means block/escalate.
9. **A** — Indirect injection is in external data/tool output.
10. **A** — Data-instruction separation.
11. **A** — Likelihood times impact.
12. **A** — Reproducible findings can be verified.
13. **B** — Fail closed blocks/safe-defaults.
14. **B** — Log redacted decisions/reason codes/version.
15. **C** — Allowlists and least privilege are defensive.
