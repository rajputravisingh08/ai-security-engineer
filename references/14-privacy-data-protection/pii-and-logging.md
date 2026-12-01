# PII Handling & Log Redaction

## Standards Mapping
- **OWASP Web Security:** A02:2021 Cryptographic Failures / A09:2021 Security Logging and Monitoring Failures
- **OWASP API Security:** API3:2023 Broken Object Property Level Authorization
- **OWASP ASVS:** V7 Error Handling and Logging / V8 Data Protection
- **CWE:** CWE-532 (Insertion of Sensitive Information into Log File), CWE-359 (Exposure of Private Personal Information)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (focuses on defensive data minimization and log hygiene rather than an adversary TTP)
- **Not Applicable:** OWASP MASVS/MASTG (unless mobile app logs PII to `logcat`/console).

## Authoritative Sources
- OWASP Logging Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-532 (`https://cwe.mitre.org/data/definitions/532.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Sensitive data exposure in application logs (passwords, JWTs, API keys, SSNs, full credit card numbers).
- Over-collection and over-exposure of PII in API responses (`SELECT *` / returning full user objects).

## 2. How Vulnerabilities Occur
Debug logging (`console.log(req.body)`, `logger.info(user)`) prints entire request/user objects, or API serializers return internal/PII fields not needed by the UI.

## 3. Realistic Attacker Scenarios
An engineer or attacker with read access to centralized logs or an error-tracking service retrieves plaintext session tokens or user PII.

## 4. Affected Technologies and Components
- Winston, Pino, Python `logging`, Sentry, Datadog, Express/FastAPI/Django serializers.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment using **synthetic** test data only (e.g., `test@example.com`, `TestPass123!`).
- **Setup & Cleanup:** Trigger a local login/profile request and inspect local console/log output to verify secrets and PII are redacted. Never use real personal data.

## 6. Expected Secure Behavior
Secrets, tokens, passwords, and sensitive PII are redacted or omitted from logs; API responses return only explicitly allowlisted fields; retention policies are defined.

## 7. Reliable Detection Methods
- Static search for `console.log(req.body)`, `logger.*(user)`, and unredacted error stack traces.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `console.log(req.body)` in a login route is a *suspected weakness*. Observing a synthetic test password or token in local log output is *verified evidence*.

## 9. Framework-Specific Remediation
- **Node.js (Pino):** Configure `redact: ['req.headers.authorization', 'req.body.password']`.
- **Python:** Use explicit DTOs/Pydantic response models (`response_model=PublicUser`) and custom logging filters to mask sensitive keys.

## 10. Regression Tests
Add unit tests capturing log output during a synthetic login/error flow and asserting passwords/tokens do not appear.

## 11. Post-Fix Verification
Re-run the synthetic log-inspection test and confirm sensitive fields are `[REDACTED]` or absent.

## 12. False-Positive Possibilities
- Logging non-sensitive request IDs or anonymized user IDs.

## 13. Limitations and Untested Scenarios
- Third-party APM/log-collector pipelines outside the repository are `NOT TESTED`.
