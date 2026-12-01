import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import setup_repository  # noqa: E402


class TestSetupRepository(unittest.TestCase):
    def test_inspect_reads_env_example_names_only_without_secret_leak(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            secret = "SUPER_SECRET_LIVE_VALUE_98765"
            (root / ".env").write_text(f"API_SECRET={secret}\n", encoding="utf-8")
            (root / ".env.example").write_text("PUBLIC_URL=\nAPI_SECRET=\n", encoding="utf-8")
            (root / "package.json").write_text(
                json.dumps({"name": "demo", "dependencies": {"next": "14.0.0"}, "scripts": {"test": "jest", "build": "next build"}}),
                encoding="utf-8",
            )
            report = setup_repository.inspect_repository(root)
            serialized = json.dumps(report)
            self.assertNotIn(secret, serialized)
            self.assertNotIn(str(root.resolve()), serialized)
            self.assertEqual(report["env_var_names"], ["API_SECRET", "PUBLIC_URL"])
            self.assertIn("npm test", report["build_and_test_commands"]["test"])
            self.assertIn("npm run build", report["build_and_test_commands"]["build"])

    def test_write_setup_is_idempotent_and_never_overwrites_existing_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# Custom User Rules\nDo not overwrite me.\n", encoding="utf-8")
            (root / "app.py").write_text("print('hi')\n", encoding="utf-8")
            first = setup_repository.write_setup_files(root, agent="canonical")
            self.assertEqual(sorted(first["created_files"]), ["SETUP_PLAN.md", "SETUP_REPORT.md"])
            self.assertEqual(first["skipped_existing_files"], ["AGENTS.md"])
            self.assertIn("Do not overwrite me.", (root / "AGENTS.md").read_text(encoding="utf-8"))

            second = setup_repository.write_setup_files(root, agent="canonical")
            self.assertEqual(second["created_files"], [])
            self.assertEqual(sorted(second["skipped_existing_files"]), ["AGENTS.md", "SETUP_PLAN.md", "SETUP_REPORT.md"])

    def test_outside_symlink_not_followed_and_invalid_root_returns_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_root, tempfile.TemporaryDirectory() as tmp_out:
            root = Path(tmp_root)
            outside = Path(tmp_out) / ".env.example"
            outside.write_text("OUTSIDE_SECRET_VAR=1\n", encoding="utf-8")
            try:
                os.symlink(outside, root / ".env.example")
            except OSError as exc:
                self.skipTest(f"Symlinks not supported: {exc}")
            report = setup_repository.inspect_repository(root)
            self.assertNotIn("OUTSIDE_SECRET_VAR", report["env_var_names"])

        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(setup_repository.main(["--root", str(Path(tmp) / "missing")]), 2)


if __name__ == "__main__":
    unittest.main()
