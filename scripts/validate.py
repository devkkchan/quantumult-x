#!/usr/bin/env python3
"""Validate Quantumult X .list files: format + cross-list duplicates."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPES = {"HOST", "HOST-SUFFIX", "HOST-KEYWORD", "HOST-WILDCARD",
         "IP-CIDR", "IP6-CIDR", "GEOIP", "USER-AGENT"}
seen = {}
errors = []

for path in sorted((ROOT / "rules").glob("*.list")):
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 2 or parts[0].upper() not in TYPES or not parts[1]:
            errors.append(f"{path.name}:{lineno}: bad line: {raw}")
            continue
        key = (parts[0].upper(), parts[1].lower())
        if key in seen:
            errors.append(f"{path.name}:{lineno}: duplicate of "
                          f"{seen[key]}: {line}")
        seen[key] = f"{path.name}:{lineno}"
        if not re.fullmatch(r"[A-Za-z0-9._\-/:]+", parts[1]):
            errors.append(f"{path.name}:{lineno}: suspicious value: {parts[1]}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(seen)} rules, no duplicates, format clean.")
