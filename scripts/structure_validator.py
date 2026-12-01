#!/usr/bin/env python3
"""Read-only user-project structure and hygiene validator."""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Dict, List, Set

MAX_READ_BYTES = 256 * 1024

IGNORE_DIRS: Set[str] = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    ".dart_tool",
    "target",
}

SECRET_FILE_NAMES: Set[str] = {".env", "id_rsa", "id_ed25519", "credentials.json"}
SECRET_EXTENSIONS: Set[str] = {".pem", ".key", ".p12", ".pfx"}
UNUSUAL_PUBLIC_EXTENSIONS: Set[str] = {".sql", ".dump", ".bak", ".pem", ".key"}


def _iter_safe_files(root: Path) -> List[Path]:
    files: List[Path] = []
    resolved_root = root.resolve()
    for path in root.rglob("*"):
        if path.is_symlink():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        try:
            if resolved_root not in path.resolve().parents and path.resolve() != resolved_root:
                continue
        except OSError:
            continue
        if path.is_file():
            files.append(path)
    return files


def _bounded_sha256(path: Path) -> str:
    h = hashlib.sha256()
    try:
        with path.open("rb") as fh:
            h.update(fh.read(MAX_READ_BYTES))
        return h.hexdigest()
    except OSError:
        return ""


def _parse_gitignore(root: Path) -> List[str]:
    gi = root / ".gitignore"
    if gi.is_symlink() or not gi.is_file():
        return []
    try:
        if gi.resolve().parent != root.resolve():
            return []
        lines = gi.read_bytes()[:MAX_READ_BYTES].decode("utf-8", errors="ignore").splitlines()
    except OSError:
        return []
    return [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith("#")]


def _check_gitignore_coverage(rel_path: str, name: str, patterns: List[str]) -> str:
    """Return 'covered', 'unsupported', or 'uncovered'."""
    matched = False
    for pat in patterns:
        if pat.startswith("!") or "**" in pat or "/" in pat.strip("/") or "[" in pat:
            return "unsupported"
        norm = pat.lstrip("/")
        if norm == name or norm == rel_path:
            matched = True
        elif norm == ".env.*" and name.startswith(".env."):
            matched = True
        elif norm.startswith("*.") and name.endswith(norm[1:]):
            matched = True
    return "covered" if matched else "uncovered"


def validate_structure(root: Path) -> Dict[str, object]:
    findings: List[Dict[str, str]] = []
    files = _iter_safe_files(root)
    gi_patterns = _parse_gitignore(root)
    secret_paths: Set[str] = set()

    # 1. Secret-bearing files (never print values)
    for f in files:
        rel = f.relative_to(root).as_posix()
        is_secret = (f.name in SECRET_FILE_NAMES or f.name.startswith(".env.")) and f.name != ".env.example"
        is_key = f.suffix.lower() in SECRET_EXTENSIONS
        if is_secret or is_key:
            secret_paths.add(rel)
            cov = _check_gitignore_coverage(rel, f.name, gi_patterns)
            if cov == "covered":
                status, reason = "PASS", "Sensitive file matches a recognized .gitignore pattern (static check only)."
            elif cov == "unsupported":
                status, reason = "NOT TESTED", "Relevant .gitignore contains unsupported/ambiguous pattern syntax (e.g., !, **, /)."
            else:
                status, reason = "WARNING", "Potential secret/key file is not covered by recognized .gitignore patterns."
            findings.append({
                "check": "secret_file_exposure" if is_secret else "secret_key_file",
                "status": status,
                "path": rel,
                "reason": reason,
            })

    # 2. Unusual file locations
    for f in files:
        rel = f.relative_to(root).as_posix()
        if any(part in ("public", "static", "assets") for part in f.parts) and f.suffix.lower() in UNUSUAL_PUBLIC_EXTENSIONS:
            findings.append({
                "check": "unusual_file_location",
                "status": "WARNING",
                "path": rel,
                "reason": "Sensitive/backup file extension located inside a public/static directory.",
            })

    # 3. Duplicate content (bounded read, skipping secret-bearing files)
    hashes: Dict[str, List[str]] = {}
    for f in files:
        rel = f.relative_to(root).as_posix()
        if rel in secret_paths:
            continue
        try:
            size = f.stat().st_size
        except OSError:
            continue
        if size == 0 or size > MAX_READ_BYTES:
            continue
        digest = _bounded_sha256(f)
        if digest:
            hashes.setdefault(digest, []).append(rel)
    for paths in hashes.values():
        if len(paths) > 1:
            findings.append({
                "check": "duplicate_file_content",
                "status": "WARNING",
                "path": ", ".join(paths),
                "reason": "Multiple files share identical bounded content.",
            })

    # 4. .gitignore & Git metadata check
    gitignore = root / ".gitignore"
    git_dir = root / ".git"
    if gitignore.is_symlink():
        findings.append({
            "check": "gitignore_presence",
            "status": "WARNING",
            "path": ".gitignore",
            "reason": ".gitignore is a symlink and was not followed; Git-ignore coverage cannot be established.",
        })
    elif not gitignore.is_file():
        findings.append({
            "check": "gitignore_presence",
            "status": "WARNING",
            "path": ".gitignore",
            "reason": "No .gitignore file found.",
        })
    if not git_dir.exists():
        findings.append({
            "check": "git_tracking_status",
            "status": "NOT TESTED",
            "path": ".git",
            "reason": "No .git metadata present; Git tracking status cannot be established.",
        })

    return {
        "project_root": root.name,
        "files_inspected": len(files),
        "status": "WARNING" if any(f["status"] == "WARNING" for f in findings) else "PASS",
        "findings": findings,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only user-project structure validator.")
    parser.add_argument("path", nargs="?", default=".", help="Project root directory (default: current directory)")
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"Invalid or non-directory project root: {args.path}"}), file=sys.stderr)
        sys.exit(1)

    print(json.dumps(validate_structure(root.resolve()), indent=2))


if __name__ == "__main__":
    main()
