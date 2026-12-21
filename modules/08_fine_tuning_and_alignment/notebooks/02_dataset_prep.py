"""Module 8 Notebook 02: Instruction dataset preparation (offline).

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/02_dataset_prep.py
"""

from __future__ import annotations

import json
from pathlib import Path


def is_valid_record(record: dict) -> bool:
    """Validate a minimal chat-style SFT record."""
    messages = record.get("messages")
    if not isinstance(messages, list) or len(messages) < 2:
        return False
    roles = [m.get("role") for m in messages if isinstance(m, dict)]
    contents = [m.get("content", "") for m in messages if isinstance(m, dict)]
    if not all(role in {"system", "user", "assistant"} for role in roles):
        return False
    if "user" not in roles or "assistant" not in roles:
        return False
    if any(not isinstance(c, str) or not c.strip() for c in contents):
        return False
    return True


def normalize_text(text: str) -> str:
    """Simple whitespace normalization for demo purposes."""
    return " ".join(text.strip().split())


def normalize_record(record: dict) -> dict:
    return {
        "messages": [
            {"role": m["role"], "content": normalize_text(m["content"])}
            for m in record["messages"]
        ]
    }


def dedupe(records: list[dict]) -> list[dict]:
    """Remove exact duplicates based on normalized JSON content."""
    seen: set[str] = set()
    unique: list[dict] = []
    for rec in records:
        key = json.dumps(rec, ensure_ascii=False, sort_keys=True)
        if key in seen:
            continue
        seen.add(key)
        unique.append(rec)
    return unique


def train_val_split(records: list[dict], val_ratio: float = 0.25) -> tuple[list[dict], list[dict]]:
    """Deterministic split (no shuffle) for reproducible teaching example."""
    if not 0 < val_ratio < 1:
        raise ValueError("val_ratio must be between 0 and 1")
    n_val = max(1, int(round(len(records) * val_ratio)))
    # Keep split simple and explicit.
    val = records[:n_val]
    train = records[n_val:]
    if not train:  # ensure both sides non-empty for tiny demos
        train, val = val[:1], val[1:]
    return train, val


def main() -> None:
    raw_records = [
        {
            "messages": [
                {"role": "system", "content": "Classify support tickets."},
                {"role": "user", "content": "  My   card was charged twice. "},
                {"role": "assistant", "content": '{"category":"billing"}'},
            ]
        },
        {  # exact duplicate after normalization
            "messages": [
                {"role": "system", "content": "Classify support tickets."},
                {"role": "user", "content": "My card was charged twice."},
                {"role": "assistant", "content": '{"category":"billing"}'},
            ]
        },
        {  # invalid (empty user)
            "messages": [
                {"role": "system", "content": "Classify support tickets."},
                {"role": "user", "content": "   "},
                {"role": "assistant", "content": '{"category":"bug"}'},
            ]
        },
        {
            "messages": [
                {"role": "system", "content": "Classify support tickets."},
                {"role": "user", "content": "The app crashes on login."},
                {"role": "assistant", "content": '{"category":"bug"}'},
            ]
        },
        {
            "messages": [
                {"role": "system", "content": "Classify support tickets."},
                {"role": "user", "content": "I need an invoice for March."},
                {"role": "assistant", "content": '{"category":"billing"}'},
            ]
        },
    ]

    print("=== Raw records ===")
    print(f"count: {len(raw_records)}")

    valid = [normalize_record(r) for r in raw_records if is_valid_record(r)]
    unique = dedupe(valid)
    train, val = train_val_split(unique, val_ratio=0.34)

    print("\n=== After cleaning ===")
    print(f"valid: {len(valid)}")
    print(f"unique: {len(unique)}")
    print(f"train: {len(train)}")
    print(f"val:   {len(val)}")

    # Leakage check: no exact record appears in both splits.
    train_keys = {json.dumps(r, sort_keys=True) for r in train}
    val_keys = {json.dumps(r, sort_keys=True) for r in val}
    overlap = train_keys & val_keys
    print(f"train/val overlap count: {len(overlap)}")

    # Write a tiny local artifact to show the output format (offline, local dir).
    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "sft_dataset_preview.jsonl"
    with out_path.open("w", encoding="utf-8") as f:
        for rec in train + val:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"wrote: {out_path}")
    print("sample record:")
    print(json.dumps(train[0], ensure_ascii=False))

    assert len(valid) == 4
    assert len(unique) == 3
    assert len(overlap) == 0
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
