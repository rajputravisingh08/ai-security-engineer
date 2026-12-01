# Error Handling & Logging

## Standards Mapping
- **OWASP Web Security:** A05:2021 Security Misconfiguration / A09:2021 Security Logging and Monitoring Failures
- **OWASP API Security:** API8:2023 Security Misconfiguration
- **OWASP ASVS:** V7 Error Handling and Logging
- **CWE:** CWE-209 (Generation of Error Message Containing Sensitive Information), CWE-532 (Insertion of Sensitive Information into Log File)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (defensive observability and information-disclosure control)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Error Handling Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-209 (`https://cwe.mitre.org/data/definitions/209.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Stack trace, SQL query, or file-path disclosure in HTTP 500 responses.
- Debug mode (`DEBUG=True`) enabled in non-local configs.

## 2. How Vulnerabilities Occur
Unhandled exceptions bubble up to default framework error handlers or custom `catch` blocks that return `err.stack` or `str(e)` to the client.

## 3. Realistic Attacker Scenarios
An attacker sends a malformed parameter to a local endpoint and receives a full stack trace revealing internal file paths, library versions, and SQL structure.

## 4. Affected Technologies and Components
- Express, Django (`DEBUG=True`), Flask, FastAPI, Spring Boot, Laravel (`APP_DEBUG=true`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment using synthetic inputs.
- **Setup & Cleanup:** Trigger a benign 400/500 error locally and inspect the HTTP response body and local logs. Never expose real secrets or personal data.

## 6. Expected Secure Behavior
Clients receive generic error messages with a correlation ID; detailed stack traces are logged server-side only with secrets/PII redacted.

## 7. Reliable Detection Methods
- Code review of global error handlers and config files (`DEBUG=True`, `APP_DEBUG=true`).

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `res.status(500).json({ error: err.stack })` in code is *verified evidence* of verbose error disclosure.

## 9. Framework-Specific Remediation
- **Express:** Add a global error middleware returning `{ error: "Internal Server Error", requestId }` in production.
- **Django/Flask:** Set `DEBUG = False` in production settings and use custom 500 handlers.

## 10. Regression Tests
Add a test triggering an unhandled exception and asserting `500` response does not contain stack traces or file paths.

## 11. Post-Fix Verification
Re-run the error-trigger test and confirm generic response + server-side log entry.

## 12. False-Positive Possibilities
- Intentional development-mode error pages gated behind `NODE_ENV === 'development'`.

## 13. Limitations and Untested Scenarios
- External log-aggregation pipelines are `NOT TESTED` from repository inspection alone.
