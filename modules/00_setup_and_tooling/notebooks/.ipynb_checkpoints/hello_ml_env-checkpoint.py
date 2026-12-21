"""Small sanity script: runs as a normal Python program."""

# Import standard library module for timing
import time

# Import NumPy for a tiny numeric check
import numpy as np


def main() -> None:
    # Record start time
    start = time.time()

    # Create a small array and compute mean
    arr = np.array([1, 2, 3, 4, 5], dtype=float)
    mean_value = float(arr.mean())

    # Print result
    print("Array:", arr)
    print("Mean:", mean_value)
    print(f"Elapsed: {time.time() - start:.4f}s")


# This makes the file runnable both as script and importable as module.
if __name__ == "__main__":
    main()
