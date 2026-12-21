#!/usr/bin/env bash
# Setup script for the AI/ML learning roadmap (macOS, Apple Silicon)
# Usage: bash env/setup.sh

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_DIR="$ROOT_DIR/.venv"
PYTHON_BIN="${PYTHON_BIN:-python3.12}"

echo "=== AI/ML Roadmap Setup ==="
echo "Root: $ROOT_DIR"
echo "Python: $PYTHON_BIN"
echo

# Check python
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "ERROR: $PYTHON_BIN not found."
  echo "Install Python 3.12 (e.g., brew install python@3.12) or set PYTHON_BIN."
  exit 1
fi

"$PYTHON_BIN" --version

# Create venv
if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment at $VENV_DIR ..."
  "$PYTHON_BIN" -m venv "$VENV_DIR"
else
  echo "Virtual environment already exists at $VENV_DIR"
fi

# Activate
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "Upgrading pip..."
python -m pip install --upgrade pip setuptools wheel

echo "Installing requirements (this may take a few minutes)..."
pip install -r "$ROOT_DIR/env/requirements.txt"

echo
echo "=== Setup complete ==="
echo "Activate with: source .venv/bin/activate"
echo "Then verify with: python env/verify.py"
