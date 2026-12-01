import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import skill_playbook_registry  # noqa: E402

COMPLETE_PLAYBOOK_MD = "\n".join(f"{h}\nContent.\n" for h in skill_playbook_registry.REQUIRED_HEADINGS)


def _draft_entry(pid: str = "demo-skill", rel_path: str = "skills/demo/SKILL.md") -> dict:
    return {
        "playbook_id": pid,
        "name": "Demo Skill",
        "path": rel_path,
        "status": "draft",
        "overrides_core_policy": False,
    }


def _validated_entry(pid: str = "verified-skill", rel_path: str = "skills/demo/SKILL.md") -> dict:
    pb = _draft_entry(pid, rel_path)
    pb.update(
        {
            "status": "validated",
            "validation_evidence": "Exercised on synthetic fixture with exit 0.",
            "validated_scope": "local-offline-fixture",
            "validated_at": "2026-12-02T02:25:00Z",
        }
    )
    return pb


def _setup_root(tmp: str, write_playbook: bool = True, playbook_text: str = COMPLETE_PLAYBOOK_MD) -> Path:
    root = Path(tmp)
    if write_playbook:
        pb_file = root / "skills" / "demo" / "SKILL.md"
        pb_file.parent.mkdir(parents=True, exist_ok=True)
        pb_file.write_text(playbook_text, encoding="utf-8")
    return root


def _write_reg(root: Path, payload: object) -> Path:
    reg = root / "playbooks.json"
    reg.write_text(json.dumps(payload), encoding="utf-8")
    return reg


