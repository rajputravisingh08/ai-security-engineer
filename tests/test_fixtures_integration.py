#!/usr/bin/env python3
"""Offline integration tests for Phase 6 fixtures (never executes fixture code)."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT / "scripts"))

import detect_stack  # noqa: E402
import resource_audit  # noqa: E402
import seo_audit  # noqa: E402
import structure_validator  # noqa: E402
import ui_quality_gate  # noqa: E402


class TestFixturesIntegration(unittest.TestCase):
    def _copy_fixture(self, name: str, tmp: str) -> Path:
        dest = Path(tmp) / name
        shutil.copytree(FIXTURES / name, dest)
        return dest

    def test_express_idor_sqli_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = self._copy_fixture("express-idor-sqli", tmp)
            stack = detect_stack.detect_stack(fx)
            self.assertIn("JavaScript", stack["languages"])
            self.assertIn("Node.js", stack["manifests"])
            self.assertIn("Express", stack["frameworks"])
            self.assertIn("PostgreSQL", stack["databases"])

            struct = structure_validator.validate_structure(fx)
            self.assertEqual(struct["project_root"], "express-idor-sqli")

            res = resource_audit.run_resource_audit(fx)
            self.assertTrue(any(f["category"] == "data_loading" for f in res["findings"]))

            ui = ui_quality_gate.inventory_ui_quality(fx)
            self.assertEqual(ui["ui_frameworks"], [])
            self.assertTrue(all(c["status"] in ("NOT TESTED", "UNAVAILABLE") for c in ui["recommended_checks"]))

    def test_fastapi_auth_bypass_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = self._copy_fixture("fastapi-auth-bypass", tmp)
            stack = detect_stack.detect_stack(fx)
            self.assertIn("Python", stack["languages"])
            self.assertIn("Python (pip)", stack["manifests"])
            self.assertIn("FastAPI", stack["frameworks"])

            struct = structure_validator.validate_structure(fx)
            self.assertEqual(struct["project_root"], "fastapi-auth-bypass")

            res = resource_audit.run_resource_audit(fx)
            self.assertEqual(res["project_root"], "fastapi-auth-bypass")

            ui = ui_quality_gate.inventory_ui_quality(fx)
            self.assertTrue(all(c["status"] in ("NOT TESTED", "UNAVAILABLE") for c in ui["recommended_checks"]))

    def test_firebase_open_rules_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = self._copy_fixture("firebase-open-rules", tmp)
            stack = detect_stack.detect_stack(fx)
            self.assertIn("Firebase", stack["cloud_infra"])
            self.assertIn("Firebase Firestore/RTDB", stack["databases"])

            ev = detect_stack.FirebaseAdapter().detect(fx)
            self.assertTrue(len(ev) >= 2)

            struct = structure_validator.validate_structure(fx)
            self.assertEqual(struct["project_root"], "firebase-open-rules")

            ui = ui_quality_gate.inventory_ui_quality(fx)
            self.assertTrue(all(c["status"] in ("NOT TESTED", "UNAVAILABLE") for c in ui["recommended_checks"]))

    def test_seo_visibility_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = self._copy_fixture("seo-visibility", tmp)
            stack = detect_stack.detect_stack(fx)
            self.assertIn("TypeScript", stack["languages"])
            self.assertIn("Next.js", stack["frameworks"])
            self.assertIn("React", stack["frameworks"])

            struct = structure_validator.validate_structure(fx)
            self.assertEqual(struct["project_root"], "seo-visibility")

            res = resource_audit.run_resource_audit(fx)
            self.assertEqual(res["project_root"], "seo-visibility")

            ui = ui_quality_gate.inventory_ui_quality(fx)
            self.assertIn("Next.js", ui["ui_frameworks"])
            self.assertIn("app", ui["route_directories"])
            self.assertTrue(all(c["status"] in ("NOT TESTED", "UNAVAILABLE") for c in ui["recommended_checks"]))

            seo = seo_audit.run_seo_audit(fx)
            self.assertEqual(seo["indexing_status"], "Unknown / Not verified")
            self.assertIn("app/page.tsx", seo["page_files_discovered"])
            self.assertEqual(seo["findings"], [])


if __name__ == "__main__":
    unittest.main()
