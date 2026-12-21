# Lesson 06 — CI for ML

## Why it matters

Machine learning code can "work on my laptop" while silently breaking data assumptions, model behavior, or deployment interfaces. **CI (Continuous Integration)** automates checks on every change so problems are caught before they reach users. For ML systems, CI must test not only code but also data and model behavior.

## Prerequisites

- [Module 14 Lesson 01: MLOps Fundamentals](01_mlops_fundamentals.md)
- [Module 14 Lesson 03: Model Serving with FastAPI](03_model_serving_fastapi.md)
- [Module 11: Evaluation & Observability](../../11_evaluation_and_observability/README.md)

## Key terms

- **CI (Continuous Integration)**: A practice where code changes are automatically checked by running tests and other validations on each change (for example, on every pull request).
- **Lint**: An automated check that analyzes code for style, formatting, or simple bug patterns without running the full program logic.
- **Unit test**: A small automated test that verifies one function or component in isolation.
- **Smoke test**: A quick, minimal test that checks whether the main system path works at all (for example, "the model loads and returns a prediction").
- **Data schema validation**: A check that data has the expected columns, types, ranges, or required fields before training or serving.
- **Gate**: A required check that must pass before a change is allowed to proceed (such as merging or deploying).
- **Pipeline**: An ordered sequence of automated steps, such as lint -> unit tests -> schema validation -> smoke test.
- **Exit code**: A numeric status returned by a program when it finishes; `0` usually means success and any nonzero value means failure.

## Intuition

Think of CI as a pre-flight checklist for ML changes. A plane does not take off because one gauge looks fine; it takes off when all required checks pass. In ML, a clean code style check is useful, but it is not enough if the input data schema changed or the model can no longer produce a valid prediction.

```text
Code change
  -> lint (style/bugs)
  -> unit tests (logic)
  -> data schema validation (inputs are valid)
  -> smoke test (end-to-end path works)
  -> gate: all pass? merge/deploy : block
```

## Formal explanation

A CI **pipeline** is a sequence of checks $c_1, c_2, \ldots, c_n$. Each check returns a pass/fail result. We can represent pass as `True` (or 1) and fail as `False` (or 0).

Let $p$ be the number of passing checks:

$$
p = \sum_{i=1}^{n} \mathbf{1}[c_i = \text{pass}]
$$

A common CI **gate** rule is "all checks must pass":

$$
\text{overall pass} = (p == n)
$$

The process reports an **exit code** so automation tools can decide what to do:

$$
\text{exit code} = \begin{cases}
0 & \text{if overall pass}\\
1 & \text{if any check fails}
\end{cases}
$$

(Any nonzero exit code indicates failure; `1` is a common convention.)

For ML systems, the checks should cover different risk layers:
- **Lint** catches obvious code issues early.
- **Unit tests** verify deterministic logic (feature transforms, schema helpers, metric calculations).
- **Data schema validation** catches upstream data changes before they corrupt training or serving.
- **Smoke tests** confirm the integrated system still runs (for example, the FastAPI endpoint from [Lesson 03](03_model_serving_fastapi.md) returns a response).

## Worked example

Suppose a pull request triggers three CI checks:

| Check | Result |
|---|---|
| lint | pass |
| unit test | pass |
| data schema validation | fail |

Step 1: Count passes.

$$
p = 1 (\text{lint}) + 1 (\text{unit}) + 0 (\text{schema}) = 2
$$

Step 2: Total checks $n = 3$, so $2/3$ checks passed.

Step 3: Apply the gate rule (all must pass).

$$
\text{overall pass} = (2 == 3) = \text{False}
$$

Step 4: Compute exit code.

$$
\text{exit code} = 1 \quad (\text{nonzero means fail})
$$

The CI pipeline should block the merge and report the schema failure. This is exactly the kind of issue that can slip through if CI only runs code linting.

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/06_ci_checks.py`

```python
"""Simulate a tiny CI pipeline for an ML project (standard library only)."""

# Each check is True for pass, False for fail.
checks = {
    "lint": True,
    "unit": True,
    "schema": False,  # Data schema validation failed.
}

# Count passes and compute an overall exit code.
passed = sum(1 for ok in checks.values() if ok)
total = len(checks)
all_passed = passed == total
exit_code = 0 if all_passed else 1  # 0 = success, nonzero = failure

print("CI check results:")
for name, ok in checks.items():
    status = "PASS" if ok else "FAIL"
    print(f"  {name}: {status}")

print(f"Passed: {passed}/{total}")
print(f"Overall pass: {all_passed}")
print(f"Exit code: {exit_code}")

# The gate should fail because schema validation failed.
assert passed == 2
assert total == 3
assert all_passed is False
assert exit_code == 1
```

Reference CI configuration (YAML, **REFERENCE ONLY** — not executed by the Python script):

```yaml
# REFERENCE ONLY: minimal GitHub Actions workflow for ML CI
name: ml-ci
on: [pull_request]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Install deps
        run: pip install -r requirements.txt
      - name: Lint
        run: ruff check .
      - name: Unit tests
        run: pytest -q
      - name: Data schema validation
        run: python scripts/validate_schema.py
      - name: Smoke test
        run: python scripts/smoke_test_model.py
```

## Common mistakes and pitfalls

- **Flaky tests**: Tests that pass/fail randomly erode trust in CI; fix or quarantine them instead of ignoring failures.
- **Skipping data checks**: Code can be perfect while incoming data breaks training or serving; include data schema validation as a gate.
- **No pinned environment**: Unpinned dependencies can make CI pass today and fail tomorrow; pin versions for reproducibility (see [Lesson 01](01_mlops_fundamentals.md)).
- **Green builds that do not test model behavior**: Lint and unit tests can pass while the model outputs nonsense; add a smoke test or eval smoke check tied to [Module 11](../../11_evaluation_and_observability/README.md).

## Practice

1. 🟢 A pipeline has 5 checks and 4 pass. What is the exit code under an "all must pass" gate?
2. 🟡 Why is a smoke test useful even when unit tests pass?
3. 🔴 Design a CI gate for a model-serving API that includes code, data, and behavior checks. Which failures should block deployment?

## Recap

- CI automates checks so broken code, data, or model behavior is caught early.
- ML CI should include lint, unit tests, data schema validation, and smoke tests.
- A gate uses pass/fail results to produce an exit code: `0` for success, nonzero for failure.

### Self-check questions

1. What is the difference between a unit test and a smoke test?
2. Why does a nonzero exit code matter in a CI pipeline?
3. Which CI check would catch a renamed input column before training?

## Further reading

- GitHub Actions documentation: https://docs.github.com/en/actions
- Martin Fowler, "Continuous Integration": https://martinfowler.com/articles/continuousIntegration.html
- Google, "Testing and Debugging in Machine Learning": https://developers.google.com/machine-learning/testing-debugging