class TestSkillPlaybookRegistry(unittest.TestCase):
    def test_default_registry_and_cli_validate(self) -> None:
        data = skill_playbook_registry.load_and_validate()
        self.assertEqual(data["playbooks"], [])
        self.assertEqual(skill_playbook_registry.main(["--validate"]), 0)

    def test_valid_draft_and_validated_with_real_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _setup_root(tmp)
            reg = _write_reg(
                root,
                {
                    "schema_version": "1.0",
                    "playbooks": [_draft_entry(), _validated_entry()],
                },
            )
            loaded = skill_playbook_registry.load_and_validate(reg, root=root)
            self.assertEqual(len(loaded["playbooks"]), 2)
            self.assertEqual(
                skill_playbook_registry.main(["--registry", str(reg), "--root", str(root), "--validate"]),
                0,
            )

    def test_headings_only_inside_fenced_code_blocks_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for fenced in (
                "```markdown\n" + COMPLETE_PLAYBOOK_MD + "\n```\n",
                "~~~~markdown\n" + COMPLETE_PLAYBOOK_MD + "\n~~~~\n",
            ):
                root = _setup_root(tmp, playbook_text=fenced)
                reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry()]})
                with self.assertRaises(ValueError):
                    skill_playbook_registry.load_and_validate(reg, root=root)

    def test_real_headings_with_fenced_examples_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            text = (
                COMPLETE_PLAYBOOK_MD
                + "\n```markdown\n## Example Inside Backticks\n```\n"
                + "\n~~~~\n## Example Inside Tildes\n~~~~\n"
            )
            root = _setup_root(tmp, playbook_text=text)
            reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry()]})
            self.assertEqual(len(skill_playbook_registry.load_and_validate(reg, root=root)["playbooks"]), 1)

    def test_missing_file_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _setup_root(tmp, write_playbook=False)
            reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry()]})
            with self.assertRaises(ValueError):
                skill_playbook_registry.load_and_validate(reg, root=root)

    def test_missing_required_sections_rejected_even_if_registry_claims_present(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _setup_root(tmp, playbook_text="## Skill Name\nOnly one section\n")
            entry = _draft_entry()
            entry["required_sections_present"] = True
            reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [entry]})
            with self.assertRaises(ValueError):
                skill_playbook_registry.load_and_validate(reg, root=root)

    def test_traversal_protected_paths_case_variants_and_override_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _setup_root(tmp)
            for protected in ("SKILL.md", "SECURITY.md", "docs/approval-policy.md"):
                p = root / protected
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(COMPLETE_PLAYBOOK_MD, encoding="utf-8")
                reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry(rel_path=protected)]})
                with self.assertRaises(ValueError):
                    skill_playbook_registry.load_and_validate(reg, root=root)

            for case_variant in ("skill.md", "docs/APPROVAL-POLICY.md"):
                reg_cv = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry(rel_path=case_variant)]})
                with self.assertRaises(ValueError):
                    skill_playbook_registry.load_and_validate(reg_cv, root=root)

            for bad_path in ("../outside.md", "/abs/path.md"):
                reg2 = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry(rel_path=bad_path)]})
                with self.assertRaises(ValueError):
                    skill_playbook_registry.load_and_validate(reg2, root=root)

            pb_override = _draft_entry()
            pb_override["overrides_core_policy"] = True
            reg3 = _write_reg(root, {"schema_version": "1.0", "playbooks": [pb_override]})
            with self.assertRaises(ValueError):
                skill_playbook_registry.load_and_validate(reg3, root=root)

    def test_outside_root_symlink_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_root, tempfile.TemporaryDirectory() as tmp_out:
            root = _setup_root(tmp_root, write_playbook=False)
            outside = Path(tmp_out) / "outside.md"
            outside.write_text(COMPLETE_PLAYBOOK_MD, encoding="utf-8")
            link_path = root / "skills" / "demo" / "SKILL.md"
            link_path.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.symlink(outside, link_path)
            except OSError as exc:
                self.skipTest(f"Symlinks not supported in this environment: {exc}")
            reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry()]})
            with self.assertRaises(ValueError):
                skill_playbook_registry.load_and_validate(reg, root=root)

    def test_symlinked_parent_directory_outside_root_rejected_without_read(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_root, tempfile.TemporaryDirectory() as tmp_out:
            root = _setup_root(tmp_root, write_playbook=False)
            outside_file = Path(tmp_out) / "SKILL.md"
            outside_file.write_text(COMPLETE_PLAYBOOK_MD, encoding="utf-8")
            parent_link = root / "skills" / "linked_dir"
            parent_link.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.symlink(Path(tmp_out), parent_link, target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"Directory symlinks not supported in this environment: {exc}")

            reg = _write_reg(
                root,
                {"schema_version": "1.0", "playbooks": [_draft_entry(rel_path="skills/linked_dir/SKILL.md")]},
            )
            orig_open = Path.open
            resolved_outside = outside_file.resolve()

            def guarded_open(self_path: Path, *args, **kwargs):
                if self_path.resolve() == resolved_outside:
                    raise AssertionError(f"Attempted to open outside-root target: {self_path}")
                return orig_open(self_path, *args, **kwargs)

            with patch.object(Path, "open", guarded_open):
                with self.assertRaises(ValueError):
                    skill_playbook_registry.load_and_validate(reg, root=root)

    def test_validated_without_evidence_scope_or_tz_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _setup_root(tmp)
            for bad_field, bad_val in (
                ("validation_evidence", "not tested"),
                ("validated_scope", "   "),
                ("validated_at", "2026-12-02T02:25:00"),
            ):
                pb = _validated_entry()
                pb[bad_field] = bad_val
                reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [pb]})
                with self.assertRaises(ValueError):
                    skill_playbook_registry.load_and_validate(reg, root=root)

    def test_duplicate_id_and_cli_secret_redaction(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _setup_root(tmp)
            secret = "SECRET_PLAYBOOK_TOKEN_123"
            bad = _draft_entry(secret)
            bad["status"] = "mastered"
            reg = _write_reg(root, {"schema_version": "1.0", "playbooks": [bad]})
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                code = skill_playbook_registry.main(["--registry", str(reg), "--root", str(root), "--validate"])
            self.assertEqual(code, 2)
            self.assertIn("Validation error:", stderr.getvalue())
            self.assertNotIn(secret, stderr.getvalue())

            reg_dup = _write_reg(root, {"schema_version": "1.0", "playbooks": [_draft_entry("a"), _draft_entry("a")]})
            with self.assertRaises(ValueError):
                skill_playbook_registry.load_and_validate(reg_dup, root=root)


if __name__ == "__main__":
    unittest.main()
