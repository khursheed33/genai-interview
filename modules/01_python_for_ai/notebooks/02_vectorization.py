"""Vectorization vs loops and numerical stability demo."""

import time

import numpy as np


def time_it(fn, runs=5):
    """Run fn multiple times and return best time (seconds)."""
    best = float("inf")
    for _ in range(runs):
        start = time.perf_counter()
        fn()
        best = min(best, time.perf_counter() - start)
    return best


# 1) Loop vs vectorized
n = 100_000  # 100k for quick demo; increase to 1_000_000 if you want
x = np.random.rand(n)


def loop_version():
    out = np.empty_like(x)
    for i in range(len(x)):
        out[i] = 3 * x[i] + 1
    return out


def vec_version():
    return 3 * x + 1


loop_t = time_it(loop_version, runs=3)
vec_t = time_it(vec_version, runs=10)
print(f"n={n}")
print(f"loop:       {loop_t:.6f}s")
print(f"vectorized: {vec_t:.6f}s")
print(f"speedup:    {loop_t / vec_t:.1f}x")


# 2) Numerical stability: softmax
def softmax_unstable(z):
    ez = np.exp(z)  # can overflow for large z
    return ez / ez.sum()


def softmax_stable(z):
    z_shift = z - np.max(z)  # subtract max for stability
    ez = np.exp(z_shift)
    return ez / ez.sum()


z = np.array([1.0, 2.0, 3.0])
print("softmax stable [1,2,3]:", softmax_stable(z))

z_big = np.array([1000.0, 1001.0, 1002.0])
# unstable would overflow; stable works
print("softmax stable [1000,1001,1002]:", softmax_stable(z_big))

# 3) Use built-ins / matrix ops instead of Python loops
A = np.random.rand(200, 200)
B = np.random.rand(200, 200)
start = time.perf_counter()
C = A @ B  # optimized matrix multiply
print("matmul shape:", C.shape, "time:", f"{time.perf_counter() - start:.4f}s")
