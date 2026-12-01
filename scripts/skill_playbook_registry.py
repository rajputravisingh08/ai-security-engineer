#!/usr/bin/env python3
"""Read-only offline validator for data/skill-playbooks.json.

Structural validation verifies that each registered playbook points to a safe,
regular, in-root Markdown file containing the required headings from
`templates/reusable-skill.md` and valid lifecycle metadata. It does NOT execute
playbooks and cannot prove that recorded validation evidence is truthful.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import Any, Dict, List, Set

SUPPORTED_SCHEMA_VERSIONS = {"1.0"}
VALID_STATUSES = {"draft", "validated"}
PROTECTED_PATHS = {"SKILL.md", "SECURITY.md", "docs/approval-policy.md"}
PROTECTED_PATHS_LOWER = {p.lower() for p in PROTECTED_PATHS}
PLACEHOLDER_EVIDENCE = {"unknown", "not checked", "not tested", "n/a", "na", "none", "tbd"}
MAX_READ_BYTES = 256 * 1024
FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REGISTRY = REPO_ROOT / "data" / "skill-playbooks.json"

REQUIRED_HEADINGS: tuple[str, ...] = (
    "## Skill Name",
    "## Purpose",
    "## When to Use It",
    "## Required Tools",
    "## Tool Installation Instructions",
    "## Free Alternatives",
    "## Workflow",
    "## Important Techniques",
    "## Common Mistakes",
    "## Safety Requirements",
    "## Quality Standards",
    "## Validation Steps",
    "## Example Usage",
    "## Limitations & Unsupported Cases",
)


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


def _extract_h2_headings_ordered(text: str) -> List[str]:
    headings: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        stripped = line.strip()
        fence_match = FENCE_OPEN_RE.match(line)
        if not in_fence:
            if fence_match:
                run, info = fence_match.group(1), fence_match.group(2)
                if run[0] == "`" and "`" in info:
                    continue
                in_fence = True
                fence_char = run[0]
                fence_len = len(run)
                continue
        else:
            if fence_match:
                run, trailing = fence_match.group(1), fence_match.group(2)
                if run[0] == fence_char and len(run) >= fence_len and not trailing.strip():
                    in_fence = False
                    fence_char = ""
                    fence_len = 0
            continue

        if stripped.startswith("## "):
            headings.append(stripped)
    return headings


def _extract_h2_headings(text: str) -> Set[str]:
    return set(_extract_h2_headings_ordered(text))


def _required_headings_for_root(resolved_root: Path) -> tuple[str, ...]:
    template = resolved_root / "templates" / "reusable-skill.md"
    if template.is_file() and not template.is_symlink():
        try:
            if template.resolve().relative_to(resolved_root):
                headings = tuple(_extract_h2_headings_ordered(template.read_text(encoding="utf-8", errors="ignore")))
                if headings:
                    return headings
        except ValueError:
            pass
    return REQUIRED_HEADINGS


def _is_protected_resolved(resolved_root: Path, resolved_target: Path) -> bool:
    rel_resolved = resolved_target.relative_to(resolved_root).as_posix()
    if rel_resolved in PROTECTED_PATHS or rel_resolved.lower() in PROTECTED_PATHS_LOWER:
        return True
    for prot in PROTECTED_PATHS:
        prot_path = resolved_root / prot
        if prot_path.exists():
            try:
                if resolved_target == prot_path.resolve():
                    return True
            except OSError:
                continue
    return False


def _resolve_safe_regular_file(resolved_root: Path, raw_path: Any, idx: int) -> Path:
    if not isinstance(raw_path, str) or not raw_path.strip() or "\\" in raw_path:
        raise ValueError(f"Invalid 'path' at index {idx}.")
    rel = PurePosixPath(raw_path.strip())
    if rel.is_absolute() or ".." in rel.parts or not rel.parts:
        raise ValueError(f"Path traversal or absolute 'path' rejected at index {idx}.")
    if rel.as_posix() in PROTECTED_PATHS or rel.as_posix().lower() in PROTECTED_PATHS_LOWER:
        raise ValueError(f"Protected core policy path rejected at index {idx}.")

    cur = resolved_root
    for part in rel.parts:
        cur = cur / part
        if cur.is_symlink():
            raise ValueError(f"Symlink component rejected in 'path' at index {idx}.")

    try:
        resolved_target = cur.resolve()
        resolved_target.relative_to(resolved_root)
    except (OSError, ValueError):
        raise ValueError(f"Path resolves outside project root at index {idx}.")

    if _is_protected_resolved(resolved_root, resolved_target):
        raise ValueError(f"Protected core policy target rejected at index {idx}.")

    if not resolved_target.exists() or not resolved_target.is_file():
        raise ValueError(f"Registered playbook file does not exist as a regular file at index {idx}.")
    return resolved_target


def load_and_validate(path: Path = DEFAULT_REGISTRY, root: Path | None = None) -> Dict[str, Any]:
    resolved_root = (root if root is not None else REPO_ROOT).resolve()
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Playbook registry top-level JSON value must be an object.")

    schema_version = data.get("schema_version")
    if not isinstance(schema_version, str) or schema_version not in SUPPORTED_SCHEMA_VERSIONS:
        raise ValueError("Unsupported or missing 'schema_version'.")

    playbooks = data.get("playbooks")
    if not isinstance(playbooks, list):
        raise ValueError("Registry 'playbooks' must be a list.")

    required_headings = _required_headings_for_root(resolved_root)
    seen_ids: set[str] = set()
    for idx, entry in enumerate(playbooks):
        if not isinstance(entry, dict):
            raise ValueError(f"Playbook entry at index {idx} must be an object.")

        pid = entry.get("playbook_id")
        if not isinstance(pid, str) or not pid or pid != pid.strip():
            raise ValueError(f"Missing, empty, or untrimmed 'playbook_id' at index {idx}.")
        if pid in seen_ids:
            raise ValueError(f"Duplicate 'playbook_id' at index {idx}.")
        seen_ids.add(pid)

        name = entry.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"Missing or empty 'name' at index {idx}.")

        if entry.get("overrides_core_policy") is not False:
            raise ValueError(f"'overrides_core_policy' must be false at index {idx}.")

        status = entry.get("status")
        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid 'status' at index {idx}.")

        target_file = _resolve_safe_regular_file(resolved_root, entry.get("path"), idx)
        with target_file.open("rb") as f:
            raw = f.read(MAX_READ_BYTES + 1)
        if len(raw) > MAX_READ_BYTES:
            raise ValueError(f"Playbook file exceeds read limit at index {idx}.")
        present_headings = _extract_h2_headings(raw.decode("utf-8", errors="ignore"))
        missing = [h for h in required_headings if h not in present_headings]
        if missing:
            raise ValueError(f"Playbook file is missing {len(missing)} required section heading(s) at index {idx}.")

        if status == "validated":
            evidence = entry.get("validation_evidence")
            if not isinstance(evidence, str) or not evidence.strip() or evidence.strip().lower() in PLACEHOLDER_EVIDENCE:
                raise ValueError(f"Validated playbook at index {idx} requires non-placeholder 'validation_evidence'.")
            scope = entry.get("validated_scope")
            if not isinstance(scope, str) or not scope.strip():
                raise ValueError(f"Validated playbook at index {idx} requires 'validated_scope'.")
            if not _is_valid_iso8601_with_tz(entry.get("validated_at")):
                raise ValueError(f"Validated playbook at index {idx} requires timezone-aware 'validated_at'.")

    return data


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate skill-playbooks.json (read-only, offline).")
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY, help="Path to playbook registry JSON.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Project root directory.")
    parser.add_argument("--validate", action="store_true", help="Validate playbook files and lifecycle records.")
    args = parser.parse_args(argv)
    try:
        data = load_and_validate(args.registry, root=args.root)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 2
    print(f"Valid skill playbook registry: {len(data['playbooks'])} playbooks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
