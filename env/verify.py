#!/usr/bin/env python3
"""
Environment verification script for the AI/ML learning roadmap.

Run:
    source .venv/bin/activate
    python env/verify.py

This script checks that required packages are installed and that key
capabilities (PyTorch MPS, basic ML stack) work on Apple Silicon.
"""

from __future__ import annotations

import importlib
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str
    required: bool = True


def check_python() -> CheckResult:
    v = sys.version_info
    ok = (v.major, v.minor) >= (3, 12)
    return CheckResult(
        "Python version >= 3.12",
        ok,
        f"{v.major}.{v.minor}.{v.micro} ({sys.executable})",
        required=True,
    )


def check_platform() -> CheckResult:
    is_mac_arm = sys.platform == "darwin" and platform.machine() in {"arm64", "aarch64"}
    detail = f"platform={sys.platform}, machine={platform.machine()}, mac={platform.mac_ver()[0]}"
    # Not strictly required (could run elsewhere) but roadmap targets Apple Silicon.
    return CheckResult("Apple Silicon macOS (target)", is_mac_arm, detail, required=False)


def check_import(module_name: str, package_label: str | None = None, required: bool = True) -> CheckResult:
    label = package_label or module_name
    try:
        mod = importlib.import_module(module_name)
        version = getattr(mod, "__version__", "unknown")
        return CheckResult(f"import {label}", True, f"version={version}", required=required)
    except Exception as e:  # noqa: BLE001
        return CheckResult(f"import {label}", False, f"{type(e).__name__}: {e}", required=required)


def check_torch_mps() -> CheckResult:
    try:
        import torch

        mps_built = torch.backends.mps.is_built()
        mps_available = torch.backends.mps.is_available()
        if not (mps_built and mps_available):
            return CheckResult(
                "PyTorch MPS available",
                False,
                f"torch={torch.__version__}, mps_built={mps_built}, mps_available={mps_available}",
                required=True,
            )
        # Small tensor op on MPS
        x = torch.tensor([[1.0, 2.0], [3.0, 4.0]], device="mps")
        y = (x @ x.T).sum().item()
        expected = 52.0  # x@x.T = [[5,11],[11,25]], whose entries sum to 52
        ok = abs(y - expected) < 1e-4
        return CheckResult(
            "PyTorch MPS tensor op",
            ok,
            f"torch={torch.__version__}, mps_available=True, result={y}",
            required=True,
        )
    except Exception as e:  # noqa: BLE001
        return CheckResult("PyTorch MPS available", False, f"{type(e).__name__}: {e}", required=True)


def check_numpy_basic() -> CheckResult:
    try:
        import numpy as np

        a = np.array([1.0, 2.0, 3.0])
        b = np.array([4.0, 5.0, 6.0])
        dot = float(np.dot(a, b))
        ok = abs(dot - 32.0) < 1e-6
        return CheckResult("NumPy basic op", ok, f"numpy={np.__version__}, dot={dot}", required=True)
    except Exception as e:  # noqa: BLE001
        return CheckResult("NumPy basic op", False, f"{type(e).__name__}: {e}", required=True)


def check_sklearn_basic() -> CheckResult:
    try:
        from sklearn.linear_model import LinearRegression
        import numpy as np

        X = np.array([[1], [2], [3], [4]], dtype=float)
        y = np.array([2, 4, 6, 8], dtype=float)
        model = LinearRegression().fit(X, y)
        pred = float(model.predict([[5]])[0])
        ok = abs(pred - 10.0) < 1e-3
        return CheckResult("scikit-learn basic fit/predict", ok, f"pred(5)={pred:.4f}", required=True)
    except Exception as e:  # noqa: BLE001
        return CheckResult("scikit-learn basic fit/predict", False, f"{type(e).__name__}: {e}", required=True)


def check_command(name: str, cmd: list[str], required: bool = False) -> CheckResult:
    path = shutil.which(cmd[0])
    if not path:
        return CheckResult(name, False, f"{cmd[0]} not found on PATH", required=required)
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=10, check=False)
        out = (proc.stdout or proc.stderr).strip().splitlines()
        first = out[0] if out else "(no output)"
        ok = proc.returncode == 0
        return CheckResult(name, ok, f"{path} | {first}", required=required)
    except Exception as e:  # noqa: BLE001
        return CheckResult(name, False, f"{type(e).__name__}: {e}", required=required)


def check_ollama_api() -> CheckResult:
    try:
        import urllib.request

        req = urllib.request.Request("http://localhost:11434/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=2) as resp:  # noqa: S310
            body = resp.read().decode("utf-8", errors="ignore")
        ok = resp.status == 200
        # Keep detail short
        snippet = body[:120].replace("\n", " ")
        return CheckResult("Ollama API reachable", ok, f"status={resp.status} body={snippet}", required=False)
    except Exception as e:  # noqa: BLE001
        return CheckResult("Ollama API reachable", False, f"{type(e).__name__}: {e} (start with `ollama serve`)", required=False)


def main() -> int:
    results: list[CheckResult] = []

    # Platform / python
    results.append(check_python())
    results.append(check_platform())

    # Core imports
    for mod, required in [
        ("numpy", True),
        ("pandas", True),
        ("matplotlib", True),
        ("sklearn", True),
        ("torch", True),
        ("transformers", True),
        ("datasets", True),
        ("mlx", True),
        ("mlx_lm", True),
        ("faiss", True),
        ("chromadb", True),
        ("fastapi", True),
        ("mlflow", True),
        ("psycopg", True),
        ("pgvector", True),
        ("sentence_transformers", True),
    ]:
        results.append(check_import(mod, required=required))

    # Functional checks
    results.append(check_numpy_basic())
    results.append(check_torch_mps())
    results.append(check_sklearn_basic())

    # External tools (not strictly required for all modules)
    results.append(check_command("git installed", ["git", "--version"], required=True))
    results.append(check_command("node installed", ["node", "--version"], required=False))
    results.append(check_command("docker installed", ["docker", "--version"], required=False))
    results.append(check_command("ollama installed", ["ollama", "--version"], required=False))
    results.append(check_command("psql installed", ["psql", "--version"], required=False))
    results.append(check_ollama_api())

    # Print report
    print("\n=== AI/ML Environment Verification ===\n")
    required_failures = 0
    optional_failures = 0
    for r in results:
        status = "PASS" if r.ok else "FAIL"
        req = "required" if r.required else "optional"
        print(f"[{status}] ({req}) {r.name}: {r.detail}")
        if not r.ok and r.required:
            required_failures += 1
        if not r.ok and not r.required:
            optional_failures += 1

    print("\n=== Summary ===")
    print(f"Required failures: {required_failures}")
    print(f"Optional failures: {optional_failures}")

    if required_failures == 0:
        print("\nALL REQUIRED CHECKS PASSED. You're ready to start Module 0.")
        print("Note: Optional failures are fine; you'll set those tools up when needed.")
        return 0

    print("\nSome required checks failed. See env/README.md for troubleshooting.")
    print("Common fixes:")
    print("  - Activate venv: source .venv/bin/activate")
    print("  - Install deps: pip install -r env/requirements.txt")
    print("  - For MPS issues: ensure official PyTorch is installed on macOS arm64")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
