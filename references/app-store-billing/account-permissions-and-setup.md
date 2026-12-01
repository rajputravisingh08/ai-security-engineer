# Account Permissions & Least-Privilege Setup

> **Verification Notice (`NOT VERIFIED` Offline):** All provider-specific role names, credential formats, API scopes, and console workflows below are **conceptual examples only** and are `NOT VERIFIED` against live official documentation. Do **not** instruct developers to grant a specific role or create a specific credential based solely on an unverified example—verify the exact current role/scope and setup steps in official provider documentation before acting.

## Separate-Account Discovery
- Never assume Google Play Console, Firebase, Google Cloud, Apple App Store Connect, AWS, Supabase, Stripe, RevenueCat, Adapty, or Paddle share an account or email identity.
- Record for every required permission:
  1. **Resource-owning account** (e.g., store organization or cloud project owner)
  2. **Principal needing access** (e.g., backend service identity, developer user, CI runner)
  3. **Minimum role / scope** (verified against current official docs before granting)
  4. **Reason**
  5. **Official setup documentation** (cite only verified URLs; otherwise mark `NOT VERIFIED`)
  6. **Verification evidence** (e.g., read-only CLI check or user-confirmed console output)

## Conceptual Setup Patterns (`NOT VERIFIED` — Verify Official Docs Before Acting)
- **Google Play Console & Cloud IAM (Conceptual):** Typically separates Play Console ownership from a dedicated cloud service identity with least-privilege API permissions; store any credentials in a secret manager, never in the repository.
- **Firebase & Cloud IAM (Conceptual):** Separate backend runtime service identities from developer personal accounts; avoid broad `Owner` or `Editor` roles in production.
- **Apple App Store Connect / Server APIs (Conceptual):** Typically uses scoped API keys (with Key ID, Issuer ID, and a private key stored in a secret manager—never pasted in chat or committed to Git).
- **Billing Providers & Other Clouds (Stripe, RevenueCat, Adapty, Paddle, AWS, Supabase — Conceptual):** Prefer restricted, single-purpose keys/roles (e.g., separate webhook signing secrets from management keys) and verify exact current scopes in official docs.

## Mandatory Approval Gates (`NEEDS APPROVAL`)
Pause and present **Impact + Rollback + Verification Plan** before:
- Changing account permissions, IAM roles, or service-account bindings
- Accepting legal/developer agreements or configuring banking/tax/payouts
- Creating or modifying production billing products, pricing, or webhooks
- Executing real purchases or publishing apps
- Never bypass login, MFA, CAPTCHA, or account security controls.
