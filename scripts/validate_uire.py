#!/usr/bin/env python3
"""Offline validator for UI Reliability Engineer (UIRE) integration."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

REPO_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = (
    "references/ui-reliability-engineer/README.md",
    "references/ui-reliability-engineer/interaction-state-and-buttons.md",
    "references/ui-reliability-engineer/granular-loading-and-api-reliability.md",
    "references/ui-reliability-engineer/form-auth-and-otp-protection.md",
    "references/ui-reliability-engineer/uploads-payments-and-sessions.md",
    "references/ui-reliability-engineer/frameworks-accessibility-and-testing.md",
    "templates/reliability-audit.md",
)


def validate_uire(repo_root: Path = REPO_ROOT) -> List[str]:
    errors: List[str] = []
    for rel in REQUIRED_FILES:
        if not (repo_root / rel).is_file():
            errors.append(f"Missing UIRE file: {rel}")
    return errors


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate UI Reliability Engineer (UIRE) files (offline).")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root directory.")
    args = parser.parse_args(argv)
    errors = validate_uire(args.root)
    if errors:
        for err in errors:
            print(f"Validation error: {err}", file=sys.stderr)
        return 1
    print("Valid UIRE integration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
