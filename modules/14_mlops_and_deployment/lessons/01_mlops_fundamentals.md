# Lesson 01 — MLOps Fundamentals

## Why it matters

Training a model once on a laptop is not the same as running a model reliably over time. **MLOps** practices make machine learning work repeatable, inspectable, and safe to hand off. Without them, results are hard to reproduce, failures are hard to debug, and it is unclear which data and code produced a given model.

## Prerequisites

- [Module 3: Classical ML](../../03_classical_ml/README.md)
- [Module 4: Deep Learning Fundamentals](../../04_deep_learning_fundamentals/README.md)
- [Module 7: Working with LLMs Locally](../../07_working_with_llms_locally/README.md)
- [Module 11: Evaluation and Observability](../../11_evaluation_and_observability/README.md)

## Key terms

- **MLOps**: A set of practices for building, deploying, and maintaining machine learning systems reliably over time.
- **Reproducibility**: The ability to obtain the same result again by using the same code, data, settings, and environment.
- **Environment pinning**: Recording exact software versions (such as Python and library versions) so the same environment can be recreated later.
- **Data version**: An identifier that points to a specific snapshot of a dataset so changes to data can be tracked.
- **Model version**: An identifier that points to a specific saved model so different trained models can be compared and recalled.
- **Artifact**: A file or bundle produced by a workflow, such as a dataset snapshot, trained model file, or evaluation report.
- **Lineage**: The recorded history of how an artifact was produced, including which data, code, and settings were used.
- **Model registry**: A catalog that stores model versions and their metadata so teams can track, review, and select models.
- **Drift**: A change over time in data or model behavior that can reduce performance (as covered in [Module 11: Evaluation and Observability](../../11_evaluation_and_observability/README.md)).

## Intuition

Think of MLOps like a lab notebook plus a shipping checklist for machine learning. A good lab notebook records what you used and what happened. A shipping checklist ensures the same recipe works outside your own machine.

If you cannot answer "Which data, which code, and which settings produced this model?", you do not have control over your system. MLOps makes those answers explicit.

```text
data version + code + settings + environment
                -> training run
                -> model artifact + metrics + lineage
```

## Formal explanation

An ML workflow can be described as a function of inputs:

`model_artifact = train(code, data_version, parameters, environment)`

**Reproducibility** means that if these inputs are the same, the output should be the same (or as close as possible). In practice, randomness, hardware differences, and floating-point behavior can still cause small differences, so recording inputs is necessary even when it is not perfectly sufficient.

Two practical mechanisms support this:

1. **Version identifiers** for data and models. Semantic-style versions like `MAJOR.MINOR.PATCH` are common. They must be compared as ordered numbers, not as plain strings.
2. **Content fingerprints** for artifacts. A cryptographic hash (such as SHA-256) maps file contents to a fixed-length string. If the content changes, the hash changes.

**Lineage** connects these pieces: it records which data version and environment produced which model version and artifacts. A **model registry** stores those model versions and metadata so a team can choose which model to use.

## Worked example

Suppose a tiny dataset file contains exactly this text:

```text
a,b
1,2
```

We compute a content fingerprint using SHA-256 and keep the first 12 hexadecimal characters as a short prefix:

- SHA-256 prefix (first 12 hex chars) = `492d5ea49605`

This prefix acts as a compact identifier for that exact content. If even one character changes, the hash will change.

Now compare two model versions:

- Version A: `1.2.3`
- Version B: `1.10.0`

A plain string comparison checks characters left to right. It compares `"2"` (from `1.2.3`) with `"1"` (from `1.10.0`) at the same position and concludes `"1.2.3" > "1.10.0"`, which is wrong.

The correct comparison splits each version into numeric parts and compares tuples:

- A = (1, 2, 3)
- B = (1, 10, 0)
- Compare left to right: 1 == 1, then 2 < 10, so (1, 2, 3) < (1, 10, 0)

Therefore `1.10.0` is newer than `1.2.3`.

Finally, track artifact sizes for one run:

- dataset snapshot: 500 MB
- trained model file: 300 MB
- evaluation report: 20 MB
- total = 500 + 300 + 20 = 820 MB

Recording the total (820 MB) helps plan storage and transfer costs.

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/01_mlops_pipeline.py`

```python
# A minimal, deterministic MLOps bookkeeping example using only the standard library.
import hashlib


def sha256_prefix(text: str, length: int = 12) -> str:
    """Return a short content fingerprint prefix for a text string."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return digest[:length]


def parse_version(version: str) -> tuple:
    """Convert a version string like '1.10.0' into a tuple of ints (1, 10, 0)."""
    return tuple(int(part) for part in version.split("."))


def is_newer(version_a: str, version_b: str) -> bool:
    """Return True if version_a is newer than version_b using numeric comparison."""
    return parse_version(version_a) > parse_version(version_b)


# 1) Content fingerprint for a tiny dataset snapshot.
data = "a,b\n1,2\n"
fingerprint = sha256_prefix(data)

# 2) Version comparison (string comparison would be misleading for 1.2.3 vs 1.10.0).
v_old = "1.2.3"
v_new = "1.10.0"
string_compare_says_old_is_newer = v_old > v_new  # Incorrect for semantic versions.
tuple_compare_says_new_is_newer = is_newer(v_new, v_old)  # Correct.

# 3) Artifact size bookkeeping (in MB).
artifacts = {
    "dataset_snapshot_mb": 500,
    "trained_model_mb": 300,
    "evaluation_report_mb": 20,
}
total_mb = sum(artifacts.values())

print("data_sha256_prefix:", fingerprint)
print("string_compare_wrong:", v_old, ">", v_new, "=", string_compare_says_old_is_newer)
print("tuple_compare_correct:", v_new, "newer than", v_old, "=", tuple_compare_says_new_is_newer)
print("total_artifact_size_mb:", total_mb)
```

## Common mistakes and pitfalls

- **Relying on "latest"**: "latest" is not a version. Use explicit data and model versions.
- **Comparing versions as strings**: This breaks when numbers grow past 9 (for example, `1.2.3` vs `1.10.0`).
- **Ignoring the environment**: The same code can behave differently with different library versions; record environment details.
- **Losing lineage**: If you cannot connect a model to its data and settings, debugging and auditing become guesswork.
- **Tracking only the model file**: Reports, schemas, and data snapshots are also artifacts that matter for reproduction.

## Practice

1. 🟢 A dataset file changes by one character. What happens to its SHA-256 fingerprint, and why is that useful?
2. 🟡 You see model versions `2.9.0` and `2.10.0`. Which is newer, and how should you compare them safely?
3. 🔴 A teammate retrains a model and gets a different metric. List four inputs you would check to debug reproducibility.

## Recap

- MLOps makes ML workflows reproducible, traceable, and easier to maintain.
- Data versions, model versions, and artifact fingerprints help identify exactly what was used.
- Lineage and a model registry connect inputs, outputs, and decisions over time.

### Self-check questions

1. What is the difference between a model version and a data version?
2. Why is tuple comparison safer than string comparison for semantic-style versions?
3. What information does lineage capture that a file name alone does not?

## Further reading

- [Google Cloud, "MLOps: Continuous delivery and automation pipelines in machine learning"](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
- [D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015)](https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems)
- [SemVer, "Semantic Versioning 2.0.0"](https://semver.org/)
