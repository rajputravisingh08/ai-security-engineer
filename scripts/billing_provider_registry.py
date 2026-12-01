#!/usr/bin/env python3
"""Read-only validator for data/billing-provider-registry.json (offline, no network)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import urlparse

SUPPORTED_SCHEMA_VERSIONS = {"1.0"}
VALID_CATEGORIES = {"app_store", "billing_provider", "backend_cloud", "cloud_identity"}
VALID_STATUSES = {
    "SUPPORTED",
    "PARTIALLY SUPPORTED",
    "REQUIRES_ADAPTER",
    "REQUIRES_MANUAL_SETUP",
    "UNAVAILABLE",
}
VALID_CAPABILITIES = {
    "catalog",
    "client_purchase_flow",
    "server_verification",
    "subscription_status",
    "entitlement_handling",
    "notifications",
    "refunds_revocations",
    "sandbox_testing",
    "account_setup",
}
VALID_NOT_VERIFIED_SENTINELS = {"NOT VERIFIED", "NOT VERIFIED (offline)"}
DEFAULT_REGISTRY = Path(__file__).resolve().parent.parent / "data" / "billing-provider-registry.json"


def _is_valid_official_docs(value: Any) -> bool:
    if not isinstance(value, str) or not value or value != value.strip():
        return False
    if value in VALID_NOT_VERIFIED_SENTINELS:
        return True
    try:
        parsed = urlparse(value)
        _ = parsed.port
    except ValueError:
        return False
    if parsed.scheme != "https":
        return False
    if parsed.username is not None or parsed.password is not None:
        return False
    hostname = parsed.hostname
    return bool(hostname) and "." in hostname


def load_and_validate(path: Path = DEFAULT_REGISTRY) -> Dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Registry top-level JSON value must be an object.")

    schema_version = data.get("schema_version")
    if not isinstance(schema_version, str) or schema_version not in SUPPORTED_SCHEMA_VERSIONS:
        raise ValueError("Unsupported or missing 'schema_version'.")

    providers = data.get("providers")
    if not isinstance(providers, list) or not providers:
        raise ValueError("Registry must contain a non-empty 'providers' list.")

    seen_ids: set[str] = set()
    for idx, entry in enumerate(providers):
        if not isinstance(entry, dict):
            raise ValueError(f"Provider entry at index {idx} must be an object.")

        pid = entry.get("provider_id")
        if not isinstance(pid, str) or not pid or pid != pid.strip():
            raise ValueError(f"Provider entry at index {idx} has missing, empty, or untrimmed 'provider_id'.")
        if pid in seen_ids:
            raise ValueError(f"Duplicate 'provider_id' at index {idx}.")
        seen_ids.add(pid)

        category = entry.get("category")
        if not isinstance(category, str) or category not in VALID_CATEGORIES:
            raise ValueError(f"Invalid 'category' at provider index {idx}.")

        status = entry.get("status")
        if not isinstance(status, str) or status not in VALID_STATUSES:
            raise ValueError(f"Invalid 'status' at provider index {idx}.")

        capabilities = entry.get("capabilities")
        if not isinstance(capabilities, list) or not capabilities:
            raise ValueError(f"'capabilities' at provider index {idx} must be a non-empty list.")
        seen_caps: set[str] = set()
        for cap in capabilities:
            if not isinstance(cap, str) or not cap.strip() or cap not in VALID_CAPABILITIES:
                raise ValueError(f"Invalid capability at provider index {idx}.")
            if cap in seen_caps:
                raise ValueError(f"Duplicate capability at provider index {idx}.")
            seen_caps.add(cap)

        req_access = entry.get("required_access")
        if not isinstance(req_access, str) or not req_access.strip():
            raise ValueError(f"Missing or empty 'required_access' at provider index {idx}.")

        limitations = entry.get("limitations")
        if not isinstance(limitations, list) or not limitations or any(
            not isinstance(item, str) or not item.strip() for item in limitations
        ):
            raise ValueError(f"'limitations' at provider index {idx} must be a non-empty list of strings.")

        if not _is_valid_official_docs(entry.get("official_docs")):
            raise ValueError(f"Invalid 'official_docs' metadata at provider index {idx}.")

    return data


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate billing-provider-registry.json (read-only, offline).")
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY, help="Path to registry JSON.")
    parser.add_argument("--validate", action="store_true", help="Validate schema and provider IDs.")
    args = parser.parse_args(argv)
    try:
        data = load_and_validate(args.registry)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 2
    print(f"Valid billing provider registry: {len(data['providers'])} providers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
