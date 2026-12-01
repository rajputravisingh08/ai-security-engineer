#!/usr/bin/env python3
"""Offline internal Markdown link checker (Python 3.9+ stdlib only).

Limitations:
- Checks inline Markdown links `[text](target)` and images `![alt](target)` outside fenced code blocks.
- Does not parse reference-style `[id]: url` links or validate in-file `#anchor` heading targets.
- Ignores external URLs (`http://`, `https://`, `mailto:`, `tel:`, `data:`) without network access.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import List, Tuple
from urllib.parse import unquote

IGNORED_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:")


def _iter_markdown_files(root: Path) -> List[Path]:
    md_files: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = [
            d for d in sorted(dirnames)
            if d not in IGNORED_DIRS and not (Path(dirpath) / d).is_symlink()
        ]
        for fname in sorted(filenames):
            if not fname.lower().endswith(".md"):
                continue
            fpath = Path(dirpath) / fname
            if fpath.is_symlink():
                continue
            md_files.append(fpath)
    return md_files


def _extract_links(text: str) -> List[str]:
    links: List[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
                fence_char = ""
            continue
        if in_fence:
            continue
        for raw in LINK_RE.findall(line):
            target = raw.strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1].strip()
            else:
                # Strip optional title: `path "title"`
                target = re.split(r'\s+(?=["\'])', target, maxsplit=1)[0].strip()
            links.append(target)
    return links


def check_markdown_links(root: Path) -> Tuple[int, List[Tuple[str, str]]]:
    resolved_root = root.resolve()
    if not resolved_root.exists() or not resolved_root.is_dir():
        raise ValueError(f"Invalid repository root: {root}")

    md_files = _iter_markdown_files(resolved_root)
    broken: List[Tuple[str, str]] = []

    for md_file in md_files:
        rel_src = md_file.relative_to(resolved_root).as_posix()
        text = md_file.read_text(encoding="utf-8", errors="ignore")
        for target in _extract_links(text):
            if not target or target.startswith("#") or target.lower().startswith(EXTERNAL_PREFIXES):
                continue
            path_part = unquote(target.split("#", 1)[0]).strip()
            if not path_part:
                continue
            candidate = md_file.parent / path_part
            try:
                resolved_target = candidate.resolve()
                resolved_target.relative_to(resolved_root)
            except ValueError:
                broken.append((rel_src, f"{target} (escapes repository root)"))
                continue
            if candidate.is_symlink() or not resolved_target.exists():
                broken.append((rel_src, target))

    return len(md_files), broken


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check internal Markdown links offline.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Repository root directory.")
    args = parser.parse_args(argv)

    try:
        file_count, broken = check_markdown_links(args.root)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if broken:
        for src, target in broken:
            print(f"Broken link in {src}: {target}", file=sys.stderr)
        print(f"Markdown link check failed: {len(broken)} broken link(s) across {file_count} file(s).", file=sys.stderr)
        return 1

    print(f"Markdown links OK: {file_count} files, 0 broken links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
