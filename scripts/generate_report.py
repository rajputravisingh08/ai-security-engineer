#!/usr/bin/env python3
"""Render structured security & resource JSON findings into Markdown."""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

ALLOWED_STATUSES = {
    "PASS",
    "FAIL",
    "WARNING",
    "FIXED",
    "PARTIAL",
    "NOT TESTED",
    "BLOCKED",
    "NEEDS APPROVAL",
    "FALSE POSITIVE",
}

SECRET_RE = re.compile(
    r"(?i)(api[_-]?key|secret|token|password|passwd|authorization|bearer)\s*[:=]\s*['\"]?[^\s'\";]+['\"]?"
)


def sanitize_text(value: Any) -> str:
    """Redact secrets and escape Markdown/HTML characters."""
    text = str(value)
    text = SECRET_RE.sub(r"\1=[REDACTED]", text)
    text = text.replace("<", "&lt;").replace(">", "&gt;").replace("`", "\\`")
    return text


def validate_report_data(data: Any) -> None:
    if not isinstance(data, dict):
        raise ValueError("Report input must be a JSON object.")
    for req in ("project_name", "scope", "findings"):
        if req not in data:
            raise ValueError(f"Missing required field: {req}")
    if not isinstance(data["findings"], list):
        raise ValueError("'findings' must be a list.")
    for item in data["findings"]:
        if not isinstance(item, dict):
            raise ValueError("Each finding must be an object.")
        status = item.get("status")
        if status not in ALLOWED_STATUSES:
            raise ValueError(f"Unsupported status: {status}")


def render_markdown(data: Dict[str, Any]) -> str:
    validate_report_data(data)
    findings: List[Dict[str, Any]] = data["findings"]
    metrics: Dict[str, Any] = data.get("metrics", {})

    lines = [
        "# Security & Resource Assessment Report",
        "",
        "## 1. Project Information",
        f"- **Project Name:** {sanitize_text(data['project_name'])}",
        f"- **Testing Scope:** {sanitize_text(data['scope'])}",
        f"- **Technology Stack:** {sanitize_text(data.get('stack', 'Not specified'))}",
        "",
        "## 2. Findings",
        "",
    ]

    if not findings:
        lines.append("- No findings recorded.")
    else:
        for f in findings:
            fid = sanitize_text(f.get("id", "FINDING"))
            title = sanitize_text(f.get("title", f.get("summary", "Untitled")))
            sev = sanitize_text(f.get("severity", "Informational"))
            status = f["status"]
            loc = sanitize_text(f.get("location", "N/A"))
            lines.append(f"- **{fid}** [{status}] ({sev}) `{loc}`: {title}")

    lines.extend(["", "## 3. Metrics", ""])
    for state in ("measured", "estimated", "unavailable"):
        lines.append(f"### {state.capitalize()}")
        items = metrics.get(state, [])
        if not items:
            lines.append("- None.")
        else:
            for m in items:
                lines.append(f"- {sanitize_text(m)}")

    lines.extend(["", "## 4. Limitations & Not Tested", ""])
    for lim in data.get("limitations", ["None specified."]):
        lines.append(f"- {sanitize_text(lim)}")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Markdown security report from JSON.")
    parser.add_argument("--input", required=True, help="Path to structured JSON findings file.")
    parser.add_argument("--output", help="Optional output Markdown path (defaults to stdout).")
    parser.add_argument("--force", action="store_true", help="Allow overwriting an existing output file.")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.is_file():
        print(json.dumps({"error": f"Input file not found: {args.input}"}), file=sys.stderr)
        sys.exit(1)

    try:
        data = json.loads(in_path.read_text(encoding="utf-8"))
        md = render_markdown(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        sys.exit(1)

    if args.output:
        out_path = Path(args.output)
        if out_path.exists() and not args.force:
            print(json.dumps({"error": f"Output file exists (use --force to overwrite): {args.output}"}), file=sys.stderr)
            sys.exit(1)
        out_path.write_text(md, encoding="utf-8")
    else:
        print(md)


if __name__ == "__main__":
    main()
