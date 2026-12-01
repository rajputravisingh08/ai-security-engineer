# Multi-Tenant Isolation

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP API Security:** API1:2023 Broken Object Level Authorization
- **OWASP ASVS:** V4 Access Control
- **CWE:** CWE-639 (Authorization Bypass Through User-Controlled Key), CWE-285 (Improper Authorization)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Multi-Tenant Architecture / Authorization Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-639 (`https://cwe.mitre.org/data/definitions/639.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Cross-tenant data leakage via missing `tenantId` / `orgId` filter in queries.
- Trusting client-supplied `X-Tenant-ID` headers without verifying membership.

## 2. How Vulnerabilities Occur
Queries filter by `id` alone (`WHERE id = $1`) instead of `(id = $1 AND tenant_id = $2)`, or trust a tenant ID from the request body/header.

## 3. Realistic Attacker Scenarios
A user in Tenant A supplies Tenant B's `orgId` in `X-Tenant-ID` and reads Tenant B's synthetic records.

## 4. Affected Technologies and Components
- PostgreSQL (Row-Level Security), Prisma, SQLAlchemy, Mongoose, multi-tenant SaaS APIs.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment with two synthetic tenants (Tenant A and Tenant B).
- **Setup & Cleanup:** Request Tenant B's synthetic resource using Tenant A's token. Clean up synthetic records afterward.

## 6. Expected Secure Behavior
Every query is scoped by the authenticated user's verified `tenantId` (ideally enforced at the DB/RLS or repository layer).

## 7. Reliable Detection Methods
- Code review of all tenant-scoped queries and tenant-resolution middleware.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing `tenantId` in a `findUnique` call is a *suspected weakness*. Observing Tenant A read Tenant B's synthetic record locally is *verified evidence*.

## 9. Framework-Specific Remediation
- Derive `tenantId` from verified session/JWT claims, verify membership, and enforce `WHERE tenant_id = ...` (or PostgreSQL RLS).

## 10. Regression Tests
Add cross-tenant integration tests asserting Tenant A receives `403`/`404` for Tenant B's resources.

## 11. Post-Fix Verification
Re-run the cross-tenant test and confirm isolation.

## 12. False-Positive Possibilities
- Tenant isolation enforced globally via PostgreSQL Row-Level Security (`RLS`) or Prisma middleware.

## 13. Limitations and Untested Scenarios
- Dynamic cross-tenant testing is `NOT TESTED` without a local server and synthetic tenant fixtures.
