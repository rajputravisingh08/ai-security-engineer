#!/usr/bin/env python3
"""Validate Autonomous Research & Browser Intelligence Engineer (ARBIE) integration and asset manifests."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_ARBIE_FILES = [
    "references/autonomous-research-browser-intelligence/README.md",
    "references/autonomous-research-browser-intelligence/research-directory.md",
    "references/autonomous-research-browser-intelligence/browser-automation-and-safety.md",
    "references/autonomous-research-browser-intelligence/external-ai-consultation.md",
    "references/autonomous-research-browser-intelligence/image-discovery-and-licensing.md",
    "templates/asset-manifest-template.json",
    "templates/ai-consultation-request.md",
    "templates/research-report.md",
]

REQUIRED_MANIFEST_FIELDS = {
    "asset_name",
    "source_url",
    "original_page_url",
    "provider",
    "license",
    "attribution",
    "retrieval_date",
    "usage_purpose",
    "production_suitable",
}


def validate_arbie_files(repo_root: Path) -> list[str]:
    """Return a list of missing or empty ARBIE files."""
    errors: list[str] = []
    for rel_path in REQUIRED_ARBIE_FILES:
        full_path = repo_root / rel_path
        if not full_path.is_file():
            errors.append(f"Missing required ARBIE file: {rel_path}")
        elif full_path.stat().st_size == 0:
            errors.append(f"Empty ARBIE file: {rel_path}")
    return errors


def validate_asset_manifest(manifest_path: Path) -> list[str]:
    """Validate an asset-manifest.json file for required fields and production licensing."""
    errors: list[str] = []
    if not manifest_path.is_file():
        return [f"Asset manifest not found: {manifest_path}"]

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {manifest_path}: {exc}"]

    assets = data.get("assets")
    if not isinstance(assets, list):
        return [f"'assets' must be a list in {manifest_path}"]

    project_mode = data.get("project_mode", "demo")
    for idx, asset in enumerate(assets):
        if not isinstance(asset, dict):
            errors.append(f"Asset at index {idx} is not an object")
            continue
        missing = REQUIRED_MANIFEST_FIELDS - set(asset.keys())
        if missing:
            errors.append(f"Asset '{asset.get('asset_name', idx)}' missing fields: {sorted(missing)}")
        if project_mode == "production" and not asset.get("production_suitable", False):
            errors.append(
                f"Asset '{asset.get('asset_name', idx)}' is marked production_suitable=false in production mode"
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ARBIE skill files and asset manifests.")
    parser.add_argument("--repo-root", default=".", help="Path to repository root.")
    parser.add_argument("--manifest", help="Optional path to an asset-manifest.json file to validate.")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    errors = validate_arbie_files(repo_root)

    if args.manifest:
        errors.extend(validate_asset_manifest(Path(args.manifest).resolve()))

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("Valid ARBIE integration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
