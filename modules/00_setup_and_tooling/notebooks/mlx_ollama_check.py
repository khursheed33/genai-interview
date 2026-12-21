"""Check MLX/MLX-LM and Ollama availability (safe to run partially)."""

import shutil
import subprocess
import sys


def check_ollama() -> None:
    # Check if ollama CLI exists
    path = shutil.which("ollama")
    print("ollama path:", path)
    if not path:
        print("Ollama not found. Install from https://ollama.com")
        return

    # Print version
    proc = subprocess.run(["ollama", "--version"], capture_output=True, text=True, check=False)
    print("ollama version:", (proc.stdout or proc.stderr).strip())


def check_mlx() -> None:
    # MLX is Apple-Silicon specific
    try:
        import mlx.core as mx

        print("mlx version:", mx.__version__)
        # Tiny operation to confirm it works
        a = mx.array([1.0, 2.0, 3.0])
        print("mlx sum:", float(mx.sum(a).item()))
    except Exception as e:  # noqa: BLE001
        print("MLX check skipped/failed:", e)


def check_mlx_lm() -> None:
    try:
        import mlx_lm

        version = getattr(mlx_lm, "__version__", "unknown")
        print("mlx-lm version:", version)
        print("mlx-lm import: OK")
        # We do not load a model here to keep this check fast/light.
    except Exception as e:  # noqa: BLE001
        print("mlx-lm check skipped/failed:", e)


if __name__ == "__main__":
    print("Python:", sys.version)
    check_ollama()
    check_mlx()
    check_mlx_lm()
