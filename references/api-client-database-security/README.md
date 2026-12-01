# Universal API, Client, Token & Database Security Engineer

Cross-cutting capability (not a 19th security domain) guiding coding agents to secure the complete client-to-backend-to-database path across web, mobile, serverless, cloud, and self-hosted applications.

## Core Principle
**Anything shipped to a client can potentially be inspected, copied, or replayed.**
Never treat obfuscation, minification, hidden URLs, User-Agent checks, browser fingerprints, CORS, or IP binding as primary authorization boundaries.

## Progressive Loading Guide
Load only the files relevant to the detected stack and task:
- [client-exposure-and-secret-boundaries.md](client-exposure-and-secret-boundaries.md) — Client extractability, public client identifiers vs. private server credentials, and build-time env var exposure.
- [end-to-end-trust-boundaries.md](end-to-end-trust-boundaries.md) — Mapping client, API gateway/backend, auth/token flow, and database/storage; routing privileged operations to trusted server code.
- [cross-client-authorization-testing.md](cross-client-authorization-testing.md) — Two-identity BOLA/IDOR verification, object ownership, and token/session checks.
- [origin-device-and-abuse-controls.md](origin-device-and-abuse-controls.md) — Realistic limits of CORS, IP, device IDs, fingerprints, App Check, and attestation.
- [database-data-exposure-review.md](database-data-exposure-review.md) — SQL/NoSQL/Firebase/Supabase exposure review, Admin SDK authz, and safe synthetic/emulator testing.

## Reused Existing Domains (Do Not Duplicate)
- **Domain 02:** [Database Security](../02-database-security/README.md) (`sql-injection.md`, `nosql-injection.md`, `least-privilege-roles.md`, `encryption-and-backups.md`)
- **Domain 03:** [Firebase Security](../03-firebase-security/README.md) (`firestore-and-rtdb-rules.md`, `firebase-auth-and-functions.md`, `firebase-app-check-and-cost.md`)
- **Domain 04:** [API Security](../04-api-security/README.md) (`bola-idor.md`, `broken-function-level-authorization.md`, `rate-limiting-and-dos.md`, `mass-assignment.md`, `cors-and-headers.md`)
- **Domain 05:** [Authentication Security](../05-authentication-security/README.md)
- **Domain 06:** [Authorization and Access Control](../06-authorization-access-control/README.md)
- **Domain 08:** [Frontend Security](../08-frontend-security/README.md)
- **Domain 09:** [Android Security](../09-android-security/README.md)
- **Domain 10:** [iOS Security](../10-ios-security/README.md)
- **Domain 16:** [Session and Token Security](../16-session-token-security/README.md)

## Templates & Checklists
- Checklist: [`checklists/api-client-database-security.md`](../../checklists/api-client-database-security.md)
- Assessment Template: [`templates/api-security-assessment.md`](../../templates/api-security-assessment.md)
