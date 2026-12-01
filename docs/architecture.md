# Architecture

**AI Security Engineer** uses a **progressive-disclosure, capability-adaptive** design so it works reliably across different AI coding agents (Antigravity, Claude Code, Cursor, Codex).

## 1. Progressive Disclosure & Repository Separation
- **Repository Structure (`ai-security-engineer`):** `SKILL.md` stays compact; domain knowledge lives in `references/` (18 security domains) and is loaded **only** when the detected stack requires it.
- **User-Project Architecture (Cross-Cutting Capability):** Consumer projects created or modified by agents follow stack-specific, size-appropriate organization, validated for imports, duplicates, env/secret exposure, and build/test health.

## 2. Capability Negotiation
- **Full CLI + Python:** Uses `scripts/detect_stack.py` and Phase 5 scanner/adapter scripts.
- **Read-Only / No Shell:** Falls back to direct file inspection and marks CLI/dynamic checks as `NOT TESTED`.
- **Browser Automation:** Used strictly against explicitly authorized local/staging targets.

## 3. End-to-End Resource-Flow Model
Audits trace the full request and data lifecycle:
`User Action → Frontend → API → AuthN/AuthZ → Backend → Database → Storage → CDN → Response`

## 4. Universal Provider Ecosystem & Modular Adapter Contract (Foundation Implemented — Phase 5)
Designed for an **open-ended, continuously expandable provider ecosystem** (databases, cloud, backend services, hosting, storage, CDNs, auth, payments, APIs, messaging, monitoring, **search console / webmaster / analytics**, and third-party integrations) without modifying the core engine:
- **Automatic Technology Discovery:** Scans manifests, source/config files, SDKs, and infra definitions; reports **evidence** and **confidence**.
- **Modular Adapter Contract:** Exposes provider identity/evidence, supported checks, required tools/permissions, static/config capabilities, limitations, and safe test modes/approvals.
- **Compatibility Registry & Capability States:** `SUPPORTED`, `PARTIALLY SUPPORTED`, `UNSUPPORTED`, `UNAVAILABLE`. Distinguishes static/config review from dynamic/provider-backed testing; never exposes credentials/secrets.

## 5. Cross-Cutting Resource & Lifecycle Audit
Augments the 13-stage security lifecycle without replacing it:
- **Stages 1–4 (`DISCOVER`–`THREAT MODELING`):** Inventory providers, confidence, user-project structure, and page-open data-loading paths.
- **Stages 5–8 (`STATIC`–`VERIFICATION`):** Distinguish static/config review from dynamic/provider-backed testing; check query efficiency, listener cleanup, orphan-file risks, stale CDN caching, and end-to-end deletion consistency.
- **Stage 13 (`FINAL SECURITY REPORT`):** Report **measured**, **estimated** (units, scope, assumptions, method), and **unavailable** metrics separately, using `WARNING` for non-critical resource/performance findings.

## 6. Search Visibility, SEO/GEO/AEO/AIO/SXO, ASO & Legal/Trust Architecture (Foundation Implemented — Phase 7, Batch 2)
A distinct product capability connected through orchestration—**not** merged into the 18 security domains—reusing Domain 08 (headers/CSP), Domain 12 (TLS/CDN/caching), Domain 14 (privacy/consent/retention), Domain 03/04 (Hosting/API), user-project architecture, and `references/seo-visibility/`, `scripts/seo_audit.py` (read-only static audit), and `templates/seo-report.md`. Live search-console, store-console, and indexing checks remain `NOT TESTED` / `Unknown / Not verified` without authorized external evidence.
- **Separated Sub-Modules:**
  1. Read-only project/page discovery & existing-implementation audit
  2. On-page metadata, canonicals, headings, links, images, localization & page quality
  3. Sitemap & `robots.txt` analysis/generation (`robots.txt` is never treated as access control; private routes stay non-indexable)
  4. Search engine & webmaster integrations (via Phase 5 provider adapters)
  5. Structured data generation & validation (reflecting visible, verified content; syntax != eligibility)
  6. GEO, AEO, AIO & SXO recommendations (`llms.txt` treated as optional/emerging)
  7. App Store Optimization (ASO) & app-to-website discovery
  8. Legal, privacy, trust & support-page recommendations/drafts (drafts only, requiring developer confirmation/approval)
  9. Dedicated report output (`templates/seo-report.md`, static foundation implemented)

