"""Lesson 9: Model family selection helper (conceptual, no downloads).

Run:
  python modules/06_transformers_and_llms/notebooks/09_model_family_table.py

This script prints a small, practical guidance table for a 24 GB Mac.
It is NOT a benchmark and model availability changes over time.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ModelOption:
    family: str
    size: str
    variant: str
    quantization: str
    typical_mac_fit_24gb: str
    good_for: str
    notes: str


def main() -> None:
    # Conceptual guidance only (not benchmark claims). Verify current model cards before use.
    options = [
        ModelOption("Llama (Meta)", "3B-8B", "Instruct", "4-bit (GGUF/MLX)", "Usually good",
                    "General chat, coding help, local assistants",
                    "Good default starting point; choose size based on latency vs quality."),
        ModelOption("Qwen (Alibaba)", "3B-7B", "Instruct", "4-bit", "Usually good",
                    "General chat, multilingual, coding variants available",
                    "Strong small-model options; check license/model card for specific variant."),
        ModelOption("Gemma (Google)", "2B-9B", "Instruct", "4-bit", "2B-9B often workable (context dependent)",
                    "General assistant, instruction following",
                    "Larger 9B may need tighter memory/context settings on 24 GB."),
        ModelOption("Phi (Microsoft)", "3B-4B", "Instruct/Mini", "4-bit", "Usually very comfortable",
                    "Fast local experiments, coding/reasoning practice",
                    "Smaller footprint; useful when speed matters more than max quality."),
        ModelOption("Mistral (Mistral AI)", "7B", "Instruct", "4-bit", "Usually good",
                    "General chat and coding assistants",
                    "Popular 7B class; verify exact version and prompt format."),
        ModelOption("Any family", "13B", "Instruct", "4-bit", "Sometimes tight",
                    "Higher quality than 7B when it fits comfortably",
                    "May feel slow or memory-tight on 24 GB with long context."),
        ModelOption("Any family", "7B", "Base", "4-bit", "Usually good",
                    "Completion/fine-tuning starting point",
                    "Not ideal for chat assistants without instruction tuning."),
    ]

    print("=== Conceptual local-model guidance (24 GB Apple Silicon Mac) ===")
    print("NOTE: Guidance only, not benchmark claims. Check current model cards/benchmarks.\n")
    header = f"{'Family':<18} {'Size':<8} {'Variant':<14} {'Quant':<16} {'24GB fit':<26} {'Good for'}"
    print(header)
    print("-" * len(header))
    for o in options:
        print(f"{o.family:<18} {o.size:<8} {o.variant:<14} {o.quantization:<16} {o.typical_mac_fit_24gb:<26} {o.good_for}")

    print("\n=== Quick decision rules ===")
    rules = [
        "Start with a 3B-8B 4-bit INSTRUCT model for chat/assistant tasks.",
        "Prefer smaller model + enough context over a bigger model that barely fits.",
        "Use BASE models mainly for fine-tuning or raw completion experiments.",
        "If outputs are poor, try a better family/variant before jumping to larger size.",
        "Always test on your own prompts (latency, memory, answer quality).",
    ]
    for i, r in enumerate(rules, start=1):
        print(f"{i}. {r}")


if __name__ == "__main__":
    main()
