# Module 11 Exercises — Evaluation & Observability

## Part A — Fundamentals and benchmarks

1. 🟢 Define offline eval, online eval, baseline, and acceptance gate.
2. 🟡 Why is "it seems good" risky for LLM features?
3. 🟡 What is benchmark contamination?
4. 🔴 Model A scores 92 on a public benchmark but 70 on your golden set; Model B scores 84/94. Which would you deploy and why?

## Part B — Test sets and judges

5. 🟢 Give one example each of a normal, edge, and adversarial test case for an HR RAG chatbot.
6. 🟡 What fields would you include in a golden-set record? List at least 6.
7. 🟡 Write a 0-2 rubric for "answer relevance."
8. 🔴 Explain two biases of LLM-as-judge and how to mitigate them.

## Part C — Regression and versioning

9. 🟢 What belongs in an eval run manifest?
10. 🟡 Baseline groundedness 0.90; candidate 0.86. Gate allows drop <=0.03. Accept or reject? Explain.
11. 🔴 Design a regression suite (metrics + thresholds) for a RAG app with citations.

## Part D — Observability

12. 🟢 What is the difference between a log, trace, and span?
13. 🟡 Compute cost: 1,800 input tokens, 250 output tokens, price $0.001/1k tokens.
14. 🟡 Why use P95 latency instead of average?
15. 🔴 Design 10 log fields for a tool-using agent request, including redaction rules.
