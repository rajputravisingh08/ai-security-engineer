# Default-Deny Middleware

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP API Security:** API5:2023 Broken Function Level Authorization
- **OWASP ASVS:** V4.1 General Access Control Design
- **CWE:** CWE-862 (Missing Authorization), CWE-285 (Improper Authorization)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Authorization Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-862 (`https://cwe.mitre.org/data/definitions/862.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Unprotected routes created when developers forget per-route auth middleware.
- Fail-open error handling in custom authorization middleware.

## 2. How Vulnerabilities Occur
Authentication/authorization is opt-in per route rather than opt-out (global default-deny), or a `catch` block calls `next()` instead of returning `403`.

## 3. Realistic Attacker Scenarios
A newly added `/api/internal/metrics` route has no `requireAuth` middleware and is accessible unauthenticated.

## 4. Affected Technologies and Components
- Express, NestJS (`APP_GUARD`), FastAPI (`dependencies=[Depends(...)]`), Django, Spring Security.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment.
- **Setup & Cleanup:** Request protected/internal routes without an `Authorization` header or session cookie and verify `401`/`403`.

## 6. Expected Secure Behavior
All routes deny access by default unless explicitly marked public (`/health`, `/login`); middleware failures fail closed (`403`).

## 7. Reliable Detection Methods
- Route inventory audit and inspection of global vs. per-route guards.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Route lacking auth middleware is a *suspected weakness*. Receiving `200 OK` unauthenticated locally is *verified evidence*.

## 9. Framework-Specific Remediation
- **NestJS:** Register `APP_GUARD` globally and use `@Public()` only on public routes.
- **Express:** Mount `requireAuth` on `/api` router before all protected sub-routers.

## 10. Regression Tests
Add an unauthenticated route-sweep test asserting non-public endpoints return `401`/`403`.

## 11. Post-Fix Verification
Re-run the unauthenticated route-sweep test and confirm `401`/`403`.

## 12. False-Positive Possibilities
- Intentionally public endpoints (e.g., `/api/health`, `/api/public/*`).

## 13. Limitations and Untested Scenarios
- Live route-sweep testing is `NOT TESTED` when no local server is running.
