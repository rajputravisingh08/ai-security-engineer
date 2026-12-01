#!/usr/bin/env python3
"""Offline unit tests for scripts/run_scanners.py (all subprocesses mocked)."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_scanners  # noqa: E402


class TestRunScanners(unittest.TestCase):
    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/gitleaks")
    def test_inventory_and_dry_run_never_invoke_subprocess(self, _mock_which, mock_run):
        inv = run_scanners.get_inventory()
        self.assertIn("gitleaks", inv)
        with tempfile.TemporaryDirectory() as tmp:
            res = run_scanners.run_tool("gitleaks", tmp, dry_run=True)
            self.assertEqual(res["status"], "skipped")
            self.assertTrue(res["dry_run"])
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value=None)
    def test_missing_and_unknown_tools_do_not_execute(self, _mock_which, mock_run):
        self.assertEqual(run_scanners.run_tool("gitleaks", ".", dry_run=False)["status"], "unavailable")
        self.assertEqual(run_scanners.run_tool("nonexistent", ".", dry_run=False)["status"], "skipped")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/gitleaks")
    def test_invalid_local_path_does_not_execute(self, _mock_which, mock_run):
        res = run_scanners.run_tool("gitleaks", "/nonexistent_path_xyz_123", dry_run=False)
        self.assertEqual(res["status"], "skipped")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/zap.sh")
    def test_malformed_url_and_mismatch_blocked(self, _mock_which, mock_run):
        r1 = run_scanners.run_tool(
            "owasp_zap", "ftp://bad", dry_run=False, network_authorized=True,
            authorized_target="ftp://bad", scope="local"
        )
        self.assertIn(r1["status"], ("skipped", "blocked"))

        r2 = run_scanners.run_tool(
            "owasp_zap", "http://localhost:3000", dry_run=False, network_authorized=True,
            authorized_target="http://localhost:8080", scope="local"
        )
        self.assertIn(r2["status"], ("skipped", "blocked"))
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/gitleaks")
    def test_production_without_approval_blocked(self, _mock_which, mock_run):
        with tempfile.TemporaryDirectory() as tmp:
            res = run_scanners.run_tool("gitleaks", tmp, dry_run=False, target_env="production")
            self.assertEqual(res["status"], "blocked")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/npm")
    def test_network_capable_without_network_auth_blocked(self, _mock_which, mock_run):
        with tempfile.TemporaryDirectory() as tmp:
            res = run_scanners.run_tool("npm_audit", tmp, dry_run=False, network_authorized=False)
            self.assertEqual(res["status"], "blocked")
        mock_run.assert_not_called()

    @patch("run_scanners.shutil.which", return_value="/usr/bin/npm")
    def test_npm_audit_command_builder_uses_cwd_not_target_arg(self, _mock_which):
        with tempfile.TemporaryDirectory() as tmp:
            cmd, cwd, err = run_scanners.build_tool_command("npm_audit", "/usr/bin/npm", tmp)
            self.assertIsNone(err)
            self.assertEqual(cmd, ["/usr/bin/npm", "audit", "--json"])
            self.assertEqual(cwd, str(Path(tmp).resolve()))

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/mobsf")
    def test_unsupported_recipe_skipped(self, _mock_which, mock_run):
        res = run_scanners.run_tool("mobsf", ".", dry_run=False)
        self.assertEqual(res["status"], "skipped")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    def test_invalid_timeout_blocked(self, mock_run):
        self.assertEqual(run_scanners.run_tool("gitleaks", ".", dry_run=False, timeout_sec=0)["status"], "blocked")
        self.assertEqual(run_scanners.run_tool("gitleaks", ".", dry_run=False, timeout_sec=9999)["status"], "blocked")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/gitleaks")
    def test_redaction_of_urls_and_output(self, _mock_which, mock_run):
        mock_run.return_value = MagicMock(
            returncode=1,
            stdout="https://admin:s3cr3t@example.com/cb?token=abc123&ok=1",
            stderr="Authorization: Bearer my_jwt_token_value",
        )
        with tempfile.TemporaryDirectory() as tmp:
            res = run_scanners.run_tool("gitleaks", tmp, dry_run=False)
            self.assertEqual(res["status"], "failed")
            self.assertNotIn("s3cr3t", res["stdout"])
            self.assertNotIn("abc123", res["stdout"])
            self.assertNotIn("my_jwt_token_value", res["stderr"])

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/firebase")
    def test_firebase_emulator_always_fails_closed(self, _mock_which, mock_run):
        with tempfile.TemporaryDirectory() as tmp:
            res = run_scanners.run_tool(
                "firebase_emulator", tmp, dry_run=False,
                emulator_config="firebase.json", emulator_test_cmd="npm test && rm -rf /"
            )
            self.assertEqual(res["status"], "skipped")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/playwright")
    def test_playwright_fails_closed_without_target_bound_design(self, _mock_which, mock_run):
        res = run_scanners.run_tool(
            "playwright", "http://localhost:3000", dry_run=False,
            network_authorized=True, authorized_target="http://localhost:3000", scope="local"
        )
        self.assertEqual(res["status"], "skipped")
        mock_run.assert_not_called()

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.shutil.which", return_value="/usr/bin/nuclei")
    def test_zap_and_nuclei_fail_closed_without_safe_profile(self, _mock_which, mock_run):
        for tool in ("owasp_zap", "nuclei"):
            res = run_scanners.run_tool(
                tool, "http://localhost:3000", dry_run=False,
                network_authorized=True, authorized_target="http://localhost:3000", scope="local"
            )
            self.assertEqual(res["status"], "skipped")
        mock_run.assert_not_called()

    def test_validate_url_handles_invalid_port_and_malformed_ipv6(self):
        ok1, _ = run_scanners.validate_url("http://localhost:99999/test")
        self.assertFalse(ok1)
        ok2, _ = run_scanners.validate_url("http://[::1/test")
        self.assertFalse(ok2)
        ok3, _ = run_scanners.validate_url("https://example.com/cb?token=secret123")
        self.assertFalse(ok3)

    def test_url_normalization_includes_query_string(self):
        k1 = run_scanners._normalize_url_key("http://localhost:3000/search?q=1")
        k2 = run_scanners._normalize_url_key("http://localhost:3000/search?q=2")
        self.assertNotEqual(k1, k2)

    @patch("run_scanners.subprocess.run")
    @patch("run_scanners.build_tool_command", return_value=(["/usr/bin/nuclei", "-u", "https://staging.example.com"], None, None))
    @patch("run_scanners.shutil.which", return_value="/usr/bin/nuclei")
    def test_run_tool_authorization_gates_with_patched_dynamic_tool(self, _mock_which, mock_builder, mock_run):
        patched_spec = run_scanners.ToolSpec("nuclei", ["nuclei"], "network_dynamic", True, True)
        with patch.dict(run_scanners.TOOL_CATALOG, {"nuclei": patched_spec}):
            # 1. Malformed URLs
            for bad_url in ("ftp://bad", "http://localhost:99999/a", "http://[::1/a"):
                res = run_scanners.run_tool(
                    "nuclei", bad_url, dry_run=False,
                    network_authorized=True, authorized_target=bad_url, scope="local"
                )
                self.assertEqual(res["status"], "blocked")

            # 2. Target / authorized_target mismatches (scheme, host, port, path, query)
            mismatches = [
                ("http://localhost:3000/a", "https://localhost:3000/a"),
                ("http://localhost:3000/a", "http://127.0.0.1:3000/a"),
                ("http://localhost:3000/a", "http://localhost:8080/a"),
                ("http://localhost:3000/a", "http://localhost:3000/b"),
                ("http://localhost:3000/a?q=1", "http://localhost:3000/a?q=2"),
            ]
            for target, auth in mismatches:
                res = run_scanners.run_tool(
                    "nuclei", target, dry_run=False,
                    network_authorized=True, authorized_target=auth, scope="local"
                )
                self.assertEqual(res["status"], "blocked")

            # 3. Credential-bearing query parameter
            res = run_scanners.run_tool(
                "nuclei", "https://staging.example.com?token=secret123", dry_run=False,
                target_env="staging", network_authorized=True,
                authorized_target="https://staging.example.com?token=secret123", scope="staging"
            )
            self.assertEqual(res["status"], "blocked")

            # 4. Non-loopback URL with target_env="local"
            res = run_scanners.run_tool(
                "nuclei", "https://example.com", dry_run=False,
                target_env="local", network_authorized=True,
                authorized_target="https://example.com", scope="external"
            )
            self.assertEqual(res["status"], "blocked")

            # 5. Non-loopback URL without explicit target_env
            res = run_scanners.run_tool(
                "nuclei", "https://example.com", dry_run=False,
                network_authorized=True, authorized_target="https://example.com", scope="external"
            )
            self.assertEqual(res["status"], "blocked")

            # 6. Production URL without production_authorized
            res = run_scanners.run_tool(
                "nuclei", "https://app.example.com", dry_run=False,
                target_env="production", network_authorized=True,
                authorized_target="https://app.example.com", scope="prod"
            )
            self.assertEqual(res["status"], "blocked")

            # 7. Network-capable execution without network_authorized
            res = run_scanners.run_tool(
                "nuclei", "https://staging.example.com", dry_run=False,
                target_env="staging", network_authorized=False,
                authorized_target="https://staging.example.com", scope="staging"
            )
            self.assertEqual(res["status"], "blocked")

            mock_builder.assert_not_called()
            mock_run.assert_not_called()

            # 8. Authorized staging dry-run reaches builder but never invokes subprocess.run
            res = run_scanners.run_tool(
                "nuclei", "https://staging.example.com/app", dry_run=True,
                target_env="staging", network_authorized=True,
                authorized_target="https://staging.example.com/app", scope="staging"
            )
            self.assertEqual(res["status"], "skipped")
            self.assertTrue(res["dry_run"])
            mock_builder.assert_called_once()
            mock_run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
