# Lesson 05 — Batching, Caching, Monitoring

## Why it matters

A model service can be correct but still too slow, too expensive, or silently broken. Batching improves efficiency, caching avoids repeated work, and monitoring tells you whether the service is healthy. These basics help you operate the kind of API service introduced earlier.

## Prerequisites

- [Lesson 03: Model Serving with FastAPI](03_model_serving_fastapi.md)
- [Module 11: Evaluation and Observability](../../11_evaluation_and_observability/README.md)
- [Module 12: Safety, Guardrails & Responsible AI](../../12_safety_guardrails_and_responsible_ai/README.md)

## Key terms

- **Batch**: A group of requests processed together in one run.
- **Batch size**: The number of requests in one batch.
- **Throughput**: The amount of work completed per unit of time, often measured as requests per second.
- **Latency**: The time it takes to handle one request from start to finish.
- **p95 latency**: The latency value at or below which 95% of requests finish; it shows slow-case behavior better than an average.
- **Cache**: A fast storage layer that keeps recent results so repeated requests can be answered without recomputing.
- **Cache hit rate**: The fraction of requests served from the cache, computed as cache hits divided by total lookups.
- **TTL (time to live)**: The maximum time a cached item is considered fresh before it should be refreshed or removed.
- **LRU (least recently used)**: A cache eviction policy that removes the item that has not been used for the longest time when space is needed.
- **Health check**: A simple check (often an endpoint) that reports whether a service is running and ready to handle work.
- **Log**: A recorded event or message produced by a system, useful for debugging and auditing.
- **Alert**: A notification triggered when a metric or condition crosses a threshold that needs attention.
- **Metric**: A numeric measurement tracked over time, such as latency, throughput, or error count.

## Intuition

Imagine a coffee shop:
- **Batching** is making 4 drinks in one machine cycle instead of one at a time.
- **Caching** is remembering a frequent order so you do not redo the whole process.
- **Monitoring** is watching the order timer, queue length, and machine status.

For ML services, batching can raise throughput, but larger batches may increase latency for each request. A cache helps when many requests repeat, but stale cached answers can be wrong after the underlying data or model behavior changes. Monitoring catches problems that tests miss, such as sudden slowdowns.

## Formal explanation

If you have $N$ requests and batch size $b$, the number of batches is:

$$
\text{batches} = \left\lceil \frac{N}{b} \right\rceil
$$

Throughput over a time window $t$ seconds is:

$$
\text{throughput} = \frac{N}{t}
$$

Cache hit rate is:

$$
\text{hit rate} = \frac{\text{cache hits}}{\text{total lookups}}
$$

For latency values, the **p95 latency** is the 95th-percentile value. It highlights tail delay. A service can have a good average latency but poor p95 latency if a few requests are very slow.

A simple monitoring setup tracks metrics (numbers), writes logs (event details), and raises alerts (action signals). A health check gives a fast "is the service alive/ready?" signal.

## Worked example

### 1) Batching
You receive 20 requests and use batch size 4:

$$
\text{batches} = \frac{20}{4} = 5
$$

So the system processes 5 batches.

### 2) Throughput
Those 20 requests finish in 2 seconds:

$$
\text{throughput} = \frac{20}{2} = 10\ \text{requests/second}
$$

### 3) Cache hit rate
Out of 10 lookups, 6 are cache hits:

$$
\text{hit rate} = \frac{6}{10} = 0.6
$$

That means 60% of lookups were served from the cache.

### 4) p95 latency
Observed latencies in milliseconds: `[10, 20, 30, 40, 100]`.

Sorted values are the same: `[10, 20, 30, 40, 100]`. The 95th percentile (p95) is 100 ms in this small sample. Even though most requests are 10-40 ms, the tail reaches 100 ms.

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/05_batch_cache_monitor.py`

```python
from collections import OrderedDict

# --- Batching ---
def make_batches(num_requests, batch_size):
    """Split request IDs into fixed-size batches."""
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")
    request_ids = list(range(1, num_requests + 1))
    return [request_ids[i:i + batch_size] for i in range(0, len(request_ids), batch_size)]


batches = make_batches(num_requests=20, batch_size=4)
assert len(batches) == 5
assert sum(len(batch) for batch in batches) == 20
print(f"Batches (count={len(batches)}): {batches}")

