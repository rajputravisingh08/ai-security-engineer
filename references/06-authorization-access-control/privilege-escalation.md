# Privilege Escalation

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP API Security:** API3:2023 Broken Object Property Level Authorization / API5:2023
- **OWASP ASVS:** V4 Access Control
- **CWE:** CWE-269 (Improper Privilege Management), CWE-915 (Improperly Controlled Modification of Dynamically-Determined Object Attributes)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1068 / T1078 (Privilege Escalation / Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP API Security Top 10:2023 — API3 (`https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/`) — Version: 2023
- CWE-915 (`https://cwe.mitre.org/data/definitions/915.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Mass assignment: adding `"role": "admin"` or `"isAdmin": true` to a profile-update or signup JSON body.
- Trusting client-supplied headers (`X-User-Role: admin`).

## 2. How Vulnerabilities Occur
The backend passes `req.body` directly into `User.create(req.body)` or `user.update(req.body)` without allowlisting editable fields.

## 3. Realistic Attacker Scenarios
A user registers or updates their profile with `{"name": "Alex", "role": "admin"}` and gains administrative privileges.

## 4. Affected Technologies and Components
- Mongoose, Sequelize, Prisma, Django Forms/DRF Serializers, Rails Strong Parameters, Spring `@ModelAttribute`.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local or explicitly authorized staging environment.
- **Setup & Cleanup:** Send a local `PUT`/`PATCH` profile request with `"role": "admin"` on a test account, then inspect whether the test user's role changed.

## 6. Expected Secure Behavior
Only explicitly allowlisted fields (`name`, `email`) are accepted; privileged fields (`role`, `isAdmin`, `permissions`) are ignored or rejected.

## 7. Reliable Detection Methods
- Static analysis/code review for `req.body` passed directly into ORM `create`/`update` calls.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Passing `req.body` to `User.update()` is a *hypothesis*. Observing the test user's role change to `admin` in the local DB is *evidence*.

## 9. Framework-Specific Remediation
- **Node.js/TypeScript:** Destructure/validate explicit fields with Zod (`const { name } = UpdateProfileSchema.parse(req.body)`).
- **Python/FastAPI:** Define separate Pydantic schemas for user input vs. internal/admin models.

## 10. Regression Tests
Add tests sending `"role": "admin"` and `"is_superuser": true` to signup/profile endpoints and asserting the user remains a standard user.

## 11. Post-Fix Verification
Re-run the mass-assignment test and confirm privileged fields are ignored/rejected.

## 12. False-Positive Possibilities
- ORM models where `role` is already marked `readOnly` or stripped by a DTO/serializer.

## 13. Limitations and Untested Scenarios
- Dynamic testing is `NOT TESTED` when no local server or database is available.
