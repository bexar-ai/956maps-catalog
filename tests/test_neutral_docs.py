#!/usr/bin/env python3
"""Ensure Source Cooperative Markdown docs under catalog/ remain neutral hosting docs.

Forbids organization/author branding or repo links inside catalog/**/*.md.
Only https://source.coop/isaaccorley/956maps, https://data.source.coop/isaaccorley/956maps,
and https://956maps.com/ should appear as hosting/browser endpoints.

Run: python3 tests/test_neutral_docs.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from publish import load_config  # noqa: E402

config = load_config()
BASE = ROOT / config["publish_dir"]

FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("github.com/isaaccorley/956maps", re.compile(r"github\.com/isaaccorley/956maps", re.IGNORECASE)),
    ("Isaac Corley", re.compile(r"isaac\s+corley", re.IGNORECASE)),
    ("isaac.earth", re.compile(r"isaac\.earth", re.IGNORECASE)),
]

errors: list[str] = []
checked = 0

for path in sorted(BASE.rglob("*.md")):
    rel = path.relative_to(BASE)
    if any(part.startswith(".") for part in rel.parts):
        continue
    checked += 1
    text = path.read_text()
    for label, pat in FORBIDDEN_PATTERNS:
        if pat.search(text):
            errors.append(f"{path.relative_to(ROOT)}: contains forbidden branding/attribution '{label}'")

if errors:
    print("\n".join(f"error  {e}" for e in errors))
    raise SystemExit(1)

print(f"OK: {checked} catalog Markdown file(s) passed neutral hosting doc check")
