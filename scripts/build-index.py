#!/usr/bin/env python3
"""Build and validate personas/index.json and personas/INDEX.md."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
import yaml

REQUIRED_FIELDS = ("name", "id", "type", "category")
SKIP_NAMES = {"INDEX.md", "SCHEMA.md", "README.md"}


def parse_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter start")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError(f"{path}: missing YAML frontmatter end")
    meta = yaml.safe_load(parts[0][4:]) or {}
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: frontmatter must be a mapping")
    return meta, parts[1]


def collect_personas(personas_dir: Path) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    items: list[dict] = []
    comments_dir = personas_dir / "comments"

    for md_path in sorted(personas_dir.rglob("*.md")):
        if md_path.name in SKIP_NAMES:
            continue
        rel = md_path.relative_to(personas_dir).as_posix()
        try:
            meta, body = parse_frontmatter(md_path)
        except Exception as exc:
            errors.append(str(exc))
            continue

        missing = [k for k in REQUIRED_FIELDS if not meta.get(k)]
        if missing:
            errors.append(f"{rel}: missing required frontmatter fields: {missing}")
            continue
        if "## Identity" not in body and "## Role" not in body:
            errors.append(f"{rel}: missing ## Identity or ## Role section")
            continue

        pid = meta.get("pid") or ""
        comment_file = comments_dir / f"{pid}.yml" if pid else None
        has_comments = bool(comment_file and comment_file.exists())

        tags = meta.get("tags") or []
        if isinstance(tags, list):
            tags_str = ", ".join(str(t) for t in tags)
        else:
            tags_str = str(tags)

        items.append({
            "pid": pid,
            "name": str(meta["name"]),
            "app": str(meta.get("app") or ""),
            "slug": str(meta["id"]),
            "type": str(meta["type"]),
            "category": str(meta["category"]),
            "folder": md_path.parent.name,
            "tags": tags_str,
            "file": rel,
            "has_comments": has_comments,
        })

    items.sort(key=lambda x: (x["folder"] != "apps", x["slug"]))
    return items, errors


def render_index_md(items: list[dict], categories: list[str], with_comments: int) -> str:
    lines = [
        "# Persona Library Index",
        "",
        "> Machine-readable: [`index.json`](./index.json) · Schema: [`SCHEMA.md`](./SCHEMA.md) · Contributing: [`../CONTRIBUTING.md`](../CONTRIBUTING.md)",
        "",
        "---",
        "",
        f"**{len(items)} personas** · {len(categories)} categories · {with_comments} with community comments",
        "",
        "---",
        "",
        "## Quick Lookup",
        "",
        "| PID | Name | App / Folder | Category | Comments |",
        "|-----|------|--------------|----------|----------|",
    ]
    for item in items:
        pid = f"`{item['pid']}`" if item["pid"] else "—"
        app_or_folder = f"`{item['app']}`" if item["app"] else item["folder"]
        comments = "yes" if item["has_comments"] else "no"
        lines.append(f"| {pid} | [{item['name']}](./{item['file']}) | {app_or_folder} | {item['category']} | {comments} |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and validate persona index.")
    parser.add_argument("--validate", action="store_true", help="Validate persona files only")
    parser.add_argument("--check", action="store_true", help="Fail if index.json or INDEX.md is stale")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    personas_dir = root / "personas"
    items, errors = collect_personas(personas_dir)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Validated {len(items)} personas successfully.")
    if args.validate:
        return 0

    categories = sorted({item["category"] for item in items})
    with_comments = sum(1 for item in items if item["has_comments"])
    index_json_path = personas_dir / "index.json"
    index_md_path = personas_dir / "INDEX.md"

    generated = date.today().isoformat()
    if args.check and index_json_path.exists():
        try:
            generated = json.loads(index_json_path.read_text(encoding="utf-8")).get("generated", generated)
        except Exception:
            pass

    payload = {
        "version": "1.0",
        "generated": generated,
        "total": len(items),
        "with_comments": with_comments,
        "categories": categories,
        "personas": items,
    }
    json_out = json.dumps(payload, indent=2) + "\n"
    md_out = render_index_md(items, categories, with_comments)

    if args.check:
        ok = True
        if not index_json_path.exists() or index_json_path.read_text(encoding="utf-8") != json_out:
            print("personas/index.json is out of date.", file=sys.stderr)
            ok = False
        if not index_md_path.exists() or index_md_path.read_text(encoding="utf-8") != md_out:
            print("personas/INDEX.md is out of date.", file=sys.stderr)
            ok = False
        return 0 if ok else 1

    index_json_path.write_text(json_out, encoding="utf-8")
    index_md_path.write_text(md_out, encoding="utf-8")
    print(f"Wrote {index_json_path} and {index_md_path} ({len(items)} personas).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
