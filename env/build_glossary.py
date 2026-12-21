#!/usr/bin/env python3
"""Build GLOSSARY.md from the Key terms sections of every lesson.

Run from the repository root:
    python env/build_glossary.py

The generated file is alphabetical, gives a one-line (or short) definition for
each term, and records the first lesson where the term was taught. Review the
output manually before treating it as final; this script captures explicit
key-term definitions, not every bold phrase used in prose.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE_NAMES = {
    "00": "Setup & Tooling",
    "01": "Python for AI",
    "02": "Math Foundations",
    "03": "Classical ML",
    "04": "Deep Learning Fundamentals",
    "05": "NLP Foundations",
    "06": "Transformers & LLMs",
    "07": "Working with LLMs Locally",
    "08": "Fine-Tuning & Alignment",
    "09": "RAG & Vector Search",
    "10": "Agents & Tool Use",
    "11": "Evaluation & Observability",
    "12": "Safety, Guardrails & Responsible AI",
    "13": "Generative AI Beyond Text",
    "14": "MLOps & Deployment",
    "15": "Capstone Projects",
}
BULLET_RE = re.compile(r"^\s*-\s+\*\*(.+?)\*\*\s*:\s*(.*)$")
HEADING_RE = re.compile(r"^#{1,6}\s")


def key_terms_section(text: str) -> str | None:
    match = re.search(r"^##\s+Key terms\s*$", text, re.MULTILINE | re.IGNORECASE)
    if not match:
        return None
    rest = text[match.end() :]
    next_heading = re.search(r"^##\s+", rest, re.MULTILINE)
    return rest[: next_heading.start()] if next_heading else rest


def parse_definitions(section: str) -> list[tuple[str, str]]:
    lines = section.splitlines()
    out: list[tuple[str, str]] = []
    i = 0
    while i < len(lines):
        m = BULLET_RE.match(lines[i])
        if not m:
            i += 1
            continue
        term, definition = m.group(1).strip(), m.group(2).strip()
        i += 1
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                break
            if BULLET_RE.match(line) or HEADING_RE.match(line):
                break
            definition += " " + line.strip()
            i += 1
        out.append((term, re.sub(r"\s+", " ", definition).strip().rstrip(".") + "."))
    return out


def main() -> int:
    entries: dict[str, tuple[str, str, str]] = {}

    lessons = sorted(
        (ROOT / "modules").glob("*/lessons/*.md"),
        key=lambda p: (p.parts[-3], p.name),
    )
    for lesson in lessons:
        module_dir = lesson.parts[-3]
        module_num = module_dir[:2]
        module_title = MODULE_NAMES.get(module_num, module_dir)
        section = key_terms_section(lesson.read_text(encoding="utf-8"))
        if not section:
            continue
        source_label = f"Module {int(module_num)} — {module_title}, `{lesson.name}`"
        source_link = f"[{source_label}]({lesson.relative_to(ROOT).as_posix()})"
        for term, definition in parse_definitions(section):
            if term not in entries:
                entries[term] = (definition, source_label, source_link)

    lines = [
        "# Glossary",
        "",
        "Alphabetical definitions of the key terms used across the roadmap.",
        "Each entry records the first lesson that defines the term. Review the",
        "definition in that lesson for deeper explanation and worked examples.",
        "",
    ]
    last_letter = ""
    for term in sorted(entries, key=str.lower):
        letter = term[0].upper()
        if letter != last_letter:
            lines += [f"## {letter}", ""]
            last_letter = letter
        definition, source_label, source_link = entries[term]
        lines += [
            f"### {term}",
            "",
            definition,
            "",
            f"First taught: {source_link}",
            "",
        ]

    (ROOT / "GLOSSARY.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote GLOSSARY.md with {len(entries)} terms from {len(lessons)} lesson files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
