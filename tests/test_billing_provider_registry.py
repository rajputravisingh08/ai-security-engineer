import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import billing_provider_registry  # noqa: E402


def _valid_entry(pid: str = "test-provider") -> dict:
    return {
        "provider_id": pid,
        "category": "billing_provider",
        "status": "REQUIRES_ADAPTER",
        "capabilities": ["server_verification"],
        "required_access": "Restricted API key",
        "limitations": ["Offline only."],
        "official_docs": "NOT VERIFIED (offline)",
    }


def _write_temp_registry(tmp: str, payload: object) -> Path:
    path = Path(tmp) / "registry.json"
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


class TestBillingProviderRegistry(unittest.TestCase):
    def test_default_registry_valid(self) -> None:
        data = billing_provider_registry.load_and_validate()
        ids = {p["provider_id"] for p in data["providers"]}
        self.assertIn("google-play", ids)
        self.assertIn("apple-app-store", ids)
        self.assertIn("stripe", ids)
        self.assertIn("firebase", ids)

    def test_cli_validate_returns_zero(self) -> None:
        self.assertEqual(billing_provider_registry.main(["--validate"]), 0)

    def test_non_object_top_level_json_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = _write_temp_registry(tmp, ["not", "an", "object"])
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p)

    def test_non_object_provider_entry_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": ["bad"]})
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p)

    def test_duplicate_and_empty_provider_id_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p1 = _write_temp_registry(
                tmp,
                {"schema_version": "1.0", "providers": [_valid_entry("dup"), _valid_entry("dup")]},
            )
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p1)

            p2 = _write_temp_registry(
                tmp,
                {"schema_version": "1.0", "providers": [_valid_entry("  ")]},
            )
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p2)

    def test_unsupported_category_and_status_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_cat = _valid_entry()
            bad_cat["category"] = "unknown_cat"
            p1 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [bad_cat]})
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p1)

            bad_status = _valid_entry()
            bad_status["status"] = "FULLY_LIVE_VERIFIED"
            p2 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [bad_status]})
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p2)

    def test_wrong_type_or_unknown_capability_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_type = _valid_entry()
            bad_type["capabilities"] = "server_verification"
            p1 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [bad_type]})
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p1)

            unknown_cap = _valid_entry()
            unknown_cap["capabilities"] = ["magic_live_hack"]
            p2 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [unknown_cap]})
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p2)

    def test_missing_required_field_and_bad_official_docs_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing_req = _valid_entry()
            del missing_req["required_access"]
            p1 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [missing_req]})
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p1)

            for bad_doc in (
                "http://insecure.example.com",
                "verified-by-me",
                "",
                "NOT VERIFIED (custom freeform)",
                "https://user:pass@example.com/docs",
                "https://example.com:99999/docs",
                "https://example.com:abc/docs",
            ):
                bad_entry = _valid_entry()
                bad_entry["official_docs"] = bad_doc
                p2 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [bad_entry]})
                with self.assertRaises(ValueError):
                    billing_provider_registry.load_and_validate(p2)

            for good_doc in ("NOT VERIFIED", "NOT VERIFIED (offline)", "https://example.com/docs"):
                good_entry = _valid_entry()
                good_entry["official_docs"] = good_doc
                p3 = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [good_entry]})
                self.assertEqual(len(billing_provider_registry.load_and_validate(p3)["providers"]), 1)

    def test_untrimmed_provider_id_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = _write_temp_registry(
                tmp,
                {"schema_version": "1.0", "providers": [_valid_entry(" stripe ")]},
            )
            with self.assertRaises(ValueError):
                billing_provider_registry.load_and_validate(p)

    def test_cli_invalid_registry_returns_nonzero_without_secret_leak(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            secret = "sk_live_SUPER_SECRET_SHOULD_NOT_PRINT"
            bad = _valid_entry(secret)
            bad["required_access"] = secret
            bad["status"] = "INVALID_STATUS"
            p = _write_temp_registry(tmp, {"schema_version": "1.0", "providers": [bad]})
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                code = billing_provider_registry.main(["--registry", str(p), "--validate"])
            self.assertEqual(code, 2)
            self.assertIn("Validation error:", stderr.getvalue())
            self.assertNotIn("Traceback", stderr.getvalue())
            self.assertNotIn(secret, stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
