# Security Reference Modules

## Organization & Selection
- `references/` uses a **domain index plus category-level files** hierarchy across the **18 security domains**.
- During an audit, each category file is loaded **only when relevant to the detected stack** to preserve context window space.
- Cross-cutting **data loading, network use, and cost analysis** is documented in `docs/architecture.md` and applied across Domains `02`, `03`, `04`, `08`, `11`, `12`, and `14`.

## Implemented Domains & Categories (Phase 3 Complete + Phase 4, Batches 1–4 Complete)

### Phase 3 (Complete — 9 Core Domains, 35 Categories)
- **[01 — Backend Security](01-backend-security/README.md)** (5): `injection.md`, `ssrf.md`, `insecure-deserialization.md`, `race-conditions.md`, `error-handling-logging.md`
- **[02 — Database Security](02-database-security/README.md)** (4): `sql-injection.md`, `nosql-injection.md`, `least-privilege-roles.md`, `encryption-and-backups.md`
- **[04 — API Security](04-api-security/README.md)** (5): `bola-idor.md`, `broken-function-level-authorization.md`, `rate-limiting-and-dos.md`, `mass-assignment.md`, `cors-and-headers.md`
- **[05 — Authentication Security](05-authentication-security/README.md)** (4): `password-authentication.md`, `oauth-oidc.md`, `mfa-and-recovery.md`, `brute-force-protection.md`
- **[06 — Authorization and Access Control](06-authorization-access-control/README.md)** (4): `rbac-abac.md`, `privilege-escalation.md`, `multi-tenant-isolation.md`, `default-deny-middleware.md`
- **[08 — Frontend Security](08-frontend-security/README.md)** (4): `xss.md`, `csrf-and-headers.md`, `client-side-storage-and-secrets.md`, `third-party-scripts-and-sri.md`
- **[11 — File Upload Security](11-file-upload-security/README.md)** (3): `file-upload-validation.md`, `archive-and-media-processing.md`, `presigned-url-security.md`
- **[14 — Privacy and Data Protection](14-privacy-data-protection/README.md)** (3): `pii-and-logging.md`, `encryption-and-key-management.md`, `data-retention-and-deletion.md`
- **[16 — Session and Token Security](16-session-token-security/README.md)** (3): `jwt-and-cookies.md`, `refresh-token-rotation.md`, `session-revocation-and-concurrency.md`

### Phase 4, Batches 1–4 (Complete — 9 Specialized Domains, 11 Categories)
- **[03 — Firebase Security](03-firebase-security/README.md)** (3): `firestore-and-rtdb-rules.md`, `firebase-auth-and-functions.md`, `firebase-app-check-and-cost.md`
- **[07 — Payment and Wallet Security](07-payment-wallet-security/README.md)** (1): `payment-and-webhook-integrity.md`
- **[09 — Android Security](09-android-security/README.md)** (1): `android-manifest-and-storage.md`
- **[10 — iOS Security](10-ios-security/README.md)** (1): `ios-keychain-and-ats.md`
- **[12 — Server and Cloud Security](12-server-cloud-security/README.md)** (1): `cdn-and-media-delivery.md`
- **[13 — Dependency and Supply Chain Security](13-dependency-supply-chain/README.md)** (1): `dependency-and-lockfile-security.md`
- **[15 — AI Application Security](15-ai-application-security/README.md)** (1): `prompt-injection-and-tool-abuse.md`
- **[17 — Business Logic Security](17-business-logic-security/README.md)** (1): `workflow-and-state-abuse.md`
- **[18 — Infrastructure Security](18-infrastructure-security/README.md)** (1): `containers-and-iac.md`

## Cross-Cutting Reference Standards
- **[UI Quality & Consistency Standard](ui-quality/README.md)** (5 files + `checklists/ui-quality.md`) — Load when creating or modifying user-facing web or mobile UIs.
- **[Autonomous Development Workflow](development-workflow/README.md)** (10 topic/reference files plus the README index (11 Markdown files total) + `scripts/setup_repository.py`, `data/agent-capability-registry.json`, `scripts/agent_capability_registry.py`, `data/skill-playbooks.json`, `scripts/skill_playbook_registry.py`, `templates/development-plan.md`, `templates/project-context.md`, `templates/reusable-skill.md`, `templates/setup-plan.md`, `templates/setup-report.md`) — Load when framing tasks, setting up future repositories (`"Setup this repository."`), declaring host capabilities, creating draft playbooks, researching repos/categories, or managing free/OSS/external assets.
- **[Search Visibility, SEO, ASO & Legal/Trust](seo-visibility/README.md)** (6 files + `scripts/seo_audit.py`, `templates/seo-report.md`) — Load for SEO/GEO/AEO/AIO/SXO, ASO, or legal/trust-page requests.
- **[Universal App Store & Billing Integration](app-store-billing/README.md)** (11 files + `data/billing-provider-registry.json`, `templates/billing-integration-plan.md`, `templates/billing-integration-report.md`) — Load for app-store, IAP, subscription, virtual-currency, billing-backend, and separate-account integrations.
- **[Universal API, Client, Token & Database Security](api-client-database-security/README.md)** (6 files + `checklists/api-client-database-security.md`, `templates/api-security-assessment.md`) — Load for end-to-end client-to-backend-to-database trust boundaries, BOLA/IDOR, token/session, and DB/Firebase exposure reviews.
- **[Universal Product Architect (UPA)](universal-product-architect/README.md)** (6 topic files + `README.md` + `examples/` + `templates/project-blueprint.md`, `scripts/validate_upa.py`, `scripts/validate_mermaid.py`) — Load when designing a new product blueprint, UI/UX page/screen structure, folder tree, database schema, or cost-aware tech stack.
- **[UI Reliability Engineer (UIRE)](ui-reliability-engineer/README.md)** (5 topic files + `README.md` + `templates/reliability-audit.md`, `scripts/validate_uire.py`) — Load when building or auditing buttons, double-click protection, granular loading, API race conditions, forms, auth/OTP, uploads, payments, or accessibility.
- **[Human-Centered UI & Design System Engineer (HCUI)](human-centered-ui-engineer/README.md)** (5 topic files + `README.md` + `templates/design-system-template.md`, `scripts/validate_hcui.py`) — Load when designing user-centered UIs, semantic color tokens, strict gradient discipline, or WCAG 2.2 accessibility.
- **[Autonomous Research & Browser Intelligence Engineer (ARBIE)](autonomous-research-browser-intelligence/README.md)** (4 topic files + `README.md` + `templates/asset-manifest-template.json`, `scripts/validate_arbie.py`) — Load when evaluating research needs, discovering licensed images, consulting external AIs, or optimizing research tokens.

## Remaining Backlog (Not Yet Implemented)
- Planned secondary categories in Phase 4 domains (`07`, `09`, `10`, `12`, `13`, `15`, `17`, `18`) as needed.

## 13 Required Elements per Category
Every category reference file documents:
1. Attack techniques and vulnerability classes
2. How vulnerabilities occur
3. Realistic attacker scenarios
4. Affected technologies and components
5. Safe, authorized testing procedures
6. Expected secure behavior
7. Reliable detection methods
8. Finding verification
9. Framework-specific remediation
10. Regression tests
11. Post-fix verification
12. False-positive possibilities
13. Limitations and untested scenarios
