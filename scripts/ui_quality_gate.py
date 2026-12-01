#!/usr/bin/env python3
"""Read-only UI quality-gate inventory and planning tool (no execution mode)."""

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Set

sys.path.insert(0, str(Path(__file__).resolve().parent))
import detect_stack  # noqa: E402

MAX_READ_BYTES = 256 * 1024
UI_FRAMEWORKS: Set[str] = {"React", "Next.js", "Vue", "Angular", "Flutter/Dart", "React Native"}
ROUTE_MARKERS: Set[str] = {"pages", "app", "routes", "screens", "views"}
CONFIG_MARKERS: Dict[str, str] = {
    "tailwind.config.js": "Tailwind CSS",
    "tailwind.config.ts": "Tailwind CSS",
    "tsconfig.json": "TypeScript",
    ".eslintrc.json": "ESLint",
    "eslint.config.js": "ESLint",
    "playwright.config.ts": "Playwright",
    "playwright.config.js": "Playwright",
}
UI_TOOLS: List[str] = ["playwright", "npx", "npm", "flutter"]


def inventory_ui_quality(root: Path) -> Dict[str, object]:
    resolved = root.resolve()
    stack = detect_stack.detect_stack(resolved)
    ui_frameworks = [fw for fw in stack["frameworks"] if fw in UI_FRAMEWORKS]
    if "Flutter/Dart" in stack["manifests"] and "Flutter/Dart" not in ui_frameworks:
        ui_frameworks.append("Flutter/Dart")

    route_dirs: Set[str] = set()
    configs: Set[str] = set()
    for f in detect_stack._iter_safe_files(resolved):
        if f.name in CONFIG_MARKERS:
            configs.add(CONFIG_MARKERS[f.name])
        for part in f.parts:
            if part.lower() in ROUTE_MARKERS:
                route_dirs.add(part)

    tools = {t: shutil.which(t) is not None for t in UI_TOOLS}
    pw_ready = tools.get("playwright", False) or "Playwright" in configs

    recommended_checks = [
        {
            "check": "responsive_layout_and_overflow",
            "status": "NOT TESTED" if pw_ready else "UNAVAILABLE",
            "reason": "Inventory only; runtime viewport checks require executing project tests.",
        },
        {
            "check": "accessibility_keyboard_and_labels",
            "status": "NOT TESTED",
            "reason": "Inventory/planning does not establish WCAG conformance or runtime accessibility.",
        },
        {
            "check": "interaction_and_duplicate_submit",
            "status": "NOT TESTED",
            "reason": "Inventory only; interaction tests require running the app or test suite.",
        },
    ]

    return {
        "project_root": resolved.name,
        "ui_frameworks": sorted(ui_frameworks),
        "route_directories": sorted(route_dirs),
        "detected_configs": sorted(configs),
        "available_tools": tools,
        "recommended_checks": recommended_checks,
        "limitations": [
            "Read-only inventory/planning only; does not execute target-project code, browsers, or tests.",
            "Symlinks, out-of-root paths, ignored directories, and files > 256 KB are skipped.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Read-only UI quality-gate inventory and planning tool."
    )
    parser.add_argument("path", nargs="?", default=".", help="Project root directory (default: current directory)")
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"Invalid or non-directory project root: {args.path}"}), file=sys.stderr)
        sys.exit(1)

    print(json.dumps(inventory_ui_quality(root), indent=2))


if __name__ == "__main__":
    main()
