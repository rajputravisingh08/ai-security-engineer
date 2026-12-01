#!/usr/bin/env python3
"""Unit tests for scripts/structure_validator.py (read-only)."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import structure_validator  # noqa: E402


class TestStructureValidator(unittest.TestCase):
    def test_secret_file_covered_by_gitignore_passes_without_printing_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".env").write_text("API_SECRET=super_secret_value_123\n", encoding="utf-8")
            (root / ".gitignore").write_text(".env\n", encoding="utf-8")

            res = structure_validator.validate_structure(root)
            serialized = json.dumps(res)
            self.assertNotIn("super_secret_value_123", serialized)
            sec = [f for f in res["findings"] if f["check"] == "secret_file_exposure"]
            self.assertEqual(len(sec), 1)
            self.assertEqual(sec[0]["status"], "PASS")
            self.assertTrue(any(f["check"] == "git_tracking_status" and f["status"] == "NOT TESTED" for f in res["findings"]))

    def test_uncovered_secret_file_warns_and_skips_duplicate_hashing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".env").write_text("SECRET=abc\n", encoding="utf-8")
            (root / ".env.local").write_text("SECRET=abc\n", encoding="utf-8")

            res = structure_validator.validate_structure(root)
            sec = [f for f in res["findings"] if f["check"] == "secret_file_exposure"]
            self.assertTrue(all(f["status"] == "WARNING" for f in sec))
            self.assertFalse(any(f["check"] == "duplicate_file_content" for f in res["findings"]))

    def test_unusual_public_file_and_duplicates_detected_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pub = root / "public"
            pub.mkdir()
            (pub / "dump.sql").write_text("SELECT 1;\n", encoding="utf-8")
            (root / "a.txt").write_text("duplicate content\n", encoding="utf-8")
            (root / "b.txt").write_text("duplicate content\n", encoding="utf-8")

            res = structure_validator.validate_structure(root)
            checks = {f["check"] for f in res["findings"]}
            self.assertIn("unusual_file_location", checks)
            self.assertIn("duplicate_file_content", checks)
            self.assertEqual((root / "a.txt").read_text(encoding="utf-8"), "duplicate content\n")

    def test_unsupported_gitignore_patterns_and_oversized_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sub = root / "config"
            sub.mkdir()
            (sub / ".env").write_text("SECRET=xyz\n", encoding="utf-8")
            (root / ".gitignore").write_text("config/**\n!.env.example\n", encoding="utf-8")
            (root / "big1.bin").write_bytes(b"A" * (structure_validator.MAX_READ_BYTES + 10))
            (root / "big2.bin").write_bytes(b"A" * (structure_validator.MAX_READ_BYTES + 10))

            res = structure_validator.validate_structure(root)
            sec = [f for f in res["findings"] if f["check"] == "secret_file_exposure"]
            self.assertEqual(sec[0]["status"], "NOT TESTED")
            self.assertFalse(any(f["check"] == "duplicate_file_content" for f in res["findings"]))

    def test_gitignore_negation_after_match_not_pass_and_readonly_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "prod.pem").write_text("KEYDATA\n", encoding="utf-8")
            (root / ".gitignore").write_text("*.pem\n!prod.pem\n", encoding="utf-8")

            before = {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            res = structure_validator.validate_structure(root)
            after = {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            self.assertEqual(before, after)

            key_findings = [f for f in res["findings"] if f["check"] == "secret_key_file"]
            self.assertEqual(len(key_findings), 1)
            self.assertEqual(key_findings[0]["status"], "NOT TESTED")

    def _snapshot_tree(self, base: Path) -> dict:
        snap = {}
        for dirpath, dirnames, filenames in os.walk(base, followlinks=False):
            dp = Path(dirpath)
            for name in list(dirnames) + filenames:
                p = dp / name
                rel = p.relative_to(base).as_posix()
                if p.is_symlink():
                    snap[rel] = ("symlink", os.readlink(p))
                elif p.is_dir():
                    snap[rel] = ("dir", None)
                else:
                    snap[rel] = ("file", p.read_bytes())
        return snap

    def _run_with_fail_fast_read_guard(self, root: Path, outside: Path) -> dict:
        orig_open = Path.open
        orig_read_bytes = Path.read_bytes
        outside_res = outside.resolve()

        def _abort_if_outside(p: Path) -> None:
            try:
                resolved = p.resolve()
                if resolved == outside_res or outside_res in resolved.parents:
                    raise AssertionError("Attempted read of outside-root target")
            except OSError:
                pass

        def tracked_open(self_path, *args, **kwargs):
            _abort_if_outside(self_path)
            return orig_open(self_path, *args, **kwargs)

        def tracked_read_bytes(self_path):
            _abort_if_outside(self_path)
            return orig_read_bytes(self_path)

        with patch.object(Path, "open", tracked_open), patch.object(Path, "read_bytes", tracked_read_bytes):
            return structure_validator.validate_structure(root)

    def test_direct_outside_file_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_file = Path(outside) / ".env"
            ext_file.write_text("OUTSIDE_SECRET=do_not_read_marker\n", encoding="utf-8")
            root = Path(tmp)
            try:
                (root / ".env").symlink_to(ext_file)
            except OSError as exc:
                self.skipTest(f"Direct file symlink not permitted: {exc}")

            before_in, before_out = self._snapshot_tree(root), self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("do_not_read_marker", json.dumps(res))

    def test_nested_outside_file_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_file = Path(outside) / ".env"
            ext_file.write_text("OUTSIDE_SECRET=do_not_read_marker\n", encoding="utf-8")
            root = Path(tmp)
            sub = root / "nested"
            sub.mkdir()
            try:
                (sub / "nested.env").symlink_to(ext_file)
            except OSError as exc:
                self.skipTest(f"Nested file symlink not permitted: {exc}")

            before_in, before_out = self._snapshot_tree(root), self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("do_not_read_marker", json.dumps(res))

    def test_outside_directory_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_dir = Path(outside) / "ext_dir"
            ext_dir.mkdir()
            (ext_dir / "key.pem").write_text("KEY\n", encoding="utf-8")
            root = Path(tmp)
            try:
                (root / "linked_dir").symlink_to(ext_dir, target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"Directory symlink not permitted: {exc}")

            before_in, before_out = self._snapshot_tree(root), self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("key.pem", json.dumps(res))

    def test_nested_relative_escape_dir_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_dir = Path(outside) / "ext_dir"
            ext_dir.mkdir()
            (ext_dir / "key.pem").write_text("KEY\n", encoding="utf-8")
            root = Path(tmp)
            sub = root / "nested"
            sub.mkdir()
            try:
                (sub / "rel_escape").symlink_to(os.path.relpath(ext_dir, sub), target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"Relative directory symlink not permitted: {exc}")

            before_in, before_out = self._snapshot_tree(root), self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("key.pem", json.dumps(res))

    def test_in_root_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "real.txt").write_text("hello\n", encoding="utf-8")
            try:
                (root / "in_root_link.txt").symlink_to(root / "real.txt")
            except OSError as exc:
                self.skipTest(f"In-root file symlink not permitted: {exc}")

            before_in = self._snapshot_tree(root)
            res = structure_validator.validate_structure(root)
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(res["files_inspected"], 1)

    def test_broken_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            try:
                (root / "broken_link.env").symlink_to(root / "missing_target.env")
            except OSError as exc:
                self.skipTest(f"Broken symlink not permitted: {exc}")

            before_in = self._snapshot_tree(root)
            res = structure_validator.validate_structure(root)
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(res["files_inspected"], 0)

    def test_gitignore_symlink_outside_root_blocked_and_not_read(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_gi = Path(outside) / "ext_gitignore"
            ext_gi.write_text("# SECRET=outside_gi_marker\n.env\n", encoding="utf-8")
            root = Path(tmp)
            (root / ".env").write_text("LOCAL=1\n", encoding="utf-8")
            try:
                (root / ".gitignore").symlink_to(ext_gi)
            except OSError as exc:
                self.skipTest(f".gitignore symlink not permitted: {exc}")

            before_in = self._snapshot_tree(root)
            before_out = self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("outside_gi_marker", json.dumps(res))
            gi_findings = [f for f in res["findings"] if f["check"] == "gitignore_presence"]
            self.assertEqual(len(gi_findings), 1)
            self.assertEqual(gi_findings[0]["status"], "WARNING")
            self.assertIn("symlink", gi_findings[0]["reason"].lower())

    def test_symlink_to_symlink_chain_outside_root_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_file = Path(outside) / ".env"
            ext_file.write_text("OUTSIDE_SECRET=chain_marker_xyz\n", encoding="utf-8")
            root = Path(tmp)
            try:
                (root / "hop_link.env").symlink_to(ext_file)
                (root / "chain_link.env").symlink_to(root / "hop_link.env")
            except OSError as exc:
                self.skipTest(f"Symlink chain not permitted: {exc}")

            before_in = self._snapshot_tree(root)
            before_out = self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("chain_marker_xyz", json.dumps(res))

    def test_nested_symlink_to_symlink_chain_outside_root_skipped(self):
        with tempfile.TemporaryDirectory() as outside, tempfile.TemporaryDirectory() as tmp:
            ext_file = Path(outside) / ".env"
            ext_file.write_text("OUTSIDE_SECRET=nested_chain_marker_xyz\n", encoding="utf-8")
            root = Path(tmp)
            nested = root / "nested"
            nested.mkdir()
            try:
                (nested / "hop_link.env").symlink_to(ext_file)
                (nested / "chain_link.env").symlink_to(nested / "hop_link.env")
            except OSError as exc:
                self.skipTest(f"Nested symlink chain not permitted: {exc}")

            before_in, before_out = self._snapshot_tree(root), self._snapshot_tree(Path(outside))
            res = self._run_with_fail_fast_read_guard(root, Path(outside))
            self.assertEqual(before_in, self._snapshot_tree(root))
            self.assertEqual(before_out, self._snapshot_tree(Path(outside)))
            self.assertNotIn("nested_chain_marker_xyz", json.dumps(res))

    def test_invalid_root_exits_nonzero(self):
        with patch.object(sys, "argv", ["structure_validator.py", "/nonexistent_dir_xyz_999"]):
            with self.assertRaises(SystemExit) as ctx:
                structure_validator.main()
            self.assertEqual(ctx.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
