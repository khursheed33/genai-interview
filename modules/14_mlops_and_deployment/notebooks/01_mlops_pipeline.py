"""Module 14 Notebook 01: Tiny MLOps pipeline pieces (offline).

Run:
    python modules/14_mlops_and_deployment/notebooks/01_mlops_pipeline.py
"""

from __future__ import annotations

import hashlib


def version_ge(a: str, b: str) -> bool:
    """Compare semantic-like version strings as integer tuples.

    This avoids the common bug where string comparison treats "1.10.0" as
    smaller than "1.2.3" because "1" comes before "2" at a character position.
    """
    return tuple(map(int, a.split("."))) >= tuple(map(int, b.split(".")))


def main() -> None:
    # 1) Data versioning idea: hash the exact data bytes to get a stable ID.
    # If the data changes, the digest changes, so you can trace which data
    # produced which model.
    data_bytes = b"a,b\n1,2\n"
    digest = hashlib.sha256(data_bytes).hexdigest()[:12]
    print("=== Data version ===")
    print(f"data bytes: {data_bytes!r}")
    print(f"sha256 digest (first 12 chars): {digest}")

    # 2) Version comparison: string vs numeric-tuple comparison.
    # String comparison is lexicographic (character by character).
    v_new = "1.10.0"
    v_old = "1.2.3"
    string_cmp = v_new >= v_old  # WRONG for versions
    tuple_cmp = version_ge(v_new, v_old)  # CORRECT for versions
    print("\n=== Version comparison ===")
    print(f"{v_new!r} >= {v_old!r} as strings: {string_cmp}  (lexicographic, misleading)")
    print(f"version_ge({v_new!r}, {v_old!r}): {tuple_cmp}  (numeric tuple, correct)")

    # 3) Container/image layer sizes (a mental model for Docker images).
    # Each layer adds size; total image size is the sum of its layers.
    artifact_sizes = {"base": 500, "deps": 300, "app": 20}
    total = sum(artifact_sizes.values())
    print("\n=== Artifact layers (MB) ===")
    for name, mb in artifact_sizes.items():
        print(f"  {name:>4}: {mb} MB")
    print(f"  total: {total} MB")

    # Checks: small, explicit assertions so the script is self-verifying.
    assert len(digest) == 12
    assert version_ge("1.10.0", "1.2.3") is True
    assert total == 820

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
