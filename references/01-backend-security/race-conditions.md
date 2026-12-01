# Race Conditions & TOCTOU

## Standards Mapping
- **OWASP Web Security:** A04:2021 Insecure Design
- **OWASP API Security:** API4:2023 Unrestricted Resource Consumption / API6:2023 Unrestricted Access to Sensitive Business Flows
- **OWASP ASVS:** V11 Business Logic
- **CWE:** CWE-362 (Concurrent Execution using Shared Resource with Improper Synchronization), CWE-367 (TOCTOU)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (application logic concurrency flaw)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- CWE-362 (`https://cwe.mitre.org/data/definitions/362.html`) — Version/Date: `NOT TESTED` (live version not fetched)
- CWE-367 (`https://cwe.mitre.org/data/definitions/367.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Time-of-Check to Time-of-Use (TOCTOU) in balance/inventory/coupon checks.
- Parallel request races bypassing single-use limits.

## 2. How Vulnerabilities Occur
Code reads a state (`if balance >= amount`), performs an async operation, and then updates the state (`balance -= amount`) without a database transaction, row lock, or atomic conditional update.

## 3. Realistic Attacker Scenarios
Two concurrent local requests redeem the same single-use synthetic coupon before the first request marks it `used = true`.

## 4. Affected Technologies and Components
- Node.js/Express, Python/FastAPI/Django, PostgreSQL/MySQL/MongoDB/Redis.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment with synthetic test data.
- **Setup & Cleanup:** Send 2–5 concurrent requests against a local test endpoint using synthetic test records, then check whether the invariant (e.g., single-use) was violated. Never run high-volume DoS traffic.

## 6. Expected Secure Behavior
State transitions use atomic database updates (`UPDATE ... WHERE balance >= amount`), pessimistic row locks (`SELECT ... FOR UPDATE`), or idempotency keys.

## 7. Reliable Detection Methods
- Code review of check-then-act sequences lacking transactions or atomic `WHERE` conditions.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Non-atomic read-then-write in code is a *suspected weakness*. Observing 2 concurrent local requests both succeed on a single-use synthetic resource is *verified evidence*.

## 9. Framework-Specific Remediation
- **SQL/Prisma:** Wrap in `prisma.$transaction` or use atomic `updateMany` with `where: { id, used: false }`.
- **SQLAlchemy:** Use `with_for_update()` inside a transaction.

## 10. Regression Tests
Add a concurrency test firing 2 parallel requests on a synthetic single-use resource and asserting only 1 succeeds.

## 11. Post-Fix Verification
Re-run the 2-request concurrency test and confirm strict invariant enforcement.

## 12. False-Positive Possibilities
- Endpoints already protected by DB unique constraints or serialized queue workers.

## 13. Limitations and Untested Scenarios
- Timing-dependent races may not reproduce deterministically in single-threaded local runs.