## 7. Universal UI Quality & Consistency (Cross-Cutting Capability)
A reusable cross-cutting capability (not a numbered security domain) guiding agents when creating or modifying user-project UIs:
- **References:** `references/ui-quality/` (responsive-first planning, central design system/content/localization, interactions/notifications, accessibility/UI testing, repeatable quality gate) + `checklists/ui-quality.md`.
- **Inventory Tooling:** `scripts/ui_quality_gate.py` provides read-only UI stack/route/config/tool inventory and reports unexecuted checks as `NOT TESTED` or `UNAVAILABLE`.

## 8. Universal AI Development, Research & Creative Development Engine (Cross-Cutting Capability)
A modular workflow (`references/development-workflow/`, `data/agent-capability-registry.json`, `scripts/agent_capability_registry.py`, `data/skill-playbooks.json`, `scripts/skill_playbook_registry.py`, `templates/development-plan.md`, `templates/project-context.md`, `templates/reusable-skill.md`) kept separate from the 18 security domains:
- **Static Capability Catalog vs. Host Observations vs. App-Provider Adapters:** `data/agent-capability-registry.json` (`scripts/agent_capability_registry.py`) stores static capability catalog definitions (`observations: []` by default) and never probes host tools. Scoped runtime observations require explicit `environment_scope`, `observed_at`, and `evidence_source`, and remain distinct from user-project service adapters in `scripts/provider_registry.py`.
- **Self-Learning Playbook Lifecycle & Free/OSS First:** Missing reusable workflows are drafted with `templates/reusable-skill.md` and tracked in `data/skill-playbooks.json`. `scripts/skill_playbook_registry.py` verifies safe regular in-root files, required template headings, and metadata (`draft` vs. `validated` with concrete `validation_evidence`, `validated_scope`, and timezone-aware `validated_at`), and blocks overrides of core security policies; structural validation does **not** prove evidence truth (actual task/fixture execution and review are still required). Free and open-source tools take priority before paid options.
- **Universal Future Project Setup (`"Setup this repository."`):** `scripts/setup_repository.py`, `references/development-workflow/universal-project-setup.md`, `docs/future-project-setup.md`, `templates/setup-plan.md`, and `templates/setup-report.md` provide idempotent, non-destructive repository discovery and setup without overwriting existing user files.
- **Research, Context & Efficiency:** Requires inspecting context before coding, evaluating external repos/tools with explicit install approval, keeping developer requirements primary, using consumer `project-context.md` without secrets, and performing targeted edits/tests.

## 9. Universal App Store & Billing Integration Engineer (Cross-Cutting Capability)
A distinct cross-cutting capability (not a 19th security domain) linked to Domain `07` (`07-payment-wallet-security`) and related domains (`03`, `04`, `05`, `06`, `09`, `10`, `12`, `13`, `14`, `16`, `17`, `18`):
- **Static Guidance & Local Registry Validator:** `references/app-store-billing/` (11 files), `templates/billing-integration-plan.md`, `templates/billing-integration-report.md`, `data/billing-provider-registry.json`, and `scripts/billing_provider_registry.py`.
## 10. Universal API, Client, Token & Database Security Engineer (Cross-Cutting Capability)
A distinct cross-cutting capability (not a 19th security domain) connecting Domains `02`–`06`, `08`–`10`, and `16` (`references/api-client-database-security/`, `checklists/api-client-database-security.md`, `templates/api-security-assessment.md`):
- **Core Principle:** Anything shipped to a client can be inspected, copied, or replayed; privileged operations, token validation, two-identity BOLA/IDOR checks, and DB/Firebase rules must be enforced server-side.
