# Module 14 Exercises — MLOps & Deployment

## Part A — Fundamentals and tracking

1. 🟢 Define **CI (Continuous Integration)** and **exit code** in your own words.
2. 🟡 Why is experiment tracking important when comparing two model runs that use different data preprocessing?
3. 🟡 An ML team ran 5 experiments. Run A metric = 0.82, Run B = 0.79, Run C = 0.88, Run D = 0.85, Run E = 0.88. What is the best metric value, and how many runs achieved it? Show the comparison.
4. 🔴 A reproducible training run requires code version, data version, config, and environment. Explain what can go wrong if each one is missing.

## Part B — Serving and Docker

5. 🟢 What is a **health check** endpoint, and why should a model service expose one?
6. 🟡 A FastAPI service handles 120 requests in 60 seconds with no failures. Compute the average throughput in requests/second. Then compute the average time budget per request in milliseconds.
7. 🟡 A Docker image has layers sized 120 MB (base), 350 MB (dependencies), 30 MB (app code), and 80 MB (model file). Compute the total image size in MB and in GB (decimal, 1000 MB = 1 GB).
8. 🔴 Compare deploying a model as a local FastAPI service versus running ad hoc notebook predictions. Give two reliability benefits and one operational cost.

## Part C — Batching, caching, and CI

9. 🟢 Define **gate** and **smoke test** in the context of CI for ML.
10. 🟡 A service receives 37 prediction requests. If the batch size is 8, how many full batches are there, how many requests are in the last batch, and how many batches are needed total? Show the arithmetic.
11. 🟡 A CI pipeline runs 6 checks: lint pass, unit pass, schema fail, smoke pass, type pass, security pass. How many checks pass, what fraction passes, and what is the overall exit code under an "all must pass" gate?
12. 🔴 Your CI is green, but users report bad predictions after a data-source change. Which missing checks likely caused this, and how would you add them as gates?

## Part D — Local LLM service

13. 🟢 Define **local LLM** and **quantization**.
14. 🟡 A 7-billion-parameter model is stored in 4-bit format. Estimate weight memory in GB using $1\ \text{byte} = 8\ \text{bits}$ and decimal GB ($10^9$ bytes = 1 GB). If runtime overhead is 1.5 GB, what is the total estimated memory? Does it fit in 24 GB?
15. 🔴 Design a safe local LLM deployment for a private document assistant: include model runtime choice (Ollama or MLX-LM), one memory calculation, one guardrail, one health check, and one CI smoke test.
