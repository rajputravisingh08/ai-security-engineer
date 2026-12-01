# Broken Object Level Authorization (BOLA / IDOR)

## Standards Mapping
- **OWASP API Security:** API1:2023 Broken Object Level Authorization
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP ASVS:** V4.1 / V4.2 Access Control
- **CWE:** CWE-639 (Authorization Bypass Through User-Controlled Key)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1078 (Valid Accounts — abuse of valid session for unauthorized access)
- **Not Applicable:** OWASP MASVS/MASTG (server-side API control), AI application security standards.

## Authoritative Sources
- OWASP API Security Top 10:2023 — API1 (`https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/`) — Version: 2023
- CWE-639 (`https://cwe.mitre.org/data/definitions/639.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Horizontal IDOR: swapping numeric IDs, UUIDs, or filenames in path/query/body (`GET /api/orders/1002`) to access another user's resource.
- Parameter pollution or bulk-export endpoints returning unowned records.

## 2. How Vulnerabilities Occur
The endpoint authenticates the user (`req.user.id`) but queries the database solely by `req.params.id` without scoping the query to `ownerId: req.user.id` or checking ownership.

## 3. Realistic Attacker Scenarios
User A creates an account on a local/staging app, views `/api/invoices/101`, and changes the ID to `102` to read User B's invoice.

## 4. Affected Technologies and Components
- Any REST, GraphQL, or RPC API (Express, NestJS, Django REST, FastAPI, Spring Boot, Laravel).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment with two test accounts (User A and User B).
- **Setup & Cleanup:** Create a test resource owned by User B, then request it using User A's token. Clean up test accounts/records afterward.

## 6. Expected Secure Behavior
The server enforces ownership (`resource.ownerId === currentUser.id`) or tenant/role policy and returns `403 Forbidden` or `404 Not Found`.

## 7. Reliable Detection Methods
- Code review of every route accepting an `:id` parameter to verify ownership/tenant filtering in the query or authorization layer.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Missing ownership check in a route handler is a *hypothesis*. Receiving `200 OK` with User B's test resource using User A's token is *evidence*.

## 9. Framework-Specific Remediation
- **Express/Prisma:** `prisma.order.findFirst({ where: { id: orderId, userId: req.user.id } })`
- **FastAPI/SQLAlchemy:** Filter by `Order.id == order_id, Order.user_id == current_user.id` and raise `HTTPException(status_code=404)` if missing.

## 10. Regression Tests
Add an automated test where User A requests User B's resource and asserts `403` or `404`.

## 11. Post-Fix Verification
Re-run the cross-user test; confirm `403`/`404` is returned while User B can still access their own resource.

## 12. False-Positive Possibilities
- Publicly readable resources (e.g., public catalog items) or admin-scoped routes already guarded by role middleware.

## 13. Limitations and Untested Scenarios
- Static scanners rarely detect BOLA/IDOR reliably because ownership semantics are application-specific.
- Dynamic cross-user testing is `NOT TESTED` if no local server or test accounts are available.
