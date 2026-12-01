# Changelog

All notable changes to **AI Security Engineer** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - Unreleased

### Added
- **Phase 1 & 2 (Foundation & Orchestration):** `SKILL.md` (13-stage security lifecycle), `README.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `.gitignore`, `docs/approval-policy.md`, `templates/security-report.md`, and `scripts/detect_stack.py`.
- **Phase 3 & 4 (18 Security Domains, 46 Categories):** Complete modular security reference library under `references/01-backend-security/` through `references/18-infrastructure-security/`, each with 13 required elements and standards mappings.
- **Phase 5 (Tooling & Validators):** `scripts/provider_registry.py`, `scripts/run_scanners.py` (safe `--inventory`/`--dry-run` defaults), `scripts/structure_validator.py`, `scripts/resource_audit.py`, `scripts/generate_report.py`, and `scripts/ui_quality_gate.py`.
- **Phase 6 (Fixtures & Integration Tests):** Intentionally vulnerable local fixtures (`express-idor-sqli`, `fastapi-auth-bypass`, `firebase-open-rules`, `seo-visibility`) and `tests/test_fixtures_integration.py`.
- **Phase 7 (Multi-Agent Compatibility & Search Visibility):** `docs/installation.md`, `references/seo-visibility/`, `scripts/seo_audit.py`, and `templates/seo-report.md`.
- **Cross-Cutting Capabilities:**
  - **Universal Self-Learning & Future Project Setup Engine:** `references/development-workflow/` (10 topic/reference files + `README.md`), `scripts/setup_repository.py` (`"Setup this repository."` idempotent inspector & non-destructive bootstrap), `docs/future-project-setup.md`, `data/agent-capability-registry.json` + `scripts/agent_capability_registry.py`, `data/skill-playbooks.json` + `scripts/skill_playbook_registry.py`, and templates (`development-plan.md`, `project-context.md`, `reusable-skill.md`, `setup-plan.md`, `setup-report.md`).
  - **Universal App Store & Billing Integration Engineer:** `references/app-store-billing/` (11 files), `data/billing-provider-registry.json`, `scripts/billing_provider_registry.py`, `templates/billing-integration-plan.md`, and `templates/billing-integration-report.md` (static guidance + local registry validator only; live provider APIs `NOT TESTED`).
  - **Universal API, Client, Token & Database Security Engineer:** `references/api-client-database-security/` (6 files), `checklists/api-client-database-security.md`, and `templates/api-security-assessment.md` (static guidance only; no universal runtime detector claimed).
- **Phase 8 (Release-Readiness Validation & Community Launch Setup):** `.github/workflows/validate.yml` (offline CI matrix for Python 3.9 and 3.12 with `contents: read`), `.github/ISSUE_TEMPLATE/` (`bug_report.yml`, `feature_request.yml`), `.github/PULL_REQUEST_TEMPLATE.md`, `CODE_OF_CONDUCT.md`, `docs/launch-announcement.md`, `scripts/check_markdown_links.py`, and `tests/test_check_markdown_links.py`.

### Notes & Limitations
- Static guidance and local offline validators do not replace live scanner execution, provider-backed checks, or authorized staging/runtime testing, and cannot guarantee detection of all vulnerabilities.
