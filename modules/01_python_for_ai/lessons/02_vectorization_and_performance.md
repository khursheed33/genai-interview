# Lesson 02 — Vectorization & Performance

## Why it matters

ML workloads process large arrays. Python loops are flexible but slow for numeric math. Vectorization lets NumPy (or PyTorch) execute optimized low-level code, making experiments faster and enabling realistic datasets.

## Prerequisites

- [Lesson 01 — NumPy Fundamentals](01_numpy_fundamentals.md)

## Key terms

- **Vectorization**: Writing operations on whole arrays at once instead of looping element-by-element in Python.
- **Loop overhead**: Extra time Python spends managing loop iteration and object handling.
- **Broadcasting**: NumPy rule that expands compatible shapes for elementwise operations.
- **Elementwise operation**: An operation applied independently to each element (e.g., `x * 2`).
- **Profiling/Timing**: Measuring how long code takes to run.
- **Numerical stability**: How resistant a calculation is to floating-point rounding errors.
- **Floating-point number**: A computer representation of real numbers with limited precision (e.g., `float64`).

## Intuition

A Python loop is like handing one item at a time to a cashier. Vectorization is like rolling a whole cart to a scanner that processes items in bulk. Same result, much less overhead.

```text
Python loop:   [x1] -> op -> [x2] -> op -> [x3] -> op ...
Vectorized:    [x1, x2, x3, ...] -> op (optimized C/BLAS) -> result
```

## Formal explanation

### Why loops are slow in Python
Python is interpreted and dynamically typed. In a loop over numbers, Python repeatedly:
- checks types,
- dispatches operations,
- creates Python objects.

NumPy moves the loop into compiled C/Fortran code and operates on contiguous typed memory.

### Complexity vs constant factors
Both loop and vectorized versions may be $O(n)$, but vectorized code has much smaller constant factors because:
- less interpreter overhead,
- better memory locality,
- SIMD/optimized library routines.

### Numerical stability example
Computing softmax directly can overflow:
$$
\text{softmax}(z_i)=\frac{e^{z_i}}{\sum_j e^{z_j}}
$$
If $z_i$ is large (e.g., 1000), $e^{1000}$ overflows. Stable form:
$$
\text{softmax}(z_i)=\frac{e^{z_i-\max(z)}}{\sum_j e^{z_j-\max(z)}}
$$
Same math, safer numerically.

## Worked example

Suppose `x = [1,2,3,4]`, want `y = 3*x + 1`.

**Loop (manual):**
- 3*1+1=4
- 3*2+1=7
- 3*3+1=10
- 3*4+1=13

Result `[4,7,10,13]`.

Vectorized thinking: apply formula to whole array at once. Also easier to read and less error-prone.

Timing intuition: for 4 elements, no difference. For 1,000,000 elements, Python-level loops become noticeable.

## Code example

Run: `python modules/01_python_for_ai/notebooks/02_vectorization.py`

```python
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
n = 1_000_00  # 100k for quick demo; increase to 1_000_000 if you want
x = np.random.rand(n)

# Python loop
def loop_version():
    out = np.empty_like(x)
    for i in range(len(x)):
        out[i] = 3 * x[i] + 1
    return out

# Vectorized
def vec_version():
    return 3 * x + 1

loop_t = time_it(loop_version, runs=3)
vec_t = time_it(vec_version, runs=10)
print(f"n={n}")
print(f"loop:       {loop_t:.6f}s")
print(f"vectorized: {vec_t:.6f}s")
print(f"speedup:    {loop_t/vec_t:.1f}x")

# 2) Numerical stability: softmax
def softmax_unstable(z):
    ez = np.exp(z)                 # can overflow for large z
    return ez / ez.sum()

def softmax_stable(z):
    z_shift = z - np.max(z)        # subtract max for stability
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
print("matmul shape:", C.shape, "time:", f"{time.perf_counter()-start:.4f}s")
```

## Common mistakes and pitfalls

- **Premature micro-optimization**: first write clear code, then measure. But avoid obvious Python loops over big numeric arrays.
- **Using `np.vectorize` as magic speedup**: it improves syntax, not real performance much.
- **Ignoring dtypes**: `float32` uses less memory than `float64`; sometimes enough for ML.
- **Overflow/underflow**: exponentials/logs can break; use stable formulas.
- **Timing once**: one run is noisy. Use multiple runs or `timeit`.

## Practice

See [exercises/01_exercises.md](../exercises/01_exercises.md) — Lesson 2.

- 🟢 Replace a loop that squares numbers with a vectorized NumPy expression.
- 🟡 Implement stable softmax and test on `[1000, 1001, 1002]`.
- 🔴 Time loop vs vectorized dot product for increasing `n` and plot/record the trend.

## Recap

- Vectorization removes Python-loop overhead and uses optimized native code.
- Same Big-O does not mean same speed in practice.
- Numerical stability matters (e.g., stable softmax).
- Measure performance before and after changes.

### Self-check questions

1. Why can a vectorized $O(n)$ operation be faster than a loop $O(n)$ operation?
2. What does subtracting `max(z)` do in softmax?
3. Why is a single timing measurement unreliable?

## Further reading

- NumPy ufuncs: https://numpy.org/doc/stable/reference/ufuncs.html
- "What Every Computer Scientist Should Know About Floating-Point Arithmetic": https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html
- PyTorch performance notes (concepts transfer): https://pytorch.org/docs/stable/notes/cpu_threading_torchscript_inference.html
