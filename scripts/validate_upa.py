#!/usr/bin/env python3
"""Offline validator for Universal Product Architect (UPA) integration."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

REPO_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = (
    "references/universal-product-architect/README.md",
    "references/universal-product-architect/product-classification-and-discovery.md",
    "references/universal-product-architect/ui-ux-and-responsive-architecture.md",
    "references/universal-product-architect/application-and-folder-architecture.md",
    "references/universal-product-architect/database-hosting-and-cost.md",
    "references/universal-product-architect/authentication-and-security.md",
    "references/universal-product-architect/multi-ai-research-and-diagrams.md",
    "templates/project-blueprint.md",
    "templates/page-specification-template.md",
    "templates/database-schema-template.md",
)


def validate_upa(repo_root: Path = REPO_ROOT) -> List[str]:
    errors: List[str] = []
    for rel in REQUIRED_FILES:
        if not (repo_root / rel).is_file():
            errors.append(f"Missing UPA file: {rel}")
    return errors


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Universal Product Architect (UPA) files (offline).")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root directory.")
    args = parser.parse_args(argv)
    errors = validate_upa(args.root)
    if errors:
        for err in errors:
            print(f"Validation error: {err}", file=sys.stderr)
        return 1
    print("Valid UPA integration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
