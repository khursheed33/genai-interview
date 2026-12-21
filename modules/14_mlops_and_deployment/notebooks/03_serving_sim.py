"""Module 14 Notebook 03: Serving simulation (offline).

Run:
    python modules/14_mlops_and_deployment/notebooks/03_serving_sim.py
"""

from __future__ import annotations

import math


def route(request: dict) -> dict:
    """A tiny fake HTTP handler.

    A real service would validate with a schema library and call a model.
    Here we just check required keys and return a fixed, predictable response.
    """
    # Require both fields to be present; missing fields mean a bad request.
    if "text" not in request or "max_tokens" not in request:
        return {"error": "bad request"}

    # Simulate a successful model response.
    return {"text": "hi", "tokens": 2, "latency_ms": 42}


def p95(values: list[int]) -> int:
    """Compute the p95 latency using the nearest-rank method.

    nearest-rank: rank = ceil(percentile/100 * N), using 1-based rank.
    This is easy to compute by hand and deterministic for small samples.
    """
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    # 0.95 * N gives the rank position; ceil rounds up to the nearest rank.
    rank = math.ceil(0.95 * len(ordered))
    # Convert 1-based rank to 0-based Python index.
    index = rank - 1
    return ordered[index]


def main() -> None:
    # 1) Simulate a valid request/response.
    valid_request = {"text": "hello", "max_tokens": 16}
    valid_response = route(valid_request)
    print("=== Valid request ===")
    print(f"request:  {valid_request}")
    print(f"response: {valid_response}")

    # 2) Simulate an invalid request (missing required key).
    invalid_request = {"text": "hello"}  # max_tokens is missing
    invalid_response = route(invalid_request)
    print("\n=== Invalid request ===")
    print(f"request:  {invalid_request}")
    print(f"response: {invalid_response}")

    # 3) Latency monitoring: p95 tells us what "most" requests experience.
    # For [10,20,30,40,100], N=5, rank=ceil(0.95*5)=ceil(4.75)=5 -> value 100.
    latencies = [10, 20, 30, 40, 100]
    p95_value = p95(latencies)
    print("\n=== Latency summary ===")
    print(f"latencies (ms): {latencies}")
    print(f"p95 (nearest-rank, ceil(0.95*n)): {p95_value} ms")

    # Self-checks.
    assert valid_response["tokens"] == 2
    assert p95([10, 20, 30, 40, 100]) == 100
    assert invalid_response == {"error": "bad request"}

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
