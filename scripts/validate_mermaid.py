#!/usr/bin/env python3
"""Offline Mermaid diagram syntax validator for UPA Markdown files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

VALID_DIAGRAM_HEADERS = (
    "flowchart ",
    "graph ",
    "sequenceDiagram",
    "erDiagram",
    "stateDiagram",
    "classDiagram",
)
MERMAID_BLOCK_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)


def validate_mermaid_in_dir(root: Path) -> Tuple[int, List[str]]:
    blocks = 0
    errors: List[str] = []
    for md in sorted(root.rglob("*.md")):
        text = md.read_text(encoding="utf-8", errors="ignore")
        for idx, match in enumerate(MERMAID_BLOCK_RE.finditer(text), start=1):
            blocks += 1
            body = match.group(1).strip()
            if not body:
                errors.append(f"{md.name} block #{idx}: empty mermaid block")
                continue
            first_line = body.splitlines()[0].strip()
            if not any(first_line.startswith(h) for h in VALID_DIAGRAM_HEADERS):
                errors.append(f"{md.name} block #{idx}: unsupported diagram header '{first_line}'")
    return blocks, errors


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Mermaid diagram blocks in UPA Markdown files.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="UPA root.")
    args = parser.parse_args(argv)
    blocks, errors = validate_mermaid_in_dir(args.root)
    if errors:
        for err in errors:
            print(f"Mermaid error: {err}", file=sys.stderr)
        return 1
    print(f"Mermaid diagrams OK: {blocks} block(s) validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
