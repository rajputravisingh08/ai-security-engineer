import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import agent_capability_registry  # noqa: E402


def _valid_catalog_entry(cid: str = "test-cap") -> dict:
    return {
        "capability_id": cid,
        "name": "Test Capability",
        "category": "other",
        "provider": "host",
        "supported_io": ["text"],
        "prerequisites": "None",
        "approval_required": False,
        "cost_category": "unknown",
        "limitations": ["Static catalog definition only."],
        "safe_fallback": "Manual inspection.",
    }


def _valid_observation(cid: str = "test-cap") -> dict:
    return {
        "capability_id": cid,
        "availability": "available and verified",
        "environment_scope": "local-windows-python3.12",
        "observed_at": "2026-12-02T02:10:00Z",
        "evidence_source": "python --version exited 0",
    }


def _write_temp(tmp: str, payload: object) -> Path:
    p = Path(tmp) / "agent_caps.json"
    p.write_text(json.dumps(payload), encoding="utf-8")
    return p


class TestAgentCapabilityRegistry(unittest.TestCase):
    def test_default_registry_valid_with_no_live_observations(self) -> None:
        data = agent_capability_registry.load_and_validate()
        ids = {c["capability_id"] for c in data["catalog"]}
        self.assertIn("local-shell-python", ids)
        self.assertIn("browser-research", ids)
        self.assertEqual(data["observations"], [])

    def test_cli_validate_returns_zero(self) -> None:
        self.assertEqual(agent_capability_registry.main(["--validate"]), 0)

    def test_catalog_cannot_claim_runtime_availability(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for field in ("default_state", "availability"):
                bad = _valid_catalog_entry()
                bad[field] = "available but not verified"
                p = _write_temp(tmp, {"schema_version": "1.0", "catalog": [bad], "observations": []})
                with self.assertRaises(ValueError):
                    agent_capability_registry.load_and_validate(p)

    def test_scoped_observation_with_valid_timestamp_and_evidence_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = _write_temp(
                tmp,
                {"schema_version": "1.0", "catalog": [_valid_catalog_entry()], "observations": [_valid_observation()]},
            )
            self.assertEqual(len(agent_capability_registry.load_and_validate(p)["observations"]), 1)

    def test_missing_scope_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            obs = _valid_observation()
            obs["environment_scope"] = "   "
            p = _write_temp(tmp, {"schema_version": "1.0", "catalog": [_valid_catalog_entry()], "observations": [obs]})
            with self.assertRaises(ValueError):
                agent_capability_registry.load_and_validate(p)

    def test_malformed_or_naive_timestamps_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for bad_ts in ("not-a-timestamp", "2026-12-02T02:10:00", "2026-12-02"):
                obs = _valid_observation()
                obs["observed_at"] = bad_ts
                p = _write_temp(
                    tmp, {"schema_version": "1.0", "catalog": [_valid_catalog_entry()], "observations": [obs]}
                )
                with self.assertRaises(ValueError):
                    agent_capability_registry.load_and_validate(p)

    def test_placeholder_evidence_rejected_even_with_valid_scope_and_timestamp(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for placeholder in ("Host capability declaration", "unknown", "not checked", "N/A", "  "):
                obs = _valid_observation()
                obs["evidence_source"] = placeholder
                p = _write_temp(
                    tmp, {"schema_version": "1.0", "catalog": [_valid_catalog_entry()], "observations": [obs]}
                )
                with self.assertRaises(ValueError):
                    agent_capability_registry.load_and_validate(p)

    def test_unknown_capability_id_and_invalid_state_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            obs1 = _valid_observation("nonexistent-cap")
            p1 = _write_temp(tmp, {"schema_version": "1.0", "catalog": [_valid_catalog_entry()], "observations": [obs1]})
            with self.assertRaises(ValueError):
                agent_capability_registry.load_and_validate(p1)

            obs2 = _valid_observation()
            obs2["availability"] = "assumed-available"
            p2 = _write_temp(tmp, {"schema_version": "1.0", "catalog": [_valid_catalog_entry()], "observations": [obs2]})
            with self.assertRaises(ValueError):
                agent_capability_registry.load_and_validate(p2)

    def test_duplicate_and_untrimmed_ids_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p1 = _write_temp(
                tmp,
                {"schema_version": "1.0", "catalog": [_valid_catalog_entry("dup"), _valid_catalog_entry("dup")], "observations": []},
            )
            with self.assertRaises(ValueError):
                agent_capability_registry.load_and_validate(p1)

            p2 = _write_temp(
                tmp,
                {"schema_version": "1.0", "catalog": [_valid_catalog_entry(" trimmed ")], "observations": []},
            )
            with self.assertRaises(ValueError):
                agent_capability_registry.load_and_validate(p2)

    def test_cli_error_does_not_echo_secret_marker(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            secret = "SECRET_COOKIE_VALUE_DO_NOT_ECHO"
            bad = _valid_catalog_entry(secret)
            bad["category"] = "invalid_cat"
            p = _write_temp(tmp, {"schema_version": "1.0", "catalog": [bad], "observations": []})
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                code = agent_capability_registry.main(["--registry", str(p), "--validate"])
            self.assertEqual(code, 2)
            self.assertIn("Validation error:", stderr.getvalue())
            self.assertNotIn(secret, stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
