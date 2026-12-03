#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
checked = 0

markdown_files = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]

for file in markdown_files:
    if not file.is_file():
        errors.append(f"Missing Markdown file: {file.relative_to(ROOT)}")
        continue

    content = file.read_text(encoding="utf-8")
    relative = file.relative_to(ROOT)

    if content.count("```") % 2:
        errors.append(f"Unclosed code fence: {relative}")

    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", content):
        target = target.strip()

        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue

        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue

        destination = (file.parent / target).resolve()

        if not destination.exists():
            errors.append(f"Broken local link in {relative}: {target}")
        else:
            checked += 1

    print(f"[OK] Markdown inspected: {relative}")

if errors:
    print("\n[FAIL] Documentation checks:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

print(f"\n[PASS] {len(markdown_files)} Markdown files inspected.")
print(f"[PASS] {checked} local links verified.")
