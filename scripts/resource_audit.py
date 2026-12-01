#!/usr/bin/env python3
"""Read-only static resource, data-loading, listener, and storage-deletion audit."""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Set

sys.path.insert(0, str(Path(__file__).resolve().parent))
import detect_stack  # noqa: E402

MAX_READ_BYTES = 256 * 1024
CODE_EXTENSIONS: Set[str] = {".js", ".jsx", ".ts", ".tsx", ".py", ".dart", ".kt", ".swift"}

UNBOUNDED_QUERY_RE = re.compile(
    r"(getDocs\s*\(\s*collection\s*\(|\.find\s*\(\s*\{\s*\}\s*\)|\.findMany\s*\(\s*\))"
)
LISTENER_RE = re.compile(r"\bonSnapshot\s*\(")
UNSUBSCRIBE_RE = re.compile(r"(unsubscribe|return\s+\(\)\s*=>\s*\w+\(\)|\.off\s*\()")
STORAGE_DELETE_RE = re.compile(r"(deleteObject|delete_object|\.delete\s*\(|\.remove\s*\()")
CDN_PURGE_RE = re.compile(r"(createInvalidation|purge_cache|invalidate)")


def _safe_read_lines(path: Path) -> List[str]:
    try:
        if path.stat().st_size > MAX_READ_BYTES:
            return []
        with path.open("rb") as fh:
            return fh.read(MAX_READ_BYTES).decode("utf-8", errors="ignore").splitlines()
    except OSError:
        return []


def run_resource_audit(root: Path) -> Dict[str, object]:
    resolved = root.resolve()
    stack = detect_stack.detect_stack(resolved)
    findings: List[Dict[str, object]] = []
    unbounded_count = 0

    for f in detect_stack._iter_safe_files(resolved):
        if f.suffix.lower() not in CODE_EXTENSIONS:
            continue
        lines = _safe_read_lines(f)
        if not lines:
            continue
        rel = f.relative_to(resolved).as_posix()
        full_text = "\n".join(lines)

        for idx, line in enumerate(lines, start=1):
            if UNBOUNDED_QUERY_RE.search(line) and "limit(" not in line and "take:" not in line:
                unbounded_count += 1
                findings.append({
                    "id": f"RES-{len(findings) + 1:03d}",
                    "category": "data_loading",
                    "status": "WARNING",
                    "location": f"{rel}:{idx}",
                    "summary": "Potential unbounded collection/list query without explicit limit/pagination.",
                })

        if LISTENER_RE.search(full_text) and not UNSUBSCRIBE_RE.search(full_text):
            findings.append({
                "id": f"RES-{len(findings) + 1:03d}",
                "category": "listener_lifecycle",
                "status": "WARNING",
                "location": rel,
                "summary": "Realtime listener (onSnapshot) detected without obvious unsubscribe/cleanup in file.",
            })

        if STORAGE_DELETE_RE.search(full_text) and not CDN_PURGE_RE.search(full_text):
            findings.append({
                "id": f"RES-{len(findings) + 1:03d}",
                "category": "storage_deletion",
                "status": "WARNING",
                "location": rel,
                "summary": "Storage/DB delete call detected without corresponding CDN cache invalidation call in file.",
            })

    return {
        "project_root": resolved.name,
        "stack": stack,
        "findings": findings,
        "metrics": {
            "measured": [],
            "estimated": [
                {
                    "name": "unbounded_query_sites",
                    "value": unbounded_count,
                    "units": "code_locations",
                    "scope": "static_code_files",
                    "assumptions": "Heuristic regex match on JS/TS/Python/Dart/Kotlin/Swift files <= 256 KB.",
                    "method": "static_regex_scan",
                }
            ],
            "unavailable": [
                {
                    "name": "live_db_reads_and_bandwidth",
                    "reason": "NOT TESTED: no live database, emulator, or provider billing API queried.",
                },
                {
                    "name": "verified_storage_and_cdn_deletion",
                    "reason": "NOT TESTED: static code inspection cannot verify remote object or CDN cache removal.",
                },
            ],
        },
        "limitations": [
            "Static heuristic scan only; does not execute target-project code or verify runtime behavior.",
            "Files larger than 256 KB, symlinks, and ignored directories are skipped.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only static resource and lifecycle audit.")
    parser.add_argument("path", nargs="?", default=".", help="Project root directory (default: current directory)")
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"Invalid or non-directory project root: {args.path}"}), file=sys.stderr)
        sys.exit(1)

    print(json.dumps(run_resource_audit(root), indent=2))


if __name__ == "__main__":
    main()
