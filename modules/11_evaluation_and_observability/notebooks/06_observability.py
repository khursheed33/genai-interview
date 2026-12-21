"""Module 11 Notebook 06: Logs, traces, cost, and latency (offline).

Run:
    python modules/11_evaluation_and_observability/notebooks/06_observability.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path


def percentile(values: list[float], p: float) -> float:
    """Simple nearest-rank percentile."""
    if not values:
        raise ValueError("empty values")
    s = sorted(values)
    idx = max(0, min(len(s) - 1, int(round((p / 100) * len(s))) - 1))
    return s[idx]


def token_cost(input_tokens: int, output_tokens: int, price_per_1k: float = 0.002) -> float:
    return ((input_tokens + output_tokens) / 1000.0) * price_per_1k


def redact(text: str) -> str:
    """Basic demo redaction: emails and API-key-like tokens."""
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", text)
    text = re.sub(r"sk-[A-Za-z0-9]{8,}", "[API_KEY]", text)
    return text


def main() -> None:
    logs = [
        {
            "request_id": "req-1",
            "spans": [{"name": "retrieve", "ms": 120}, {"name": "embed", "ms": 80}, {"name": "llm", "ms": 1400}],
            "input_tokens": 900,
            "output_tokens": 120,
        },
        {
            "request_id": "req-2",
            "spans": [{"name": "retrieve", "ms": 150}, {"name": "embed", "ms": 90}, {"name": "llm", "ms": 1100}],
            "input_tokens": 700,
            "output_tokens": 90,
        },
    ]

    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(exist_ok=True)
    log_path = out_dir / "trace_demo.jsonl"
    with log_path.open("w", encoding="utf-8") as f:
        for entry in logs:
            f.write(json.dumps(entry) + "\n")

    latencies = []
    print("=== Trace summary ===")
    for entry in logs:
        total = sum(s["ms"] for s in entry["spans"])
        latencies.append(total)
        cost = token_cost(entry["input_tokens"], entry["output_tokens"])
        print(f"{entry['request_id']}: total={total}ms tokens={entry['input_tokens']}+{entry['output_tokens']} cost=${cost:.5f}")

    p95 = percentile(latencies, 95)
    print(f"\np95 latency: {p95:.0f}ms")
    print(f"wrote logs: {log_path}")

    secret = "Contact me at alice@example.com with key sk-abc123456789"
    print("\n=== Redaction ===")
    print("before:", secret)
    print("after: ", redact(secret))

    assert p95 >= max(latencies)
    assert "[EMAIL]" in redact(secret) and "[API_KEY]" in redact(secret)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
