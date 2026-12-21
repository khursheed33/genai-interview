"""Module 14 Notebook 06: CI checks and exit codes (offline).

Run:
    python modules/14_mlops_and_deployment/notebooks/06_ci_checks.py
"""

from __future__ import annotations


def main() -> None:
    # Continuous Integration (CI) runs automated checks on every change.
    # Each check reports True (pass) or False (fail).
    checks = {
        "lint": True,    # code style/static checks passed
        "unit": True,    # unit tests passed
        "schema": False, # schema/contract check failed
    }

    print("=== CI checks ===")
    for name, ok in checks.items():
        status = "PASS" if ok else "FAIL"
        print(f"  {name:>6}: {status}")

    # Count how many checks passed.
    passed = sum(1 for ok in checks.values() if ok)
    total = len(checks)
    print(f"\npassed: {passed}/{total}")

    # CI systems use process exit codes:
    # - exit code 0 means success (all checks passed)
    # - non-zero means failure (something needs attention)
    exit_code = 0 if all(checks.values()) else 1
    print(f"exit_code: {exit_code}  (0=success, 1=failure)")

    # Show which checks failed so a developer knows what to fix.
    failed = [name for name, ok in checks.items() if not ok]
    print(f"failed checks: {failed}")

    # Self-checks.
    assert passed == 2
    assert exit_code == 1

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
