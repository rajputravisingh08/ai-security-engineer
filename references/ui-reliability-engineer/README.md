---
name: ui-reliability-engineer
description: >-
  Ensures reliable UI interactions, granular loading states, double-click and
  duplicate-submission protection, API race-condition prevention, form/auth/OTP
  protection, upload/payment idempotency, accessibility, and automated reliability testing.
---

# UI Reliability Engineer (UIRE)

**Universal UI Interaction Reliability, State Management & Backend Protection Engineer** ensures every interactive web, mobile, desktop, or game feature behaves reliably on the frontend and enforces trust, idempotency, and security on the backend.

## Activation Triggers
Load relevant files when building or fixing: buttons, multi-click/duplicate submissions, loading states, forms, authentication/lockouts, OTP flows, file uploads, payments, API race conditions, or error handling.

## Reference Modules (Load On-Demand)
- [interaction-state-and-buttons.md](interaction-state-and-buttons.md) — 12-state interaction model, double/multi-click frontend + backend idempotency, operation-specific handling.
- [granular-loading-and-api-reliability.md](granular-loading-and-api-reliability.md) — 4 loading levels, state isolation, timeouts, race-condition prevention, retry policies, normalized errors.
- [form-auth-and-otp-protection.md](form-auth-and-otp-protection.md) — Multi-layer validation, configurable login lockout, distributed rate limiting, Argon2id/scrypt/bcrypt, server-side OTP protection.
- [uploads-payments-and-sessions.md](uploads-payments-and-sessions.md) — File upload reliability, payment state machine & idempotency, session expiry/revocation.
- [frameworks-accessibility-and-testing.md](frameworks-accessibility-and-testing.md) — Web/Flutter/Kotlin/SwiftUI/Desktop/Game patterns, ARIA/accessibility, safe observability, and automated test scenarios.

## Coordination with Existing Capabilities
- **UPA (`../universal-product-architect/README.md`):** Uses UIRE during product/UI/API planning.
- **UI Quality (`../ui-quality/README.md`):** Handles visual design, layout, and tokens.
- **AI Security Engineer (`../../SKILL.md`):** Handles broader security auditing, scanning, and verification.
- **Template:** [reliability-audit.md](../../templates/reliability-audit.md) | **Validator:** `python scripts/validate_uire.py`
