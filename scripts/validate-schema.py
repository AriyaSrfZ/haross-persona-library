#!/usr/bin/env python3
"""Validate persona comment YAML files."""

from __future__ import annotations

import sys
from pathlib import Path
import yaml

VALID_TYPES = {"confirm", "correct", "add", "edge-case", "context"}


def validate_file(path: Path) -> list[str]:
    errs: list[str] = []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{path}: invalid YAML: {exc}"]

    if not isinstance(data, dict):
        return [f"{path}: root must be a YAML mapping"]

    for field in ("persona_pid", "persona_name", "persona_file", "comments"):
        if field not in data:
            errs.append(f"{path}: missing top-level field {field}")

    comments = data.get("comments")
    if isinstance(comments, list):
        for i, c in enumerate(comments):
            if not isinstance(c, dict):
                errs.append(f"{path}: comment[{i}] must be a mapping")
                continue
            for cf in ("id", "author", "type", "content"):
                if not c.get(cf):
                    errs.append(f"{path}: comment[{i}] missing {cf}")
            if c.get("type") and c["type"] not in VALID_TYPES:
                errs.append(f"{path}: comment[{i}] invalid type {c['type']}")
    elif comments is not None:
        errs.append(f"{path}: comments must be a list")

    return errs


def main() -> int:
    files = [Path(arg) for arg in sys.argv[1:]]
    if not files:
        print("Usage: validate-schema.py <comment.yml> ...", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for f in files:
        all_errors.extend(validate_file(f))

    if all_errors:
        for e in all_errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"Validated {len(files)} comment file(s) successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
