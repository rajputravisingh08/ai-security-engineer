import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_arbie import validate_arbie_files, validate_asset_manifest

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestArbieSkill(unittest.TestCase):
    def test_required_arbie_files_exist(self) -> None:
        errors = validate_arbie_files(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_asset_manifest_template_is_valid(self) -> None:
        template_path = REPO_ROOT / "templates" / "asset-manifest-template.json"
        errors = validate_asset_manifest(template_path)
        self.assertEqual(errors, [])

    def test_production_mode_rejects_unsuitable_asset(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            manifest = Path(tmpdir) / "asset-manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "project_mode": "production",
                        "assets": [
                            {
                                "asset_name": "unverified-img",
                                "source_url": "https://example.com/img.jpg",
                                "original_page_url": "https://example.com",
                                "provider": "Unknown",
                                "license": "UNVERIFIED",
                                "attribution": "",
                                "retrieval_date": "2026-12-03",
                                "usage_purpose": "Hero",
                                "production_suitable": False,
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            errors = validate_asset_manifest(manifest)
            self.assertEqual(len(errors), 1)
            self.assertIn("production_suitable=false", errors[0])


if __name__ == "__main__":
    unittest.main()
