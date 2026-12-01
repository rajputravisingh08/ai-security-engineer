#!/usr/bin/env python3
"""Conservative local SEO & search-visibility static audit (read-only, offline)."""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List
import detect_stack

MAX_READ_BYTES = 256 * 1024
PAGE_EXTENSIONS = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte"}
STATIC_HTML_EXTENSIONS = {".html", ".htm"}
DYNAMIC_PAGE_EXTENSIONS = {".tsx", ".jsx", ".vue", ".svelte"}

JSON_LD_RE = re.compile(
    r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.IGNORECASE | re.DOTALL,
)
TITLE_RE = re.compile(r"<title\b[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
HTML_LANG_RE = re.compile(r"<html\b[^>]*\blang\s*=\s*[\"'][^\"']+[\"']", re.IGNORECASE)
META_DESC_RE = re.compile(
    r"<meta\b[^>]*\bname\s*=\s*[\"']description[\"'][^>]*\bcontent\s*=\s*[\"'][^\"']+[\"']"
    r"|<meta\b[^>]*\bcontent\s*=\s*[\"'][^\"']+[\"'][^>]*\bname\s*=\s*[\"']description[\"']",
    re.IGNORECASE,
)
CANONICAL_RE = re.compile(
    r"<link\b[^>]*\brel\s*=\s*[\"']canonical[\"'][^>]*\bhref\s*=\s*[\"'][^\"']+[\"']"
    r"|<link\b[^>]*\bhref\s*=\s*[\"'][^\"']+[\"'][^>]*\brel\s*=\s*[\"']canonical[\"']",
    re.IGNORECASE,
)
H1_RE = re.compile(r"<h1\b[^>]*>.*?</h1>", re.IGNORECASE | re.DOTALL)
IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
IMG_ALT_RE = re.compile(r"\balt\s*=\s*[\"'][^\"']*[\"']", re.IGNORECASE)


def _read_bounded_text(path: Path) -> str | None:
    with path.open("rb") as f:
        data = f.read(MAX_READ_BYTES + 1)
    if len(data) > MAX_READ_BYTES:
        return None
    return data.decode("utf-8", errors="ignore")


def _strip_xml_ns(tag: str) -> str:
    return tag.split("}", 1)[-1].lower()


def _check_static_html(rel: str, text: str, findings: List[Dict[str, str]]) -> None:
    title_match = TITLE_RE.search(text)
    if not title_match or not title_match.group(1).strip():
        findings.append(
            {
                "check": "html_title",
                "status": "WARNING",
                "file": rel,
                "message": "Static HTML page is missing a non-empty <title> element.",
            }
        )
    if not META_DESC_RE.search(text):
        findings.append(
            {
                "check": "meta_description",
                "status": "WARNING",
                "file": rel,
                "message": "Static HTML page is missing a <meta name=\"description\"> tag.",
            }
        )
    if not CANONICAL_RE.search(text):
        findings.append(
            {
                "check": "canonical_link",
                "status": "WARNING",
                "file": rel,
                "message": "Static HTML page is missing a <link rel=\"canonical\"> tag.",
            }
        )
    if not HTML_LANG_RE.search(text):
        findings.append(
            {
                "check": "html_lang",
                "status": "WARNING",
                "file": rel,
                "message": "Static HTML page is missing a lang attribute on <html>.",
            }
        )
    if not H1_RE.search(text):
        findings.append(
            {
                "check": "heading_h1",
                "status": "WARNING",
                "file": rel,
                "message": "Static HTML page is missing an <h1> heading.",
            }
        )
    imgs = IMG_TAG_RE.findall(text)
    missing_alt = sum(1 for tag in imgs if not IMG_ALT_RE.search(tag))
    if missing_alt > 0:
        findings.append(
            {
                "check": "img_alt",
                "status": "WARNING",
                "file": rel,
                "message": f"Static HTML page has {missing_alt} <img> tag(s) missing an alt attribute.",
            }
        )


def run_seo_audit(root: Path) -> Dict[str, object]:
    resolved = root.resolve()
    if not resolved.exists() or not resolved.is_dir():
        raise ValueError(f"Invalid project root: {root}")

    stack = detect_stack.detect_stack(resolved)
    findings: List[Dict[str, str]] = []
    unavailable_checks: List[Dict[str, str]] = []
    page_files: List[str] = []
    robots_files: List[Path] = []
    sitemap_files: List[Path] = []
    dynamic_pages: List[str] = []

    for path in detect_stack._iter_safe_files(resolved):
        rel = path.relative_to(resolved).as_posix()
        name = path.name.lower()
        suffix = path.suffix.lower()
        if name == "robots.txt":
            robots_files.append(path)
        elif name == "sitemap.xml":
            sitemap_files.append(path)
        if suffix in PAGE_EXTENSIONS:
            page_files.append(rel)
            text = _read_bounded_text(path)
            if text is None:
                unavailable_checks.append(
                    {
                        "check": "oversized_file_skipped",
                        "status": "NOT TESTED",
                        "file": rel,
                        "message": f"File exceeds {MAX_READ_BYTES} byte read limit and was not analyzed.",
                    }
                )
                continue
            if suffix in STATIC_HTML_EXTENSIONS:
                _check_static_html(rel, text, findings)
            elif suffix in DYNAMIC_PAGE_EXTENSIONS:
                dynamic_pages.append(rel)

            for idx, match in enumerate(JSON_LD_RE.finditer(text), start=1):
                raw_json = match.group(1).strip()
                if not raw_json:
                    continue
                try:
                    json.loads(raw_json)
                except json.JSONDecodeError as exc:
                    findings.append(
                        {
                            "check": "json_ld_syntax",
                            "status": "FAIL",
                            "file": rel,
                            "message": f"Malformed JSON-LD block #{idx}: {exc.msg}",
                        }
                    )

    if dynamic_pages:
        unavailable_checks.append(
            {
                "check": "dynamic_page_metadata",
                "status": "NOT TESTED",
                "files": ", ".join(dynamic_pages[:10]),
                "message": "Dynamic framework page metadata (.tsx/.jsx/.vue/.svelte) requires rendered/runtime inspection and is not inferred statically.",
            }
        )

    for rpath in robots_files:
        rel = rpath.relative_to(resolved).as_posix()
        text = _read_bounded_text(rpath)
        if text is None:
            unavailable_checks.append(
                {
                    "check": "oversized_file_skipped",
                    "status": "NOT TESTED",
                    "file": rel,
                    "message": f"File exceeds {MAX_READ_BYTES} byte read limit and was not analyzed.",
                }
            )
            continue
        if "user-agent:" not in text.lower():
            findings.append(
                {
                    "check": "robots_txt_directives",
                    "status": "WARNING",
                    "file": rel,
                    "message": "robots.txt does not contain a User-agent directive (crawler guidance only, not access control).",
                }
            )

    for spath in sitemap_files:
        rel = spath.relative_to(resolved).as_posix()
        text = _read_bounded_text(spath)
        if text is None:
            unavailable_checks.append(
                {
                    "check": "oversized_file_skipped",
                    "status": "NOT TESTED",
                    "file": rel,
                    "message": f"File exceeds {MAX_READ_BYTES} byte read limit and was not analyzed.",
                }
            )
            continue
        try:
            root_el = ET.fromstring(text)
            root_tag = _strip_xml_ns(root_el.tag)
            if root_tag not in {"urlset", "sitemapindex"}:
                findings.append(
                    {
                        "check": "sitemap_xml_structure",
                        "status": "FAIL",
                        "file": rel,
                        "message": f"sitemap.xml root element <{root_tag}> is not <urlset> or <sitemapindex>.",
                    }
                )
        except ET.ParseError as exc:
            findings.append(
                {
                    "check": "sitemap_xml_syntax",
                    "status": "FAIL",
                    "file": rel,
                    "message": f"Malformed sitemap.xml: {exc}",
                }
            )

    return {
        "project_root": resolved.name or "project",
        "stack": stack,
        "page_files_discovered": page_files,
        "indexing_status": "Unknown / Not verified",
        "findings": findings,
        "unavailable_checks": unavailable_checks,
        "limitations": [
            "Local static audit only: live indexing status, Search Console data, and rendered DOM require online/runtime verification.",
            "Dynamic framework templates (.tsx/.jsx/.vue/.svelte) are not evaluated for rendered metadata.",
            "robots.txt is crawler guidance only and is never treated as a security or access-control boundary.",
        ],
    }


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Conservative local SEO & search-visibility static audit.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    try:
        report = run_seo_audit(args.root)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"SEO Audit: {report['project_root']}")
        print(f"Indexing Status: {report['indexing_status']}")
        print(f"Pages discovered: {len(report['page_files_discovered'])}")
        print(f"Findings: {len(report['findings'])}")
        for item in report["findings"]:
            print(f"- [{item['status']}] {item['file']}: {item['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
