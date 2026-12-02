import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import validate_mermaid  # noqa: E402
import validate_upa  # noqa: E402


class TestUpaSkill(unittest.TestCase):
    def test_upa_structure_valid(self) -> None:
        self.assertEqual(validate_upa.validate_upa(), [])
        self.assertEqual(validate_upa.main([]), 0)

    def test_mermaid_diagrams_valid(self) -> None:
        upa_dir = Path(__file__).resolve().parent.parent / "references" / "universal-product-architect"
        blocks, errors = validate_mermaid.validate_mermaid_in_dir(upa_dir)
        self.assertGreaterEqual(blocks, 1)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
