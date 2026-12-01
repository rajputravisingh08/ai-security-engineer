# Data Retention & Deletion

## Standards Mapping
- **OWASP Web Security:** A04:2021 Insecure Design / A09:2021 Security Logging and Monitoring Failures
- **OWASP API Security:** API3:2023 (data exposure)
- **OWASP ASVS:** V8 Data Protection
- **CWE:** CWE-359 (Exposure of Private Personal Information)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (privacy governance and lifecycle control)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP User Privacy Protection Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-359 (`https://cwe.mitre.org/data/definitions/359.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Incomplete account deletion (soft-delete leaves PII intact or orphaned in related tables/storage).
- Indefinite retention of expired tokens, logs, or temporary exports.

## 2. How Vulnerabilities Occur
`DELETE /api/account` only sets `deletedAt = now()` without anonymizing/purging PII or deleting uploaded files, and no TTL/cleanup job exists.

## 3. Realistic Attacker Scenarios
A synthetic test account is deleted, yet its email, profile, and uploaded files remain queryable or stored indefinitely.

## 4. Affected Technologies and Components
- PostgreSQL/MySQL/MongoDB, S3/GCS lifecycle rules, Redis TTLs, background cron/queue workers.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment using **synthetic** records only.
- **Setup & Cleanup:** Create a synthetic user + related record, trigger account deletion locally, and verify PII is purged/anonymized. **Never** delete production user data (requires explicit approval under `docs/approval-policy.md`).

## 6. Expected Secure Behavior
Account deletion cascades to or anonymizes PII across DB tables and object storage; temporary tokens/exports have explicit TTLs.

## 7. Reliable Detection Methods
- Code review of account-deletion handlers and DB schema foreign-key `ON DELETE` rules.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `DELETE /api/account` setting only `isActive = false` while leaving synthetic PII intact in local DB is *verified evidence*.

## 9. Framework-Specific Remediation
- Implement transactional deletion/anonymization of PII fields and cascade cleanup of user-owned storage objects.

## 10. Regression Tests
Add an integration test creating a synthetic user, calling delete, and asserting PII fields are removed/anonymized.

## 11. Post-Fix Verification
Re-run the synthetic deletion test and confirm PII removal.

## 12. False-Positive Possibilities
- Legal/audit records (e.g., anonymized invoices) retained without PII per documented policy.

## 13. Limitations and Untested Scenarios
- Third-party SaaS/analytics data deletion is `NOT TESTED` from repository code alone.
