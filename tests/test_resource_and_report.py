#!/usr/bin/env python3
"""Offline unit tests for scripts/resource_audit.py and scripts/generate_report.py."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import generate_report  # noqa: E402
import resource_audit  # noqa: E402


class TestResourceAndReport(unittest.TestCase):
    def test_resource_audit_readonly_and_detects_patterns(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.ts").write_text(
                "getDocs(collection(db, 'items'));\n"
                "onSnapshot(q, () => {});\n"
                "deleteObject(ref);\n",
                encoding="utf-8",
            )
            before = {p.name: p.read_bytes() for p in root.iterdir()}
            res = resource_audit.run_resource_audit(root)
            after = {p.name: p.read_bytes() for p in root.iterdir()}
            self.assertEqual(before, after)

            cats = {f["category"] for f in res["findings"]}
            self.assertIn("data_loading", cats)
            self.assertIn("listener_lifecycle", cats)
            self.assertIn("storage_deletion", cats)
            self.assertEqual(res["metrics"]["measured"], [])
            self.assertTrue(len(res["metrics"]["estimated"]) >= 1)
            self.assertTrue(len(res["metrics"]["unavailable"]) >= 1)

    def test_resource_audit_listener_with_unsubscribe_not_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "clean.ts").write_text(
                "const unsub = onSnapshot(q, () => {});\n"
                "return () => unsub();\n",
                encoding="utf-8",
            )
            res = resource_audit.run_resource_audit(root)
            self.assertFalse(any(f["category"] == "listener_lifecycle" for f in res["findings"]))

    def test_resource_audit_invalid_root_exits_nonzero(self):
        with patch.object(sys, "argv", ["resource_audit.py", "/nonexistent_dir_xyz_999"]):
            with self.assertRaises(SystemExit) as ctx:
                resource_audit.main()
            self.assertEqual(ctx.exception.code, 1)

    def test_generate_report_statuses_escaping_and_redaction(self):
        data = {
            "project_name": "demo<script>",
            "scope": "local",
            "findings": [
                {
                    "id": "SEC-1",
                    "title": "Token leak token=super_secret_123",
                    "severity": "High",
                    "status": "WARNING",
                    "location": "app.ts:1",
                }
            ],
            "metrics": {
                "measured": [],
                "estimated": [{"name": "reads", "value": 1, "units": "sites", "scope": "static", "assumptions": "a", "method": "regex"}],
                "unavailable": [{"name": "billing", "reason": "NOT TESTED"}],
            },
            "limitations": ["Static only."],
        }
        md = generate_report.render_markdown(data)
        self.assertIn("&lt;script&gt;", md)
        self.assertNotIn("super_secret_123", md)
        self.assertIn("[WARNING]", md)
        self.assertIn("### Estimated", md)
        self.assertIn("### Unavailable", md)

    def test_generate_report_rejects_unsupported_status(self):
        bad = {"project_name": "x", "scope": "local", "findings": [{"status": "BOGUS"}]}
        with self.assertRaises(ValueError):
            generate_report.render_markdown(bad)

    def test_generate_report_refuses_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            in_file = root / "in.json"
            out_file = root / "out.md"
            in_file.write_text(json.dumps({"project_name": "p", "scope": "local", "findings": []}), encoding="utf-8")
            out_file.write_text("existing", encoding="utf-8")

            with patch.object(sys, "argv", ["generate_report.py", "--input", str(in_file), "--output", str(out_file)]):
                with self.assertRaises(SystemExit) as ctx:
                    generate_report.main()
                self.assertEqual(ctx.exception.code, 1)
            self.assertEqual(out_file.read_text(encoding="utf-8"), "existing")

            with patch.object(sys, "argv", ["generate_report.py", "--input", str(in_file), "--output", str(out_file), "--force"]):
                generate_report.main()
            self.assertIn("# Security & Resource Assessment Report", out_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
