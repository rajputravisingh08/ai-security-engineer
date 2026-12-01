import os
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import check_markdown_links  # noqa: E402


class TestCheckMarkdownLinks(unittest.TestCase):
    def test_valid_links_images_fragments_spaces_and_fences(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / "docs" / "my guide.md").write_text("# Guide\n", encoding="utf-8")
            (root / "docs" / "pic.png").write_bytes(b"png")
            (root / "README.md").write_text(
                "[Guide](docs/my%20guide.md#section)\n"
                "![Pic](docs/pic.png)\n"
                "[Ext](https://example.com/404)\n"
                "```markdown\n"
                "[Ignored](does/not/exist.md)\n"
                "```\n",
                encoding="utf-8",
            )
            count, broken = check_markdown_links.check_markdown_links(root)
            self.assertEqual(count, 2)
            self.assertEqual(broken, [])
            self.assertEqual(check_markdown_links.main(["--root", str(root)]), 0)

    def test_broken_link_returns_nonzero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("[Missing](missing.md)\n", encoding="utf-8")
            count, broken = check_markdown_links.check_markdown_links(root)
            self.assertEqual(count, 1)
            self.assertEqual(broken, [("README.md", "missing.md")])
            self.assertEqual(check_markdown_links.main(["--root", str(root)]), 1)

    def test_root_escape_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_root, tempfile.TemporaryDirectory() as tmp_out:
            root = Path(tmp_root)
            outside = Path(tmp_out) / "secret.md"
            outside.write_text("# Secret\n", encoding="utf-8")
            (root / "README.md").write_text(f"[Escape](../{Path(tmp_out).name}/secret.md)\n", encoding="utf-8")
            _, broken = check_markdown_links.check_markdown_links(root)
            self.assertEqual(len(broken), 1)
            self.assertIn("escapes repository root", broken[0][1])

    def test_outside_symlink_not_followed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_root, tempfile.TemporaryDirectory() as tmp_out:
            root = Path(tmp_root)
            outside = Path(tmp_out) / "secret.md"
            outside.write_text("[Broken](nope.md)\n", encoding="utf-8")
            try:
                os.symlink(outside, root / "link.md")
            except OSError as exc:
                self.skipTest(f"Symlinks not supported: {exc}")
            count, broken = check_markdown_links.check_markdown_links(root)
            self.assertEqual(count, 0)
            self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()
