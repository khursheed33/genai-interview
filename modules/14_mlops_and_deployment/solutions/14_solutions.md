# Module 14 Solutions — MLOps & Deployment

## Part A — Fundamentals and tracking

1. **CI and exit code**
   - **CI (Continuous Integration)** is the practice of automatically running checks (like lint, tests, and validations) whenever code changes.
   - An **exit code** is the numeric status a program returns when it finishes; `0` means success and a nonzero value means failure.

2. **Why experiment tracking matters with different preprocessing**
   Without tracking, you cannot tell whether a metric difference came from the model, the preprocessing, the data split, or random chance. Tracking records params/metrics/artifacts (including preprocessing config and data version) so comparisons are fair and reproducible.

3. **Best metric among 5 runs (numeric)**
   Metrics: A=0.82, B=0.79, C=0.88, D=0.85, E=0.88.
   - Compare values: 0.88 is greater than 0.85, 0.82, 0.79.
   - Best metric value = **0.88**.
   - Runs achieving 0.88: C and E = **2 runs**.

4. **What goes wrong if reproducibility pieces are missing**
   - Missing code version: you cannot recreate the exact logic that produced a result.
   - Missing data version: the same code may produce different results because inputs changed.
   - Missing config: hyperparameters/preprocessing settings are unknown, so runs cannot be compared or repeated.
   - Missing environment: dependency/runtime differences can break the run or change numerical behavior.

## Part B — Serving and Docker

5. **Health check endpoint**
   A health check endpoint (for example `/health`) reports whether the service is running and ready. It lets load balancers, Docker/orchestrators, and operators detect failures quickly and avoid sending traffic to a broken service.

6. **Throughput and time budget (numeric)**
   - Requests = 120, time = 60 seconds.
   - Throughput = $120 / 60 = 2$ requests/second.
   - Average time budget per request = $60 / 120 = 0.5$ seconds.
   - Convert to milliseconds: $0.5 \times 1000 = 500$ ms.
   **Answer:** 2 req/s and 500 ms per request.

7. **Docker image size (numeric)**
   - Layers: 120 MB + 350 MB + 30 MB + 80 MB.
   - Total = $120 + 350 = 470$; $470 + 30 = 500$; $500 + 80 = 580$ MB.
   - Decimal GB conversion: $580 / 1000 = 0.58$ GB.
   **Answer:** 580 MB = 0.58 GB.

8. **FastAPI service vs ad hoc notebook predictions**
   Reliability benefits (examples):
   - A service has a stable contract (request/response schema) and can expose a health check.
   - The same containerized/deployed code path is used repeatedly, reducing "works only in notebook" drift.
   Operational cost (one example): you must operate and monitor the service (deployment, logging, uptime, versioning), which is more work than ad hoc notebook runs.

## Part C — Batching, caching, and CI

9. **Gate and smoke test**
   - A **gate** is a required check that must pass before a change can proceed (merge/deploy).
   - A **smoke test** is a quick minimal end-to-end check that confirms the main path works (e.g., service starts and returns a prediction).

10. **Batching arithmetic (numeric)**
    - Requests = 37, batch size = 8.
    - Full batches: $8 \times 4 = 32$ requests, so 4 full batches.
    - Remaining: $37 - 32 = 5$ requests in the last batch.
    - Total batches = 4 full + 1 partial = 5 batches.
    (Also $37 / 8 = 4$ remainder $5$.)

11. **CI pass fraction and exit code (numeric)**
    - Checks: lint pass, unit pass, schema fail, smoke pass, type pass, security pass.
    - Passes = 5 checks. Total = 6 checks.
    - Fraction passing = $5/6 \approx 0.8333$ (83.33%).
    - Gate is "all must pass": $5 == 6$ is false, so overall exit code = **1** (nonzero = fail).

12. **Green CI but bad predictions after data-source change**
    Likely missing checks: data schema validation (column/type/range changes), data distribution/quality checks, and a model-behavior smoke/eval test on representative inputs. Add them as gates in CI: schema validation must pass, a small golden-set eval smoke test must meet a threshold, and pipeline fails (nonzero exit code) on any violation.

## Part D — Local LLM service

13. **Local LLM and quantization**
   - A **local LLM** is a large language model that runs on your own machine rather than a remote hosted API.
   - **Quantization** stores model weights with fewer bits to reduce memory/compute cost, usually with some quality tradeoff.

14. **4-bit memory estimate (numeric)**
   - Parameters = 7,000,000,000 (7B).
   - 4-bit = $4/8 = 0.5$ bytes per parameter.
   - Weight memory = $7{,}000{,}000{,}000 \times 0.5 = 3{,}500{,}000{,}000$ bytes.
   - Decimal GB: $3{,}500{,}000{,}000 / 1{,}000{,}000{,}000 = 3.5$ GB.
   - Plus runtime overhead 1.5 GB: $3.5 + 1.5 = 5.0$ GB total.
   - Fits in 24 GB? **Yes** ($5.0 < 24$).

15. **Safe local LLM deployment design (example)**
   - Runtime: MLX-LM on Apple Silicon (or Ollama) serving a local 4-bit instruction model.
   - Memory calculation: 7B * 0.5 bytes = 3.5 GB weights; +1.5 GB overhead = 5.0 GB, fits in 24 GB.
   - Guardrail: block requests containing sensitive keywords / disallowed intents and redact PII in outputs (per Module 12).
   - Health check: `GET /health` returns `{"status":"ok"}` when model and server are ready.
   - CI smoke test: start service, call `/health`, send one fixed prompt to `/generate`, assert non-empty safe response; fail pipeline with nonzero exit code on error.
