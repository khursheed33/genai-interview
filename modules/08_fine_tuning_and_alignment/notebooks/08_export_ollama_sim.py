"""Module 8 Notebook 08: Simulate export/fuse/GGUF/Ollama packaging (offline).

No external tools are called. This script writes local artifact files only.

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/08_export_ollama_sim.py
"""

from __future__ import annotations

import json
from pathlib import Path


def build_modelfile(gguf_path: str, system_prompt: str, temperature: float = 0.2) -> str:
    """Create an Ollama Modelfile string."""
    return f"""# Ollama Modelfile (generated offline)
FROM ./{gguf_path}
PARAMETER temperature {temperature}
PARAMETER top_p 0.9
SYSTEM \"\"\"{system_prompt}\"\"\"
"""


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "outputs" / "export_bundle"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Simulated inputs from a fine-tuning run.
    base_model = "example-3b-instruct-4bit"
    adapter_path = "adapters/"
    fused_name = "support-bot-fused-f16"
    gguf_name = "support-bot-q4_k_m.gguf"

    print("=== Export workflow (simulation) ===")
    print("1) Fuse adapter into base model (reference command):")
    print("   python -m mlx_lm.fuse --model <base_model> --adapter-path adapters --save-path fused_model")
    print("2) Convert fused model to GGUF (reference command):")
    print("   python convert_hf_to_gguf.py fused_model --outfile model-f16.gguf")
    print("3) Quantize GGUF (reference command):")
    print("   ./llama-quantize model-f16.gguf support-bot-q4_k_m.gguf Q4_K_M")
    print("4) Create Ollama model (reference command):")
    print("   ollama create support-bot -f Modelfile")

    # Create fake GGUF file (small bytes with header for demo only).
    gguf_path = out_dir / gguf_name
    gguf_path.write_bytes(b"GGUF" + b"\x00" * 64 + b"SIMULATED_MODEL")

    # Write Modelfile.
    system_prompt = "You are a support ticket classifier. Reply with JSON only."
    modelfile = build_modelfile(gguf_name, system_prompt=system_prompt, temperature=0.2)
    (out_dir / "Modelfile").write_text(modelfile, encoding="utf-8")

    # Write manifest for reproducibility.
    manifest = {
        "artifact_type": "local-llm-export-simulation",
        "base_model": base_model,
        "adapter_path": adapter_path,
        "fused_model_name": fused_name,
        "gguf_file": gguf_name,
        "quantization": "Q4_K_M (simulated)",
        "chat_template_note": "Keep training and serving templates consistent.",
        "files": ["Modelfile", gguf_name, "manifest.json"],
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print("\nWrote export bundle:")
    for p in sorted(out_dir.iterdir()):
        print("-", p.name, f"({p.stat().st_size} bytes)")

    print("\nModelfile preview:")
    print(modelfile)

    # Sanity checks.
    assert gguf_path.exists() and gguf_path.stat().st_size > 4
    assert "FROM ./support-bot-q4_k_m.gguf" in modelfile
    assert (out_dir / "manifest.json").exists()
    print("All checks passed.")


if __name__ == "__main__":
    main()
