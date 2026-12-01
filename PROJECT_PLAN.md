# Project Plan — AI Security Engineer

## 1. Project Vision

**AI Security Engineer** (`ai-security-engineer`) is an open-source, universal AI Coding Agent Skill that enables AI coding assistants to act as both **Software Developer** and **Autonomous Application Security Engineer**. Whenever an AI creates or modifies an application, it evaluates the application's security, architecture, data-lifecycle integrity, resource efficiency, cost posture, and **website search visibility / SEO / ASO / legal-trust readiness** using **comprehensive, modular, evidence-based knowledge**.

> **Coverage & Verification Principle:** Coverage is designed to be comprehensive across modern application stacks, but it **cannot guarantee every attack will be detected**. Furthermore, **vulnerability evidence is not equivalent to successful exploitation**—every finding must be verified with concrete evidence and clearly distinguished from unverified hypotheses.

## 2. Intended Agent Compatibility

Designed for the Universal Agent Skills format, compatible with Google Antigravity, OpenAI Codex, Claude Code, Cursor, and other compatible AI coding agents.

## 3. Repository vs. User-Project Structure

- **A. AI Security Engineer's Own Repository Structure:** The skill's own files (`SKILL.md`, `references/`, `scripts/`, `templates/`, `docs/`, `tests/`).
- **B. User-Project Folder Structure & Code Architecture (Cross-Cutting Capability):** A dedicated **"Project Architecture & Code Organization"** capability guiding agents when creating or modifying user applications (stack-specific structure selection, size-appropriate architecture, read-only inventory before restructuring, migration/approval gates for breaking changes, and structure/import/secret/build validation).

## 4. Universal Technology & Service Compatibility (Foundation Implemented — Phase 5)

Designed for an **open-ended, continuously expandable provider ecosystem** (databases, cloud, backend services, hosting, object storage, CDNs, auth, payments, APIs, messaging, monitoring, **search console / webmaster / analytics**, and third-party integrations) via a modular adapter contract and compatibility registry (`SUPPORTED`, `PARTIALLY SUPPORTED`, `UNSUPPORTED`, `UNAVAILABLE`).

## 5. Comprehensive Security Module Requirements (18 Domains)

- **Hierarchy & On-Demand Loading:** `references/` uses a **domain index plus category-level files** hierarchy, loaded **only when relevant to the detected stack**.
- **13 Required Elements per Category:** (1) Attack techniques & vulnerability classes; (2) How vulnerabilities occur; (3) Realistic attacker scenarios; (4) Affected technologies & components; (5) Safe, authorized testing procedures; (6) Expected secure behavior; (7) Reliable detection methods; (8) Finding verification; (9) Framework-specific remediation; (10) Regression tests; (11) Post-fix verification; (12) False-positive possibilities; (13) Limitations & untested scenarios.
- **Standards & Sourcing:** Map appropriately to OWASP Web/API/MASVS/MASTG/ASVS, CWE, MITRE ATT&CK (where applicable), NIST SSDF, cloud/database practices, and AI security standards (explicitly stating when a mapping does not apply). Cite authoritative source names, versions/dates (`NOT TESTED` if unverified), and review periodically.

### The 18 Security Domains
1. **Backend Security** *(Phase 3 Complete)*
2. **Database Security** *(Phase 3 Complete; extensible provider adapters in Phase 5)*
3. **Firebase Security** *(Phase 4 Foundation Complete)*
4. **API Security** *(Phase 3 Complete)*
5. **Authentication Security** *(Phase 3 Complete)*
6. **Authorization and Access Control** *(Phase 3 Complete)*
7. **Payment and Wallet Security** *(Phase 4 Foundation Complete)*
8. **Frontend Security** *(Phase 3 Complete)*
9. **Android Security** *(Phase 4 Foundation Complete)*
10. **iOS Security** *(Phase 4 Foundation Complete)*
11. **File Upload Security** *(Phase 3 Complete; lifecycle/provider adapters in Phase 5)*
12. **Server and Cloud Security** *(Phase 4 Foundation Complete — CDN & Media Delivery)*
13. **Dependency and Supply Chain Security** *(Phase 4 Foundation Complete)*
14. **Privacy and Data Protection** *(Phase 3 Complete)*
15. **AI Application Security** *(Phase 4 Foundation Complete)*
16. **Session and Token Security** *(Phase 3 Complete)*
17. **Business Logic Security** *(Phase 4 Foundation Complete)*
18. **Infrastructure Security** *(Phase 4 Foundation Complete)*

