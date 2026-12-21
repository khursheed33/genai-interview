"""Module 11 Notebook 05: Regression gate with run manifests (offline).

Run:
    python modules/11_evaluation_and_observability/notebooks/05_regression.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def make_manifest(name: str, config: dict, metrics: dict) -> dict:
    serialized = json.dumps(config, sort_keys=True).encode("utf-8")
    return {
        "run_id": f"{name}-{hashlib.sha256(serialized).hexdigest()[:8]}",
        "name": name,
        "config": config,
        "config_hash": hashlib.sha256(serialized).hexdigest()[:16],
        "metrics": metrics,
    }


def regression_gate(baseline: dict, candidate: dict) -> tuple[bool, list[str]]:
    b, c = baseline["metrics"], candidate["metrics"]
    reasons: list[str] = []
    if c["schema_validity"] < 0.95:
        reasons.append("schema validity below 0.95")
    if c["groundedness"] < b["groundedness"] - 0.03:
        reasons.append("groundedness regressed > 0.03")
    if c["citation_accuracy"] < b["citation_accuracy"] - 0.02:
        reasons.append("citation accuracy regressed > 0.02")
    if c["canonical_failures"] > 0:
        reasons.append("canonical failures present")
    return not reasons, reasons


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(exist_ok=True)

    baseline = make_manifest(
        "v1",
        {"prompt": "answer with context", "model": "local-small", "temperature": 0.2, "top_k": 3},
        {"schema_validity": 0.97, "groundedness": 0.91, "citation_accuracy": 0.95, "canonical_failures": 0},
    )
    candidate_bad = make_manifest(
        "v2",
        {"prompt": "be friendly, answer freely", "model": "local-small", "temperature": 0.7, "top_k": 1},
        {"schema_validity": 0.88, "groundedness": 0.84, "citation_accuracy": 0.90, "canonical_failures": 1},
    )
    candidate_good = make_manifest(
        "v3",
        {"prompt": "answer only from context", "model": "local-small", "temperature": 0.2, "top_k": 4},
        {"schema_validity": 0.98, "groundedness": 0.92, "citation_accuracy": 0.96, "canonical_failures": 0},
    )

    (out_dir / "baseline_manifest.json").write_text(json.dumps(baseline, indent=2), encoding="utf-8")

    print("=== Run manifests ===")
    for m in [baseline, candidate_bad, candidate_good]:
        print(f"{m['run_id']} hash={m['config_hash']} metrics={m['metrics']}")

    for c in [candidate_bad, candidate_good]:
        ok, reasons = regression_gate(baseline, c)
        print(f"\n{c['name']}: accept={ok}, reasons={reasons or ['all gates passed']}")

    assert baseline["run_id"] != candidate_good["run_id"]
    assert regression_gate(baseline, candidate_bad)[0] is False
    assert regression_gate(baseline, candidate_good)[0] is True
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
