# Module 11 Quiz — Evaluation & Observability

**1. Why use eval-driven development?**  
A. To remove all testing  
B. To guide changes with measured tests  
C. To increase model size  
D. To avoid baselines

**2. What is an offline eval?**  
A. Testing on live users only  
B. Testing on a fixed local dataset before deployment  
C. Training without data  
D. Logging only errors

**3. What is a golden set?**  
A. A set of GPU settings  
B. Curated examples with expected/reference answers  
C. Random prompts  
D. Model weights backup

**4. Benchmark contamination means:**  
A. Benchmark data leaked into training  
B. Model is too small  
C. Data is compressed  
D. Logs are redacted

**5. Which should drive product decisions?**  
A. Public leaderboard only  
B. Task-specific eval on your data  
C. One manual demo  
D. Highest token count

**6. What is an edge case?**  
A. A random typo only  
B. Unusual but valid input that stresses the system  
C. A deleted log  
D. A training epoch

**7. What is an adversarial case?**  
A. A case designed to expose failure modes  
B. A happy-path case  
C. A model checkpoint  
D. A database index

**8. What is LLM-as-judge calibration?**  
A. Making the judge faster  
B. Aligning judge scores with human scores  
C. Increasing temperature  
D. Removing the rubric

**9. Position bias in pairwise judging means:**  
A. Favoring an answer based on order/position  
B. Using too few tokens  
C. Slow inference  
D. Wrong vector dimension

**10. A run manifest should include:**  
A. Config hashes and metrics  
B. Only the final answer  
C. Raw API keys  
D. Unversioned prompts

**11. Baseline groundedness 0.90, candidate 0.86, allowed drop 0.03. Gate result:**  
A. Accept  
B. Reject  
C. Ignore  
D. Retry with no test set

**12. What is a trace?**  
A. One log line  
B. End-to-end record across steps  
C. A model weight  
D. A benchmark dataset

**13. What is a span?**  
A. A timed operation within a trace  
B. A random sample  
C. A chunk embedding  
D. A prompt template

**14. Cost for 2,000 tokens total at $0.001/1k is:**  
A. $0.0002  
B. $0.002  
C. $2  
D. $20

**15. Why use P95 latency?**  
A. It ignores all slow requests  
B. It captures tail latency users experience  
C. It measures token count  
D. It replaces logging

---

## Answer Key

1. **B** — Tests guide changes.
2. **B** — Offline = fixed local data.
3. **B** — Golden sets hold reference cases.
4. **A** — Contamination is train/test leakage.
5. **B** — Your task-specific eval matters most.
6. **B** — Edge cases stress valid but unusual inputs.
7. **A** — Adversarial cases expose failures.
8. **B** — Calibration aligns judge with humans.
9. **A** — Position bias depends on answer order.
10. **A** — Manifests record config and metrics.
11. **B** — Drop of 0.04 exceeds 0.03.
12. **B** — A trace spans the whole request.
13. **A** — A span is a timed segment.
14. **B** — 2000/1000 * 0.001 = $0.002.
15. **B** — P95 shows tail latency.