### Cross-Cutting Capability: Data Loading, Network Use & Cost Analysis
Modeled as a **cross-cutting capability** spanning Domains 2, 3, 4, 8, 11, 12, and 14: fetch only data needed for the current screen/operation, verify cache isolation, and report **measured**, **estimated** (units, scope, assumptions, method), and **unavailable** metrics separately.

### Cross-Cutting Capability: Universal UI Quality & Consistency
Modeled as a **cross-cutting capability** (not a 19th security domain) in `references/ui-quality/`, `checklists/ui-quality.md`, and `scripts/ui_quality_gate.py` (read-only inventory): responsive-first planning, central design system/tokens, concise localized copy, shared notifications, interaction reliability, accessibility, and repeatable quality-gate reporting.

### Cross-Cutting Capability: Universal AI Development, Research & Creative Development Engine (Autonomous Development Workflow)
Modeled as a **cross-cutting capability** (not a 19th security domain) using `references/development-workflow/` (10 topic/reference files plus the README index; 11 Markdown files total covering problem framing, `"Setup this repository."` future project setup, capability declaration, browser/external-AI research, creative-assets/3D/video, free/OSS-first tools, playbooks, and research-cache policy stating no persistent cache is implemented), `scripts/setup_repository.py` + `tests/test_setup_repository.py`, `docs/future-project-setup.md`, `data/agent-capability-registry.json` + `scripts/agent_capability_registry.py` + `tests/test_agent_capability_registry.py`, `data/skill-playbooks.json` + `scripts/skill_playbook_registry.py` + `tests/test_skill_playbook_registry.py`, `templates/development-plan.md`, `templates/project-context.md`, `templates/reusable-skill.md`, `templates/setup-plan.md`, and `templates/setup-report.md`. Static schema validation and process guidance remain strictly distinct from runtime host probing or live browser, external-AI, Figma/Canva, image, or 3D/video rendering integrations, which are not implemented in this repository.

## 6. Distinct Product Capability: Search Visibility, SEO/GEO/AEO/AIO/SXO, ASO & Legal/Trust (Static Foundation Implemented)

Connected to—but **not merged into**—the 18 security domains, reusing Domains `03`, `04`, `08`, `12`, `14`, user-project architecture planning, and the Phase 5 provider-adapter registry:
- **6 Logically Separate Sub-Modules (References & Static Foundation Implemented):** (1) Technical & on-page SEO; (2) Search discovery, crawling, indexing & webmaster integrations; (3) Structured data & search-result eligibility; (4) GEO, AEO, AIO & SXO; (5) App Store Optimization (ASO) & app-to-website discovery; (6) Legal, privacy, trust & support-page recommendations/drafts.
- **Honest Statuses & Rules:** Sitemap/indexing submission does **not** prove indexing; report `Discovered`, `Crawled`, `Indexed`, `Excluded`, `Not indexed`, or `Unknown / Not verified` only with supporting evidence. Never invent analytics, rankings, legal, or product facts; never promise rankings, AI citations, indexing, or rich results. `llms.txt` is optional/emerging (not a Google indexing requirement). `robots.txt` is **not** access control—private/admin/user routes must use auth/authz and never be made indexable. Legal/trust pages are **drafts** (not legal advice or compliance proof).
- **Implemented Paths (Static Foundation; Live/Rendered Checks `NOT TESTED`):**
  - `references/seo-visibility/README.md`, `technical-seo.md`, `crawling-indexing-sitemaps.md`, `structured-data.md`, `geo-aeo-aio-sxo.md`, `aso-discovery.md`, `legal-trust-drafts.md`
  - `scripts/seo_audit.py`
  - `templates/seo-report.md`
  - `tests/fixtures/seo-visibility/`

## 6b. Distinct Cross-Cutting Capability: Universal App Store & Billing Integration Engineer (Static Foundation Implemented)

Kept separate from the 18 security domains while linking to Domain `07` (`07-payment-wallet-security`) and relevant domains (`03`, `04`, `05`, `06`, `09`, `10`, `12`, `13`, `14`, `16`, `17`, `18`).
- **Implemented Scope (Static Guidance + Local Registry Validator Only):** `references/app-store-billing/` (11 modular files), `templates/billing-integration-plan.md`, `templates/billing-integration-report.md`, `data/billing-provider-registry.json`, `scripts/billing_provider_registry.py`, and `tests/test_billing_provider_registry.py`.
- **Honest Boundaries:** No live provider adapters, external account integrations, or live store/billing API checks are implemented. Exact provider-specific permissions and workflows remain `NOT VERIFIED (offline)` until verified against official docs.

