# Module 14 Quiz — MLOps & Deployment

**1. The main goal of MLOps is to:**  
A. Make models larger  
B. Make ML systems reproducible, deployable, and maintainable  
C. Remove the need for evaluation  
D. Replace version control

**2. In CI (Continuous Integration), a lint check primarily:**  
A. Measures model accuracy  
B. Analyzes code for style/simple issues without full program execution  
C. Trains a new model  
D. Encrypts the dataset

**3. A CI pipeline runs 3 checks: lint pass, unit pass, schema fail. Under an "all must pass" gate, the exit code is:**  
A. 0  
B. 1  
C. 2  
D. 3

**4. Why is data schema validation useful in ML CI?**  
A. It makes training faster by skipping data  
B. It catches input column/type/range changes before they break training or serving  
C. It replaces unit tests  
D. It guarantees perfect model accuracy

**5. Experiment tracking is most useful for:**  
A. Comparing runs with their params, metrics, and artifacts  
B. Hiding configuration  
C. Avoiding evaluation  
D. Generating random datasets

**6. A model service handles 120 requests in 60 seconds. The average throughput is:**  
A. 0.5 req/s  
B. 2 req/s  
C. 60 req/s  
D. 120 req/s

**7. A Docker image has layers 120 MB + 350 MB + 30 MB + 80 MB. The total size is:**  
A. 480 MB  
B. 500 MB  
C. 580 MB  
D. 1.2 GB

**8. A health check endpoint is used to:**  
A. Improve training loss  
B. Report whether a service is running/ready  
C. Compress model weights  
D. Generate embeddings

**9. A service receives 37 requests with batch size 8. How many batches are needed total?**  
A. 4  
B. 5  
C. 6  
D. 8

**10. Which is the best reason to add caching to a model-serving endpoint?**  
A. To change model weights automatically  
B. To reuse results for repeated identical requests and reduce latency/cost  
C. To skip health checks  
D. To disable monitoring

**11. A 4-bit quantized 8B-parameter model needs about how much weight memory (decimal GB)?**  
A. 0.5 GB  
B. 2.0 GB  
C. 4.0 GB  
D. 8.0 GB

**12. If a local LLM request uses 1 prompt token and generates 3 output tokens, total tokens are:**  
A. 2  
B. 3  
C. 4  
D. 5

**13. Why is "local LLM means safe" a mistake?**  
A. Local models cannot run on Macs  
B. Local deployment still needs guardrails because unsafe outputs and prompt injection/data leakage risks remain  
C. Local models never use tokens  
D. Guardrails only work in the cloud

**14. A smoke test before deploying a local LLM service should:**  
A. Prove the model is perfect on all tasks  
B. Quickly confirm the main path works (e.g., health and one guarded generation)  
C. Replace all evaluation and monitoring  
D. Only check code formatting

**15. Which CI outcome should block deployment?**  
A. All checks pass (exit code 0)  
B. A data schema validation gate fails (exit code 1)  
C. Logs are pretty  
D. The model name is short

---

## Answer Key

1. **B** — MLOps focuses on reliable, reproducible ML delivery and operation.
2. **B** — Lint checks code style/simple issues statically.
3. **B** — 2/3 passed but the gate requires all pass, so exit code is nonzero (1).
4. **B** — Schema validation catches upstream data contract changes early.
5. **A** — Tracking makes runs comparable and reproducible.
6. **B** — 120 / 60 = 2 requests per second.
7. **C** — 120+350+30+80 = 580 MB.
8. **B** — Health checks report liveness/readiness.
9. **B** — 37/8 = 4 full batches (32) + 1 partial (5) = 5 batches.
10. **B** — Caching avoids recomputation for repeated requests.
11. **C** — 8e9 params * 0.5 bytes = 4.0 GB.
12. **C** — 1 prompt + 3 output = 4 tokens.
13. **B** — Local execution reduces some risks but does not remove safety risks.
14. **B** — Smoke tests are quick end-to-end sanity checks.
15. **B** — A failed required gate should block deployment.