# Broken Function Level Authorization (BFLA)

## Standards Mapping
- **OWASP API Security:** API5:2023 Broken Function Level Authorization
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP ASVS:** V4.1 / V4.2 Access Control
- **CWE:** CWE-285 (Improper Authorization), CWE-862 (Missing Authorization)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP API Security Top 10:2023 — API5 (`https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/`) — Version: 2023
- CWE-862 (`https://cwe.mitre.org/data/definitions/862.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Calling admin/staff endpoints (`/api/admin/users`, `DELETE /api/users/:id`) with a standard user token.
- HTTP method tampering (`GET` blocked, `POST`/`PUT`/`DELETE` allowed).

## 2. How Vulnerabilities Occur
UI hides admin buttons, but the backend route only checks `isAuthenticated` without checking `role === 'admin'`, or applies auth middleware inconsistently across HTTP methods.

## 3. Realistic Attacker Scenarios
A standard authenticated user sends `DELETE /api/admin/users/5` directly via `curl` and succeeds because the route lacks role enforcement.

## 4. Affected Technologies and Components
- Express, NestJS, FastAPI, Django, Spring Boot, Laravel, GraphQL mutations.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local or explicitly authorized staging environment.
- **Setup & Cleanup:** Authenticate as a standard non-admin test user and send a non-destructive `GET` (or dry-run) request to admin endpoints.

## 6. Expected Secure Behavior
Privileged endpoints enforce server-side role/permission checks and return `403 Forbidden` for unauthorized roles.

## 7. Reliable Detection Methods
- Route inventory audit comparing all endpoints against their required authentication and role/permission middleware.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** An admin route lacking role middleware is a *hypothesis*. Receiving `200 OK` as a standard test user is *evidence*.

## 9. Framework-Specific Remediation
- **Express:** `router.delete("/admin/users/:id", requireAuth, requireRole("admin"), handler)`
- **FastAPI:** Use `Depends(require_role("admin"))` on privileged routers.

## 10. Regression Tests
Add integration tests calling privileged endpoints with a standard user token and asserting `403 Forbidden`.

## 11. Post-Fix Verification
Re-run the cross-role test; confirm `403` for standard users and `200` for admin test users.

## 12. False-Positive Possibilities
- Role checks enforced globally in a parent router or API gateway.

## 13. Limitations and Untested Scenarios
- Dynamic testing is `NOT TESTED` when no local server or test accounts exist.
