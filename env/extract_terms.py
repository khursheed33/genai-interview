#!/usr/bin/env python3
"""Extract bold key terms from lesson files for glossary auditing.

Run from the repository root:
    python env/extract_terms.py

Prints unique bold terms found in `Key terms` sections, sorted alphabetically.
Use this as a checklist when updating GLOSSARY.md; it is not a substitute for
human review because bold text outside key-term lists may also be included.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

KEY_TERMS_RE = re.compile(r"\*\*(.+?)\*\*")
SECTION_RE = re.compile(r"^## Key terms\s*$", re.MULTILINE)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    terms: set[str] = set()

    for lesson in sorted((root / "modules").rglob("lessons/*.md")):
        text = lesson.read_text(encoding="utf-8")
        match = SECTION_RE.search(text)
        if not match:
            continue
        rest = text[match.end() :]
        next_section = re.search(r"^## ", rest, re.MULTILINE)
        if next_section:
            rest = rest[: next_section.start()]
        for term in KEY_TERMS_RE.findall(rest):
            cleaned = term.strip().rstrip(":")
            if cleaned:
                terms.add(cleaned)

    for term in sorted(terms, key=str.lower):
        print(term)
    print(f"\n# {len(terms)} unique key terms", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
