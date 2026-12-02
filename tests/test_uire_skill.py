import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import validate_uire  # noqa: E402


class TestUireSkill(unittest.TestCase):
    def test_uire_structure_valid(self) -> None:
        self.assertEqual(validate_uire.validate_uire(), [])
        self.assertEqual(validate_uire.main([]), 0)

    def test_uire_covers_core_protections(self) -> None:
        base = Path(__file__).resolve().parent.parent / "references" / "ui-reliability-engineer"
        combined = "\n".join(p.read_text(encoding="utf-8") for p in base.glob("*.md"))
        for term in ("idempotency", "AbortController", "Argon2id", "OTP", "CREATED -> PENDING"):
            self.assertIn(term, combined)


if __name__ == "__main__":
    unittest.main()
