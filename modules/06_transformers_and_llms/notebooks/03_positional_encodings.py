"""Lesson 4: Sinusoidal positional encodings and RoPE intuition.

Run:
  python modules/06_transformers_and_llms/notebooks/03_positional_encodings.py
"""

from __future__ import annotations

import math

import numpy as np


def sinusoidal(pos: int, d_model: int) -> np.ndarray:
    pe = np.zeros(d_model, dtype=np.float64)
    for i in range(0, d_model, 2):
        denom = 10000 ** (i / d_model)
        pe[i] = math.sin(pos / denom)
        pe[i + 1] = math.cos(pos / denom)
    return pe


def rotate_2d(vec: np.ndarray, angle_rad: float) -> np.ndarray:
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    R = np.array([[c, -s], [s, c]], dtype=np.float64)
    return R @ vec


def rope_relative_demo() -> None:
    # Tiny 2D RoPE-style demo showing relative-position effect.
    q = np.array([1.0, 0.0])
    k = np.array([1.0, 0.0])
    base_angle = math.pi / 8  # per-position step

    print("\n=== RoPE-style 2D relative-position demo ===")
    print("base angle (radians):", base_angle)
    for p in [0, 1, 2, 3]:
        q_rot = rotate_2d(q, p * base_angle)
        # keep key at position 0 for a simple comparison
        k_rot = rotate_2d(k, 0 * base_angle)
        score = float(np.dot(q_rot, k_rot))
        print(f"q_pos={p} k_pos=0 dot={score:.4f} q_rot={q_rot}")

    print("\nRelative offset matters (q_pos-k_pos = 1 in both cases):")
    q1 = rotate_2d(q, 1 * base_angle)
    k0 = rotate_2d(k, 0 * base_angle)
    q3 = rotate_2d(q, 3 * base_angle)
    k2 = rotate_2d(k, 2 * base_angle)
    print("pos1 vs pos0 dot:", float(np.dot(q1, k0)))
    print("pos3 vs pos2 dot:", float(np.dot(q3, k2)))


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)

    print("=== Sinusoidal positional encoding ===")
    for pos in range(4):
        pe = sinusoidal(pos, d_model=4)
        print(f"pos={pos} -> {pe}")

    v = np.array([1.0, 0.0])
    rotated = rotate_2d(v, math.pi / 4)
    print("\n=== 2D rotation example ===")
    print("original:", v, "norm:", np.linalg.norm(v))
    print("rotated 45deg:", rotated, "norm:", np.linalg.norm(rotated))

    rope_relative_demo()
