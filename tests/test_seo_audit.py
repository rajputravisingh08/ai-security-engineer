import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import seo_audit  # noqa: E402


def _snapshot(root: Path) -> dict[str, bytes]:
    snap: dict[str, bytes] = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            snap[p.relative_to(root).as_posix()] = f"SYMLINK:{os.readlink(p)}".encode()
        elif p.is_file():
            snap[p.relative_to(root).as_posix()] = p.read_bytes()
    return snap


class TestSeoAudit(unittest.TestCase):
    def test_valid_static_html_robots_and_sitemap(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
            (root / "sitemap.xml").write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                "<url><loc>https://example.com/</loc></url></urlset>",
                encoding="utf-8",
            )
            (root / "index.html").write_text(
                '<html lang="en"><head><title>Home</title>'
                '<meta name="description" content="Desc">'
                '<link rel="canonical" href="https://example.com/">'
                '<script type="application/ld+json">{"@context":"https://schema.org"}</script>'
                '</head><body><h1>Welcome</h1><img src="/a.png" alt="Logo"></body></html>',
                encoding="utf-8",
            )
            before = _snapshot(root)
            report = seo_audit.run_seo_audit(root)
            self.assertEqual(report["indexing_status"], "Unknown / Not verified")
            self.assertEqual(report["findings"], [])
            self.assertEqual(report["project_root"], root.resolve().name)
            serialized = json.dumps(report)
            self.assertNotIn(str(root), serialized)
            self.assertNotIn(str(root.resolve()), serialized)
            self.assertEqual(before, _snapshot(root))

    def test_missing_static_html_metadata_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text(
                "<html><body><img src='/a.png'></body></html>",
                encoding="utf-8",
            )
            report = seo_audit.run_seo_audit(root)
            checks = {f["check"] for f in report["findings"]}
            self.assertEqual(
                checks,
                {"html_title", "meta_description", "canonical_link", "html_lang", "heading_h1", "img_alt"},
            )

    def test_no_default_warning_when_robots_and_sitemap_absent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.tsx").write_text("export default function Page() { return <main />; }", encoding="utf-8")
            report = seo_audit.run_seo_audit(root)
            self.assertEqual(report["findings"], [])
            self.assertEqual(len(report["unavailable_checks"]), 1)
            self.assertEqual(report["unavailable_checks"][0]["status"], "NOT TESTED")
            self.assertEqual(report["unavailable_checks"][0]["check"], "dynamic_page_metadata")

    def test_malformed_sitemap_root_and_syntax_and_json_ld(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sitemap.xml").write_text("<note>not a sitemap</note>", encoding="utf-8")
            (root / "page.html").write_text(
                '<html lang="en"><head><title>T</title>'
                '<meta name="description" content="D">'
                '<link rel="canonical" href="https://example.com/">'
                '<script type="application/ld+json">{bad json</script></head>'
                "<body><h1>Hi</h1></body></html>",
                encoding="utf-8",
            )
            report = seo_audit.run_seo_audit(root)
            checks = {f["check"] for f in report["findings"]}
            self.assertIn("sitemap_xml_structure", checks)
            self.assertIn("json_ld_syntax", checks)

    def test_malformed_sitemap_xml_syntax(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sitemap.xml").write_text("<urlset><unclosed>", encoding="utf-8")
            report = seo_audit.run_seo_audit(root)
            self.assertEqual(report["findings"][0]["check"], "sitemap_xml_syntax")

    def test_robots_txt_without_user_agent_and_no_secret_leakage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            secret = "SECRET_TOKEN_VALUE_12345"
            (root / "robots.txt").write_text(f"# {secret}\nDisallow: /admin\n", encoding="utf-8")
            report = seo_audit.run_seo_audit(root)
            self.assertEqual(report["findings"][0]["check"], "robots_txt_directives")
            self.assertNotIn(secret, json.dumps(report))

    def test_oversized_ignored_dir_and_bad_encoding(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ignored = root / "node_modules" / "pkg"
            ignored.mkdir(parents=True)
            (ignored / "index.html").write_text("<html></html>", encoding="utf-8")
            (root / "bad.html").write_bytes(b"\xff\xfe<html lang='en'><title>T</title></html>")
            (root / "big.html").write_bytes(b" " * (seo_audit.MAX_READ_BYTES + 100))
            report = seo_audit.run_seo_audit(root)
            self.assertNotIn("node_modules/pkg/index.html", report["page_files_discovered"])
            self.assertIn("bad.html", report["page_files_discovered"])
            self.assertIn("big.html", report["page_files_discovered"])
            self.assertTrue(
                any(
                    u.get("check") == "oversized_file_skipped"
                    and u.get("status") == "NOT TESTED"
                    and u.get("file") == "big.html"
                    for u in report["unavailable_checks"]
                )
            )
            self.assertFalse(any(f.get("file") == "big.html" for f in report["findings"]))

    def test_invalid_root_raises_and_cli_returns_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "does-not-exist"
            with self.assertRaises(ValueError):
                seo_audit.run_seo_audit(missing)
            self.assertEqual(seo_audit.main(["--root", str(missing)]), 2)

    def test_outside_root_symlink_never_read(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_root, tempfile.TemporaryDirectory() as tmp_out:
            root = Path(tmp_root)
            outside = Path(tmp_out) / "secret.html"
            outside.write_text("<title>TOP_SECRET_LEAK</title>", encoding="utf-8")
            link = root / "leak.html"
            try:
                os.symlink(outside, link)
            except OSError as exc:
                self.skipTest(f"Symlinks not supported in this environment: {exc}")

            orig_open = Path.open
            orig_read_bytes = Path.read_bytes
            resolved_outside = outside.resolve()

            def guarded_open(self_path: Path, *args, **kwargs):
                if self_path.resolve() == resolved_outside:
                    raise AssertionError(f"Attempted to open outside-root target: {self_path}")
                return orig_open(self_path, *args, **kwargs)

            def guarded_read_bytes(self_path: Path):
                if self_path.resolve() == resolved_outside:
                    raise AssertionError(f"Attempted to read_bytes outside-root target: {self_path}")
                return orig_read_bytes(self_path)

            with patch.object(Path, "open", guarded_open), patch.object(Path, "read_bytes", guarded_read_bytes):
                report = seo_audit.run_seo_audit(root)

            self.assertEqual(report["page_files_discovered"], [])

    def test_oversized_sitemap_and_robots_reported_not_tested_without_false_findings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oversized = b"x" * (seo_audit.MAX_READ_BYTES + 10)
            (root / "sitemap.xml").write_bytes(oversized)
            (root / "robots.txt").write_bytes(oversized)
            report = seo_audit.run_seo_audit(root)
            self.assertEqual(report["findings"], [])
            skipped_files = {
                u.get("file")
                for u in report["unavailable_checks"]
                if u.get("check") == "oversized_file_skipped" and u.get("status") == "NOT TESTED"
            }
            self.assertEqual(skipped_files, {"sitemap.xml", "robots.txt"})


if __name__ == "__main__":
    unittest.main()