## 6c. Distinct Cross-Cutting Capability: Universal API, Client, Token & Database Security Engineer (Static Foundation Implemented)

Kept separate from the 18 security domains while reusing and linking Domains `02`, `03`, `04`, `05`, `06`, `08`, `09`, `10`, and `16` without duplication:
- **Implemented Scope (Static Guidance, Checklist & Template):** `references/api-client-database-security/` (6 files), `checklists/api-client-database-security.md`, and `templates/api-security-assessment.md`.
- **Honest Boundaries:** Static guidance only; does not claim a universal runtime endpoint/DB vulnerability detector.

## 7. Security Tools & Scanners
Semgrep, Gitleaks, Trivy, OWASP ZAP, Nuclei, MobSF, `npm audit`, `pip-audit`, Checkov, Playwright, OWASP Dependency-Check, Firebase Emulator Suite.

## 8. Required Security Lifecycle (13 Stages)
`DISCOVER` → `UNDERSTAND PROJECT` → `IDENTIFY ATTACK SURFACE` → `THREAT MODELING` → `STATIC SECURITY ANALYSIS` → `DEPENDENCY AND SECRET SCANNING` → `AUTHORIZED ATTACK SIMULATION` → `VULNERABILITY VERIFICATION` → `SEVERITY CLASSIFICATION` → `AUTOMATIC REMEDIATION` → `REGRESSION TESTING` → `SECURITY RETESTING` → `FINAL SECURITY REPORT`

## 9. Roadmap (8 Phases)
1. **Phase 1 — Foundation & Repository Setup** *(Complete)*
2. **Phase 2 — Core Orchestration & Stack Detection** *(Complete; multi-stack detector branches `NOT TESTED`)*
3. **Phase 3 — Core Security Modules** *(Complete — 9 Domains, 35 Categories)*
4. **Phase 4 — Specialized Security Modules** *(Complete — 9 Domains, 11 Categories)*
5. **Phase 5 — Scanner, Universal Provider-Adapter, Structure & Resource-Audit Scripts** *(Complete — Batches 1–3: `provider_registry.py`, `run_scanners.py`, `detect_stack.py`, `structure_validator.py`, `resource_audit.py`, `generate_report.py`, `ui_quality_gate.py`)*
6. **Phase 6 — Vulnerable Test Fixtures & Validation**: Intentionally vulnerable sample apps and automated validation (including `tests/fixtures/seo-visibility/`).
7. **Phase 7 — Multi-Agent Compatibility & Search Visibility Module** *(Complete — `docs/installation.md`, `references/seo-visibility/*`, `scripts/seo_audit.py`, `templates/seo-report.md`)*
8. **Phase 8 — CI/CD & Public Release** *(Release-Readiness Prepared; Publication Pending)*: `.github/workflows/validate.yml`, `scripts/check_markdown_links.py`, and `CHANGELOG.md` (`## [1.0.0] - Unreleased`) are implemented and locally validated. Hosted-runner CI execution, Git initialization, `v1.0.0` tagging, and public release remain `BLOCKED` / `NEEDS APPROVAL`.

## 10. Testing Boundaries, Reporting Statuses & Approval Requirements
- **Testing Boundaries:** Active testing is limited to explicitly authorized systems and controlled local/staging environments. Production testing requires **explicit authorization and a defined scope**. Prohibit unauthorized, destructive, DoS, data-exfiltration, and real-payment testing.
- **Reporting Statuses:** `PASS`, `FAIL`, `WARNING`, `FIXED`, `PARTIAL`, `NOT TESTED`, `BLOCKED`, `NEEDS APPROVAL`, `FALSE POSITIVE`.
- **Approval Required:** Production DB/rules changes, migrations, storage lifecycle/deletion changes, CDN config/cache invalidation, production data/file deletion, payment/wallet architecture, auth provider changes, IAM/infra permissions, deployment changes, credential rotation, breaking API changes, risky/breaking user-project restructuring, and **domain verification, search/webmaster account connections, indexing submissions, DNS changes, production `robots.txt` changes, tracking/consent modifications, and publishing public SEO/legal pages** (all require **Impact**, **Rollback Plan**, and **Verification Plan**).
