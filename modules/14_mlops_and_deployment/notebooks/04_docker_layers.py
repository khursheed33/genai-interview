"""Module 14 Notebook 04: Docker layers and runtime mapping (offline).

Run:
    python modules/14_mlops_and_deployment/notebooks/04_docker_layers.py
"""

from __future__ import annotations


def main() -> None:
    # Docker images are built from layers. A simple mental model:
    # - base: OS/runtime layer
    # - deps: libraries/dependencies
    # - app:  your application code
    # Total image size is the sum of layer sizes (simplified model).
    layers = [
        {"name": "base", "mb": 500},
        {"name": "deps", "mb": 300},
        {"name": "app", "mb": 20},
    ]

    print("=== Image layers ===")
    total = 0
    for layer in layers:
        # Accumulate total so the learner sees how it grows.
        total += layer["mb"]
        print(f"  {layer['name']:>4}: {layer['mb']} MB (running total: {total} MB)")
    print(f"total image size: {total} MB")

    # Port mapping: host_port:container_port means traffic to host:8000
    # is forwarded to the app listening on container:8000.
    port_map = {"host": 8000, "container": 8000}
    print("\n=== Runtime mapping ===")
    print(f"port map: host {port_map['host']} -> container {port_map['container']}")

    # Volume size is a simple stand-in for persistent storage attached to a
    # container (e.g., model files, logs, or a local database).
    volume_gb = 2
    print(f"volume: {volume_gb} GB")

    # Self-checks.
    assert total == 820
    assert port_map["host"] == 8000
    assert volume_gb == 2

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
