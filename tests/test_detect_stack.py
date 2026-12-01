#!/usr/bin/env python3
"""Unit tests for scripts/detect_stack.py (read-only, no network/subprocesses)."""

import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import detect_stack  # noqa: E402
from provider_registry import DetectionEvidence, ProviderRegistry  # noqa: E402


class TestDetectStack(unittest.TestCase):
    def test_preserves_existing_fields_and_multi_stack_providers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps({"dependencies": {"express": "^4.18.0", "pg": "^8.11.0", "@aws-sdk/client-s3": "^3.0.0"}}),
                encoding="utf-8",
            )
            (root / "cloudflare-cache.json").write_text('{"rules": []}\n', encoding="utf-8")
            (root / "app.ts").write_text("console.log('hi');\n", encoding="utf-8")

            stack = detect_stack.detect_stack(root)
            for key in ("languages", "manifests", "frameworks", "databases", "cloud_infra"):
                self.assertIn(key, stack)
                self.assertIsInstance(stack[key], list)

            self.assertIn("TypeScript", stack["languages"])
            self.assertIn("Express", stack["frameworks"])
            self.assertIn("PostgreSQL", stack["databases"])

            reg = detect_stack.build_default_registry()
            reports = [r for r in reg.evaluate_all(root, {}) if r.evidence]
            ids = {r.provider_id for r in reports}
            self.assertIn("postgresql", ids)
            self.assertIn("aws_s3", ids)
            self.assertIn("cloudflare_cdn", ids)

    def test_incidental_pg_substring_does_not_trigger_postgres(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "requirements.txt").write_text("upgrade-helper==1.0.0\n", encoding="utf-8")
            (root / "package.json").write_text(json.dumps({"dependencies": {"pg-helper-unrelated": "1.0.0"}}), encoding="utf-8")
            stack = detect_stack.detect_stack(root)
            self.assertNotIn("PostgreSQL", stack["databases"])
            ev = detect_stack.PostgresAdapter().detect(root)
            self.assertEqual(ev, [])

    def test_headers_alone_and_wrangler_only_do_not_trigger_cloudflare_cdn(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "_headers").write_text("/*\n  Cache-Control: public\n", encoding="utf-8")
            self.assertEqual(detect_stack.CloudflareCdnAdapter().detect(root), [])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "wrangler.toml").write_text('name = "worker-only"\n', encoding="utf-8")
            self.assertEqual(detect_stack.CloudflareCdnAdapter().detect(root), [])

    def test_ignored_dirs_and_malformed_json_handled_safely(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            nm = root / "node_modules" / "pkg"
            nm.mkdir(parents=True)
            (nm / "index.js").write_text("ignored", encoding="utf-8")
            (root / "package.json").write_text("{bad json", encoding="utf-8")

            stack = detect_stack.detect_stack(root)
            self.assertEqual(stack["languages"], [])
            self.assertEqual(stack["frameworks"], [])

    def test_consistent_python_req_operators_and_unhandled_db_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "requirements.txt").write_text("psycopg~=3.1.0\npymysql>=1.1.0\n", encoding="utf-8")
            stack = detect_stack.detect_stack(root)
            self.assertIn("PostgreSQL", stack["databases"])
            self.assertIn("MySQL", stack["databases"])
            ev = detect_stack.PostgresAdapter().detect(root)
            self.assertEqual(len(ev), 1)
            reg = detect_stack.build_default_registry()
            reports = [r for r in reg.evaluate_all(root, {}) if r.evidence]
            unknown = detect_stack.collect_unknown_providers(root, stack, reports)
            unknown_ids = {u["provider_id"] for u in unknown}
            self.assertIn("mysql", unknown_ids)
            self.assertNotIn("postgresql", unknown_ids)
            mysql_rec = next(u for u in unknown if u["provider_id"] == "mysql")
            self.assertEqual(mysql_rec["capability_state"], "UNSUPPORTED")
            self.assertEqual(mysql_rec["evidence"][0]["source_path"], "requirements.txt")
            self.assertEqual(mysql_rec["evidence"][0]["matched_pattern"], "pymysql")

    def test_cli_json_unknown_provider_manifest_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "requirements.txt").write_text("psycopg~=3.1.0\npymysql>=1.1.0\n", encoding="utf-8")
            buf = io.StringIO()
            with patch.object(sys, "argv", ["detect_stack.py", str(root)]), patch.object(sys, "stdout", buf):
                detect_stack.main()
            payload = json.loads(buf.getvalue())
            unknown_ids = {u["provider_id"] for u in payload["unknown_or_ambiguous_providers"]}
            self.assertIn("mysql", unknown_ids)
            self.assertNotIn("postgresql", unknown_ids)
            mysql_rec = next(u for u in payload["unknown_or_ambiguous_providers"] if u["provider_id"] == "mysql")
            self.assertEqual(mysql_rec["capability_state"], "UNSUPPORTED")
            self.assertEqual(mysql_rec["evidence"][0]["source_path"], "requirements.txt")
            self.assertEqual(mysql_rec["evidence"][0]["matched_pattern"], "pymysql")
            self.assertEqual(mysql_rec["evidence"][0]["confidence"], "high")
            self.assertTrue(bool(mysql_rec["evidence"][0]["rationale"]))
            self.assertEqual(mysql_rec["credential_state"], "UNKNOWN")
            self.assertNotIn("tested", mysql_rec["evidence"][0]["rationale"].lower())

    def test_supabase_unknown_provider_has_config_evidence_without_test_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / "supabase" / "config.toml"
            config.parent.mkdir()
            config.write_text("project_id = 'local-fixture'\n", encoding="utf-8")
            buf = io.StringIO()
            with patch.object(sys, "argv", ["detect_stack.py", str(root)]), patch.object(sys, "stdout", buf):
                detect_stack.main()
            payload = json.loads(buf.getvalue())
            record = next(
                item for item in payload["unknown_or_ambiguous_providers"]
                if item["provider_id"] == "supabase"
            )
            self.assertEqual(record["capability_state"], "UNSUPPORTED")
            self.assertEqual(record["evidence"][0]["source_path"], "supabase/config.toml")
            self.assertEqual(record["evidence"][0]["matched_pattern"], "supabase/config.toml")
            self.assertEqual(record["evidence"][0]["confidence"], "high")
            self.assertIn("not run", record["evidence"][0]["rationale"].lower())

    def test_unknown_provider_factory_rejects_missing_or_unsafe_evidence(self):
        invalid_evidence = (
            [],
            [DetectionEvidence("../outside/requirements.txt", "pymysql", "high", "manifest match")],
            [DetectionEvidence("C:outside\\requirements.txt", "pymysql", "high", "manifest match")],
            [DetectionEvidence("requirements.txt", "pymysql", "certain", "manifest match")],
            [DetectionEvidence("requirements.txt", "", "high", "manifest match")],
        )
        for evidence in invalid_evidence:
            with self.subTest(evidence=evidence):
                with self.assertRaises(ValueError):
                    ProviderRegistry.unknown_or_ambiguous("mysql", "database", evidence)

    def test_unknown_provider_factory_accepts_root_relative_manifest_evidence(self):
        evidence = [DetectionEvidence("requirements.txt", "pymysql", "high", "Exact package marker.")]
        report = ProviderRegistry.unknown_or_ambiguous("mysql", "database", evidence)
        self.assertEqual(report.capability_state.value, "UNSUPPORTED")
        self.assertEqual(report.evidence, evidence)
        self.assertEqual(report.credential_state.value, "UNKNOWN")

    def test_symlink_outside_root_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_file = Path(outside) / "ext.py"
            ext_file.write_text("print('outside')\n", encoding="utf-8")
            link = Path(tmp) / "link.py"
            try:
                link.symlink_to(ext_file)
            except OSError:
                self.skipTest("Symlink creation not permitted in this environment.")
            stack = detect_stack.detect_stack(Path(tmp))
            self.assertEqual(stack["languages"], [])

    def test_invalid_root_exits_nonzero(self):
        with patch.object(sys, "argv", ["detect_stack.py", "/nonexistent_dir_xyz_999"]):
            with self.assertRaises(SystemExit) as ctx:
                detect_stack.main()
            self.assertEqual(ctx.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
