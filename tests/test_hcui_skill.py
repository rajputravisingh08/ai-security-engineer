import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import validate_hcui  # noqa: E402


class TestHcuiSkill(unittest.TestCase):
    def test_hcui_structure_valid(self) -> None:
        self.assertEqual(validate_hcui.validate_hcui(), [])
        self.assertEqual(validate_hcui.main([]), 0)

    def test_hcui_covers_semantic_colors_wcag_and_gradient_policy(self) -> None:
        base = Path(__file__).resolve().parent.parent / "references" / "human-centered-ui-engineer"
        combined = "\n".join(p.read_text(encoding="utf-8") for p in base.glob("*.md"))
        for term in ("--color-warning", "--color-success", "--color-danger", "WCAG 2.2", "NO GRADIENTS", "Fitts"):
            self.assertIn(term, combined)

    def test_scan_gradients_flags_unnecessary_gradients(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.css").write_text(".btn { background: linear-gradient(90deg, #6366f1, #ec4899); }", encoding="utf-8")
            (root / "clean.css").write_text(".card { background: #ffffff; }", encoding="utf-8")
            flagged = validate_hcui.scan_gradients(root)
            self.assertEqual(flagged, [("app.css", 1)])


if __name__ == "__main__":
    unittest.main()
