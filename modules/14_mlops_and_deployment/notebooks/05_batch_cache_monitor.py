"""Module 14 Notebook 05: Batching, caching, and monitoring (offline).

Run:
    python modules/14_mlops_and_deployment/notebooks/05_batch_cache_monitor.py
"""

from __future__ import annotations

import math
from collections import OrderedDict


def make_batches(n: int, size: int) -> list[list[int]]:
    """Split n items into fixed-size batches.

    Batching is common in ML serving and training to improve throughput.
    The last batch may be smaller if n is not divisible by size.
    """
    items = list(range(n))
    return [items[i : i + size] for i in range(0, n, size)]


def p95(values: list[int]) -> int:
    """Nearest-rank p95: rank = ceil(0.95 * N), 1-based."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    rank = math.ceil(0.95 * len(ordered))
    return ordered[rank - 1]


def lru_cache_demo(accesses: list[str], capacity: int) -> tuple[int, float]:
    """Simulate a tiny LRU cache and return (hits, hit_rate).

    OrderedDict keeps insertion/use order:
    - move_to_end(key) marks a key as most recently used.
    - popitem(last=False) evicts the least recently used key.
    """
    cache: OrderedDict[str, str] = OrderedDict()
    hits = 0

    print("\n=== LRU cache simulation ===")
    print(f"capacity={capacity}, access sequence={accesses}")
    for key in accesses:
        if key in cache:
            # Cache hit: reuse stored value and mark as recently used.
            hits += 1
            cache.move_to_end(key)
            result = "HIT"
        else:
            # Cache miss: insert value; evict LRU item if over capacity.
            result = "MISS"
            cache[key] = f"value:{key}"
            cache.move_to_end(key)
            if len(cache) > capacity:
                evicted_key, _ = cache.popitem(last=False)
                result = f"MISS (evicted {evicted_key})"
        print(f"  access {key!r}: {result:>16} | cache keys (LRU->MRU)={list(cache.keys())}")

    hit_rate = hits / len(accesses)
    return hits, hit_rate


def main() -> None:
    # 1) Batching: 20 requests grouped into batches of 4.
    batches = make_batches(n=20, size=4)
    print("=== Batching ===")
    print(f"total items: 20, batch size: 4, number of batches: {len(batches)}")
    for i, batch in enumerate(batches):
        print(f"  batch {i}: len={len(batch)} items={batch}")

    # 2) Throughput: how many requests processed per second.
    # 20 requests completed in 2 seconds -> 10 requests/sec.
    total_requests = 20
    seconds = 2
    throughput = total_requests / seconds
    print("\n=== Throughput ===")
    print(f"throughput = {total_requests} requests / {seconds} seconds = {throughput} req/s")

    # 3) Cache: reuse recent work to avoid recomputation.
    # Sequence A,B,A,B,C,B,C,B,A,B with capacity 2:
    # A MISS, B MISS, A HIT, B HIT, C MISS (evicts A), B HIT, C HIT,
    # B HIT, A MISS (evicts C), B HIT -> 6 hits / 10 lookups = 0.6.
    accesses = ["A", "B", "A", "B", "C", "B", "C", "B", "A", "B"]
    hits, hit_rate = lru_cache_demo(accesses=accesses, capacity=2)
    print(f"hits={hits}, hit_rate={hit_rate:.2f} ({hits}/{len(accesses)})")

    # 4) Monitoring: p95 latency summarizes tail latency.
    latencies = [10, 20, 30, 40, 100]
    p95_value = p95(latencies)
    print("\n=== Monitoring ===")
    print(f"latencies (ms): {latencies}")
    print(f"p95 latency (nearest-rank): {p95_value} ms")

    # Self-checks.
    assert len(batches) == 5
    assert all(len(b) <= 4 for b in batches)
    assert len(batches[-1]) == 4
    assert throughput == 10.0
    assert hits == 6
    assert abs(hit_rate - 0.6) < 1e-9
    assert p95_value == 100

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
