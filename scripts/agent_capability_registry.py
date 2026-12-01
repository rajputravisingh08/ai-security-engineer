#!/usr/bin/env python3
"""Read-only validator for data/agent-capability-registry.json (offline, no host probing).

Schema validation confirms structure only; it does not prove an observation is truthful or fresh.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

SUPPORTED_SCHEMA_VERSIONS = {"1.0"}
VALID_CATEGORIES = {
    "browser_research",
    "computer_use",
    "external_ai",
    "code_analysis",
    "test_security",
    "design",
    "image_generation",
    "video",
    "icons_assets",
    "documentation_search",
    "other",
}
VALID_OBSERVATION_STATES = {
    "available and verified",
    "available but not verified",
    "partially supported",
    "requires user setup",
    "unavailable",
}
VALID_COST_CATEGORIES = {"unknown", "no-cost", "usage-based", "paid/plan-gated"}
PLACEHOLDER_EVIDENCE = {
    "host capability declaration",
    "unknown",
    "not checked",
    "n/a",
    "na",
    "none",
    "tbd",
}
DEFAULT_REGISTRY = Path(__file__).resolve().parent.parent / "data" / "agent-capability-registry.json"


def _is_valid_iso8601_with_tz(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    normalized = value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(normalized)
    except ValueError:
        return False
    return dt.tzinfo is not None and dt.utcoffset() is not None


def _is_meaningful_evidence(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    return value.strip().lower() not in PLACEHOLDER_EVIDENCE


def load_and_validate(path: Path = DEFAULT_REGISTRY) -> Dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Registry top-level JSON value must be an object.")

    schema_version = data.get("schema_version")
    if not isinstance(schema_version, str) or schema_version not in SUPPORTED_SCHEMA_VERSIONS:
        raise ValueError("Unsupported or missing 'schema_version'.")

    catalog = data.get("catalog")
    if not isinstance(catalog, list) or not catalog:
        raise ValueError("Registry must contain a non-empty 'catalog' list.")

    seen_ids: set[str] = set()
    for idx, entry in enumerate(catalog):
        if not isinstance(entry, dict):
            raise ValueError(f"Catalog entry at index {idx} must be an object.")
        if "default_state" in entry or "availability" in entry:
            raise ValueError(f"Catalog entry at index {idx} must not declare runtime availability.")

        cid = entry.get("capability_id")
        if not isinstance(cid, str) or not cid or cid != cid.strip():
            raise ValueError(f"Missing, empty, or untrimmed 'capability_id' at catalog index {idx}.")
        if cid in seen_ids:
            raise ValueError(f"Duplicate 'capability_id' at catalog index {idx}.")
        seen_ids.add(cid)

        for field in ("name", "provider", "prerequisites", "safe_fallback"):
            val = entry.get(field)
            if not isinstance(val, str) or not val.strip():
                raise ValueError(f"Missing or empty '{field}' at catalog index {idx}.")

        if entry.get("category") not in VALID_CATEGORIES:
            raise ValueError(f"Invalid 'category' at catalog index {idx}.")
        if entry.get("cost_category") not in VALID_COST_CATEGORIES:
            raise ValueError(f"Invalid 'cost_category' at catalog index {idx}.")
        if not isinstance(entry.get("approval_required"), bool):
            raise ValueError(f"'approval_required' must be boolean at catalog index {idx}.")

        for list_field in ("supported_io", "limitations"):
            items = entry.get(list_field)
            if not isinstance(items, list) or not items or any(
                not isinstance(x, str) or not x.strip() for x in items
            ):
                raise ValueError(f"'{list_field}' must be a non-empty list of strings at catalog index {idx}.")

    observations = data.get("observations")
    if not isinstance(observations, list):
        raise ValueError("Registry 'observations' must be a list.")

    for idx, obs in enumerate(observations):
        if not isinstance(obs, dict):
            raise ValueError(f"Observation entry at index {idx} must be an object.")
        cid = obs.get("capability_id")
        if not isinstance(cid, str) or cid not in seen_ids:
            raise ValueError(f"Observation at index {idx} references unknown 'capability_id'.")
        if obs.get("availability") not in VALID_OBSERVATION_STATES:
            raise ValueError(f"Invalid 'availability' at observation index {idx}.")
        scope = obs.get("environment_scope")
        if not isinstance(scope, str) or not scope.strip():
            raise ValueError(f"Missing or empty 'environment_scope' at observation index {idx}.")
        if not _is_valid_iso8601_with_tz(obs.get("observed_at")):
            raise ValueError(f"Invalid or timezone-missing 'observed_at' at observation index {idx}.")
        if not _is_meaningful_evidence(obs.get("evidence_source")):
            raise ValueError(f"Missing or placeholder 'evidence_source' at observation index {idx}.")

    return data


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate agent-capability-registry.json (read-only, offline).")
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY, help="Path to registry JSON.")
    parser.add_argument("--validate", action="store_true", help="Validate schema, catalog, and observations.")
    args = parser.parse_args(argv)
    try:
        data = load_and_validate(args.registry)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 2
    print(
        f"Valid agent capability registry: {len(data['catalog'])} catalog entries, "
        f"{len(data['observations'])} observations."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
