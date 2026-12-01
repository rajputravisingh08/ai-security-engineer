# RBAC & ABAC Enforcement

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP API Security:** API1:2023 / API5:2023
- **OWASP ASVS:** V4 Access Control
- **CWE:** CWE-285 (Improper Authorization), CWE-862 (Missing Authorization)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Authorization Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-285 (`https://cwe.mitre.org/data/definitions/285.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Default-allow routing where new endpoints forget authorization middleware.
- Client-side-only role checks (hiding UI elements without server enforcement).

## 2. How Vulnerabilities Occur
Authorization is implemented ad-hoc per route instead of centralized default-deny middleware, or relies on client-supplied role flags.

## 3. Realistic Attacker Scenarios
A developer adds `/api/reports/export` and forgets the `requireRole("manager")` middleware, allowing any authenticated user to export sensitive reports.

## 4. Affected Technologies and Components
- Express, NestJS Guards, FastAPI Dependencies, Django Permissions, Spring Security `@PreAuthorize`, Laravel Policies.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local or explicitly authorized staging environment.
- **Setup & Cleanup:** Test endpoints with a low-privilege test account and verify `403 Forbidden` is returned.

## 6. Expected Secure Behavior
Access control is **deny-by-default**, enforced server-side on every request, and derived from verified session/token claims.

## 7. Reliable Detection Methods
- Route-by-route audit of middleware/decorators/policies.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Missing role guard on a route is a *hypothesis*. Receiving `200 OK` with a low-privilege test token is *evidence*.

## 9. Framework-Specific Remediation
- **NestJS:** Apply global `RolesGuard` with `@Roles(...)` decorators.
- **Django:** Use `@permission_required` or DRF `BasePermission` classes.

## 10. Regression Tests
Add automated role-matrix tests verifying each endpoint rejects unauthorized roles with `403`.

## 11. Post-Fix Verification
Re-run the role-matrix tests and confirm `403` for unauthorized roles and `200` for authorized roles.

## 12. False-Positive Possibilities
- Endpoints intentionally public (e.g., `/health`, `/login`).

## 13. Limitations and Untested Scenarios
- Dynamic role-matrix testing is `NOT TESTED` when no local server or test accounts exist.
