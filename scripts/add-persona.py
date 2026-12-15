#!/usr/bin/env python3
"""Scaffold a new persona markdown file."""

from __future__ import annotations

import argparse
from pathlib import Path

TEMPLATE = """---
name: "{name}"
id: {slug}
version: 1.0
author: "{author}"
type: {ptype}
category: {category}
tags: [{category}]
license: CC0
---

## Identity
Describe who this person is, their role, mindset, and experience level.

## Intention
What they are trying to accomplish right now.

## Outcome
The concrete result they expect to produce.

## Goals
- Primary goal

## Frustrations
- Primary frustration

## Worldview
How they think — language, mental models, and values.

## Scenario
Walk through a typical session or workflow.

## Context
Environment, constraints, and team dynamics.

## Impact
What changes when the tool succeeds or fails for them.

## Composability
How this persona interacts with other tools or workflows.

## Aha Moment
The specific instant the product clicked for them.

## Job Story (JTBD)
When [situation], I want to [motivation], so I can [outcome].

## Success Signal
Behavioral observation showing the tool is working.

## Churn Trigger
Specific condition that would make them leave.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new persona file.")
    parser.add_argument("slug", help="Persona ID / filename slug (e.g. devops-oncall-lead)")
    parser.add_argument("--name", required=True, help="Display name")
    parser.add_argument("--category", default="technical", help="Folder/category under personas/")
    parser.add_argument("--type", default="ux", dest="ptype", help="Persona type (ux, behavioral)")
    parser.add_argument("--author", default="@haross", help="Author handle")
    args = parser.parse_args()

    out_dir = Path(__file__).resolve().parent.parent / "personas" / args.category
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{args.slug}.md"
    if out_file.exists():
        raise SystemExit(f"Already exists: {out_file}")

    out_file.write_text(
        TEMPLATE.format(name=args.name, slug=args.slug, author=args.author, ptype=args.ptype, category=args.category),
        encoding="utf-8",
    )
    print(f"Created {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
