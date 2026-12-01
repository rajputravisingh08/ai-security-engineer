#!/usr/bin/env python3
"""Universal Future Project Setup helper ("Setup this repository.").

Python 3.9+ stdlib-only, idempotent, non-destructive repository bootstrap & inspector.
Default `--mode inspect` is strictly read-only. `--mode write-setup` only creates
absent Markdown setup files and never overwrites existing user files.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List

import detect_stack

MAX_READ_BYTES = 256 * 1024
ENV_EXAMPLE_NAMES = {".env.example", ".env.template", ".env.sample"}
ENV_KEY_RE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=")
AGENT_MARKERS = ("AGENTS.md", "CLAUDE.md", "SKILL.md", ".agents", ".claude", ".cursor", ".gemini")


def _read_bounded_safe(path: Path) -> str | None:
    if path.is_symlink() or not path.is_file():
        return None
    with path.open("rb") as f:
        data = f.read(MAX_READ_BYTES + 1)
    if len(data) > MAX_READ_BYTES:
        return None
    return data.decode("utf-8", errors="ignore")


def _extract_env_var_names(resolved_root: Path) -> List[str]:
    names: set[str] = set()
    for path in detect_stack._iter_safe_files(resolved_root):
        if path.name.lower() not in ENV_EXAMPLE_NAMES:
            continue
        text = _read_bounded_safe(path)
        if not text:
            continue
        for line in text.splitlines():
            m = ENV_KEY_RE.match(line)
            if m:
                names.add(m.group(1))
    return sorted(names)


def _discover_commands(resolved_root: Path) -> Dict[str, List[str]]:
    commands: Dict[str, List[str]] = {"build": [], "test": [], "lint": []}
    pkg_json = resolved_root / "package.json"
    if pkg_json.is_file() and not pkg_json.is_symlink():
        text = _read_bounded_safe(pkg_json)
        if text:
            try:
                parsed = json.loads(text)
                scripts = parsed.get("scripts") if isinstance(parsed, dict) else None
                if isinstance(scripts, dict):
                    if "build" in scripts:
                        commands["build"].append("npm run build")
                    if "test" in scripts:
                        commands["test"].append("npm test")
                    if "lint" in scripts:
                        commands["lint"].append("npm run lint")
            except json.JSONDecodeError:
                pass
    if (resolved_root / "tests").is_dir() and not (resolved_root / "tests").is_symlink():
        commands["test"].append("python -m unittest discover -s tests -v")
    elif (resolved_root / "pyproject.toml").is_file() or (resolved_root / "requirements.txt").is_file():
        commands["test"].append("pytest")
    if (resolved_root / "go.mod").is_file():
        commands["test"].append("go test ./...")
    if (resolved_root / "pubspec.yaml").is_file():
        commands["test"].append("flutter test")
    if (resolved_root / "Cargo.toml").is_file():
        commands["test"].append("cargo test")
    return commands


def inspect_repository(root: Path) -> Dict[str, object]:
    resolved = root.resolve()
    if not resolved.exists() or not resolved.is_dir():
        raise ValueError(f"Invalid project root: {root}")

    stack = detect_stack.detect_stack(resolved)
    existing_agent_files = [
        marker for marker in AGENT_MARKERS if (resolved / marker).exists() and not (resolved / marker).is_symlink()
    ]
    env_var_names = _extract_env_var_names(resolved)
    commands = _discover_commands(resolved)
    missing_docs = [doc for doc in ("README.md",) if not (resolved / doc).exists()]
    has_tests = any(
        (resolved / d).is_dir() and not (resolved / d).is_symlink() for d in ("tests", "test", "__tests__")
    )
    missing_tools = sorted(
        tool for tool, avail in stack.get("tools_available", {}).items() if not avail
    )

    return {
        "project_root": resolved.name or "project",
        "languages": stack.get("languages", []),
        "frameworks": stack.get("frameworks", []),
        "databases": stack.get("databases", []),
        "cloud_infra": stack.get("cloud_infra", []),
        "existing_agent_files": existing_agent_files,
        "env_var_names": env_var_names,
        "build_and_test_commands": commands,
        "missing_docs": missing_docs,
        "has_tests_dir": has_tests,
        "missing_tools": missing_tools,
    }


def write_setup_files(root: Path, agent: str = "canonical") -> Dict[str, object]:
    resolved = root.resolve()
    report = inspect_repository(resolved)
    created: List[str] = []
    skipped_existing: List[str] = []

    langs = ", ".join(report["languages"]) or "None detected"  # type: ignore[arg-type]
    frameworks = ", ".join(report["frameworks"]) or "None detected"  # type: ignore[arg-type]
    env_names = ", ".join(report["env_var_names"]) or "None detected"  # type: ignore[arg-type]
    test_cmds = ", ".join(report["build_and_test_commands"]["test"]) or "Unknown"  # type: ignore[index]

    targets: Dict[str, str] = {
        "SETUP_PLAN.md": (
            "# Repository Setup Plan\n\n"
            f"- **Project:** `{report['project_root']}`\n"
            f"- **Languages / Frameworks:** {langs} / {frameworks}\n"
            f"- **Env Variable Names (no values):** {env_names}\n"
            f"- **Detected Test Commands:** `{test_cmds}`\n"
            "- **Status:** Generated non-destructively; existing user instructions preserved.\n"
        ),
        "SETUP_REPORT.md": (
            "# Repository Setup Report\n\n"
            f"- **Project:** `{report['project_root']}`\n"
            f"- **Languages:** {langs}\n"
            f"- **Frameworks:** {frameworks}\n"
            f"- **Env Variable Names (no values):** {env_names}\n"
            f"- **Test Commands:** `{test_cmds}`\n"
            "- **Verification Status:** `NOT TESTED` (run project tests in authorized environment).\n"
        ),
    }

    agent_content = (
        "# Project Agent Instructions\n\n"
        "Follow the **AI Security Engineer** skill (`SKILL.md`) for architecture, security, and verification.\n"
        f"- **Detected Languages / Frameworks:** {langs} / {frameworks}\n"
        f"- **Test Commands:** `{test_cmds}`\n"
        "- Never expose secrets, `.env` values, or execute unauthorized production actions.\n"
    )
    if agent in {"canonical", "antigravity", "codex", "all"}:
        targets["AGENTS.md"] = agent_content
    if agent in {"claude", "all"}:
        targets["CLAUDE.md"] = agent_content

    for rel_name, content in targets.items():
        dest = resolved / rel_name
        if dest.is_symlink():
            skipped_existing.append(f"{rel_name} (symlink skipped)")
            continue
        if dest.exists():
            skipped_existing.append(rel_name)
            continue
        dest.write_text(content, encoding="utf-8")
        created.append(rel_name)

    report["created_files"] = created
    report["skipped_existing_files"] = skipped_existing
    return report


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Universal Future Project Setup inspector and bootstrap helper.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Target project root directory.")
    parser.add_argument(
        "--mode",
        choices=("inspect", "write-setup"),
        default="inspect",
        help="Read-only inspection (default) or non-destructive setup file creation.",
    )
    parser.add_argument(
        "--agent",
        choices=("canonical", "antigravity", "codex", "claude", "all"),
        default="canonical",
        help="Target agent instruction format when --mode write-setup is used.",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    try:
        if args.mode == "write-setup":
            result = write_setup_files(args.root, agent=args.agent)
        else:
            result = inspect_repository(args.root)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Repository Setup Inspector: {result['project_root']}")
        print(f"Languages: {', '.join(result['languages']) or 'None'}")  # type: ignore[arg-type]
        print(f"Frameworks: {', '.join(result['frameworks']) or 'None'}")  # type: ignore[arg-type]
        if "created_files" in result:
            print(f"Created: {result['created_files']}")
            print(f"Preserved existing: {result['skipped_existing_files']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
