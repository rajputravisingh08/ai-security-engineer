# Mass Assignment (BOPLA)

## Standards Mapping
- **OWASP API Security:** API3:2023 Broken Object Property Level Authorization
- **OWASP Web Security:** A01:2021 Broken Access Control / A04:2021 Insecure Design
- **OWASP ASVS:** V4 Access Control / V5 Validation
- **CWE:** CWE-915 (Improperly Controlled Modification of Dynamically-Determined Object Attributes)
- **NIST SSDF:** PW.4, PW.7
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP API Security Top 10:2023 — API3 (`https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/`) — Version: 2023
- CWE-915 (`https://cwe.mitre.org/data/definitions/915.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Passing unexposed model attributes (`isVerified`, `planTier`, `credits`) in `POST`/`PUT`/`PATCH` JSON bodies.

## 2. How Vulnerabilities Occur
Controllers pass `req.body` or `**request.json` directly into ORM `create()`/`update()` calls without field allowlisting.

## 3. Realistic Attacker Scenarios
A user updates their profile with `{"credits": 9999}` and the ORM persists `credits` alongside `displayName`.

## 4. Affected Technologies and Components
- Mongoose, Sequelize, Prisma, Django DRF, Rails ActiveRecord, Spring `@ModelAttribute`.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment with synthetic test accounts.
- **Setup & Cleanup:** Send a `PATCH` request with an extra non-editable field (e.g., `"isVerified": true`) on a test account and check whether it persists.

## 6. Expected Secure Behavior
Only explicitly allowlisted DTO/schema fields are bound and persisted.

## 7. Reliable Detection Methods
- Code review for `req.body` or `**payload` passed directly to ORM write methods.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `User.update(req.body)` in code is a *suspected weakness*. Observing `"isVerified": true` persist on a local test user is *verified evidence*.

## 9. Framework-Specific Remediation
- **Node.js/TypeScript:** Validate with Zod/Joi and pass only destructured fields to Prisma/Sequelize.
- **Python/FastAPI:** Use separate input Pydantic schemas excluding internal fields.

## 10. Regression Tests
Add tests sending extra privileged fields and asserting they are ignored or rejected with `400`/`422`.

## 11. Post-Fix Verification
Re-run the mass-assignment test and confirm internal fields remain unchanged.

## 12. False-Positive Possibilities
- ORM schemas configured with strict `fillable`/`exclude` lists.

## 13. Limitations and Untested Scenarios
- Dynamic testing is `NOT TESTED` when no local server or database is running.
