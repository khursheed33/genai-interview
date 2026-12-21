#!/usr/bin/env python3
"""Scan roadmap files for placeholders and unfinished markers.

Run from the repository root:
    python env/check_placeholders.py

Exits 1 if any suspicious marker is found. Review each hit; some legitimate
words (for example "TODO" in an exercise about tooling) may need an exception.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERN = re.compile(
    r"\b(?:TODO|TBD|FIXME|XXX|PLACEHOLDER|COMING SOON|TO BE WRITTEN|LOREM IPSUM)\b",
    re.IGNORECASE,
)
SKIP_DIRS = {".venv", ".git", "__pycache__", "outputs"}


def main() -> int:
    hits: list[str] = []
    files = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".md", ".py", ".sh", ".txt"}:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        # This scanner and the original request document necessarily name the markers.
        if path.name in {"check_placeholders.py", "requirement_prompt.md"}:
            continue
        files += 1
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(text.splitlines(), start=1):
            if PATTERN.search(line):
                hits.append(f"{path.relative_to(ROOT)}:{number}: {line.strip()[:160]}")

    print(f"Scanned {files} files.")
    if hits:
        print(f"Suspicious markers: {len(hits)}")
        for hit in hits:
            print(" -", hit)
        return 1
    print("No placeholder markers found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