# --- Throughput ---
num_requests = 20
seconds = 2
throughput_rps = num_requests / seconds  # requests per second
assert throughput_rps == 10.0
print(f"Throughput: {throughput_rps} requests/second")

# --- Tiny LRU cache ---
class TinyLRUCache:
    """A minimal LRU cache using OrderedDict (standard library)."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.store = OrderedDict()
        self.hits = 0
        self.lookups = 0

    def get(self, key):
        """Return cached value or None. Updates hit/miss stats and recency."""
        self.lookups += 1
        if key in self.store:
            self.hits += 1
            self.store.move_to_end(key)  # mark as most recently used
            return self.store[key]
        return None

    def put(self, key, value):
        """Insert/update a value and evict least recently used item if full."""
        if key in self.store:
            self.store.move_to_end(key)
        self.store[key] = value
        if len(self.store) > self.capacity:
            evicted_key, _ = self.store.popitem(last=False)  # LRU eviction
            print(f"Evicted LRU key: {evicted_key}")

    @property
    def hit_rate(self):
        return (self.hits / self.lookups) if self.lookups else 0.0


cache = TinyLRUCache(capacity=2)

# Simulate 10 lookups with repeated keys.
# Pattern: miss, miss, hit, hit, miss, hit, hit, hit, miss, hit -> 6 hits / 10 lookups = 0.6
access_sequence = ["A", "B", "A", "B", "C", "B", "C", "B", "A", "B"]
for key in access_sequence:
    value = cache.get(key)
    if value is None:
        # Simulate computing a result (for example, model output) and caching it.
        cache.put(key, f"value-for-{key}")

print(f"Cache lookups: {cache.lookups}")
print(f"Cache hits: {cache.hits}")
print(f"Cache hit rate: {cache.hit_rate}")
assert cache.hits == 6
assert cache.lookups == 10
assert abs(cache.hit_rate - 0.6) < 1e-9

# --- p95 latency (simple percentile for a small list) ---
latencies_ms = [10, 20, 30, 40, 100]
sorted_latencies = sorted(latencies_ms)

# For this small example, use the 95th percentile index via ceiling logic.
# index = ceil(0.95 * n) - 1  (0-based)
n = len(sorted_latencies)
p95_index = max(0, int(0.95 * n + 0.999999) - 1)  # ceil without importing math
p95_ms = sorted_latencies[min(p95_index, n - 1)]
print(f"Latencies (ms): {latencies_ms}")
print(f"p95 latency: {p95_ms} ms")
assert p95_ms == 100

print("All checks passed.")
```

## Common mistakes and pitfalls

- **Batches too large hurting latency**: Large batches can improve throughput but make individual requests wait longer. Track both throughput and p95 latency.
- **Stale cache beyond TTL**: A cache entry can become outdated if the source data or model changes. Use a TTL and invalidate entries when needed.
- **Monitoring only averages**: Averages hide tail problems. Monitor p95 latency, error rates, and health checks, not just the mean.
- **No health endpoint**: If the service cannot report its status, failures are harder to detect and automate around. Expose a simple health check and alert on failures.

## Practice

1. 🟢 Compute the number of batches for 20 requests with batch size 4, and compute throughput for 20 requests in 2 seconds.
2. 🟡 A cache gets 6 hits in 10 lookups. What is the hit rate? What does a TTL do when cached data becomes old?
3. 🔴 Your service shows average latency 30 ms but p95 latency 300 ms. What does this mean, and which two metrics/logs would you inspect first?

## Recap

- Batching groups work to improve throughput, but batch size affects latency.
- Caching reduces repeated computation; hit rate, TTL, and eviction policy (like LRU) determine how useful and fresh it is.
- Monitoring needs metrics, logs, alerts, and health checks, with attention to tail latency such as p95.

### Self-check questions

1. What is the difference between latency and throughput?
2. How do you compute cache hit rate?
3. Why can p95 latency be more informative than average latency?

## Further reading

- Google SRE Book, "Monitoring Distributed Systems": https://sre.google/sre-book/monitoring-distributed-systems/
- AWS Builders' Library, "Caching challenges and strategies": https://aws.amazon.com/builders-library/caching-challenges-and-strategies/
- Prometheus documentation, "Metric and label naming": https://prometheus.io/docs/practices/naming/
