#!/usr/bin/env python3
"""Offline unit tests for scripts/ui_quality_gate.py (read-only)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ui_quality_gate  # noqa: E402


class TestUiQualityGate(unittest.TestCase):
    def test_discovers_ui_framework_configs_and_reports_not_tested(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps({"dependencies": {"react": "^18.0.0", "next": "^14.0.0"}}),
                encoding="utf-8",
            )
            (root / "tailwind.config.ts").write_text("export default {};\n", encoding="utf-8")
            (root / "app").mkdir()
            (root / "app" / "page.tsx").write_text("export default function Page() { return null; }\n", encoding="utf-8")
            (root / ".env").write_text("SECRET=do_not_expose_123\n", encoding="utf-8")

            before = {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            res = ui_quality_gate.inventory_ui_quality(root)
            after = {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            self.assertEqual(before, after)

            serialized = json.dumps(res)
            self.assertNotIn("do_not_expose_123", serialized)
            self.assertIn("React", res["ui_frameworks"])
            self.assertIn("Next.js", res["ui_frameworks"])
            self.assertIn("Tailwind CSS", res["detected_configs"])
            self.assertIn("app", res["route_directories"])
            self.assertTrue(all(c["status"] in ("NOT TESTED", "UNAVAILABLE") for c in res["recommended_checks"]))

    def test_symlink_outside_root_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext = Path(outside) / "tailwind.config.js"
            ext.write_text("module.exports = {};\n", encoding="utf-8")
            root = Path(tmp)
            try:
                (root / "tailwind.config.js").symlink_to(ext)
            except OSError:
                self.skipTest("Symlink creation not permitted in this environment.")
            res = ui_quality_gate.inventory_ui_quality(root)
            self.assertEqual(res["detected_configs"], [])

    def test_invalid_root_exits_nonzero(self):
        with patch.object(sys, "argv", ["ui_quality_gate.py", "/nonexistent_dir_xyz_999"]):
            with self.assertRaises(SystemExit) as ctx:
                ui_quality_gate.main()
            self.assertEqual(ctx.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
