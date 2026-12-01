# CORS & API Security Headers

## Standards Mapping
- **OWASP API Security:** API8:2023 Security Misconfiguration
- **OWASP Web Security:** A05:2021 Security Misconfiguration
- **OWASP ASVS:** V14.4 HTTP Security Headers / V14.5 HTTP Request Header Validation
- **CWE:** CWE-942 (Permissive Cross-domain Policy with Untrusted Domains), CWE-346 (Origin Validation Error)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (browser/API configuration control)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP HTML5 Security Cheat Sheet — CORS (`https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-942 (`https://cwe.mitre.org/data/definitions/942.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Reflecting arbitrary `Origin` headers with `Access-Control-Allow-Credentials: true`.
- Allowing `Access-Control-Allow-Origin: null` or wildcard `*` on authenticated endpoints.

## 2. How Vulnerabilities Occur
Developers enable `cors({ origin: true, credentials: true })` to silence local browser CORS errors and ship it to staging/production.

## 3. Realistic Attacker Scenarios
A malicious site makes a credentialed `fetch()` to `https://api.example.local/me` and reads the response because the API reflects the attacker's `Origin` with `Allow-Credentials: true`.

## 4. Affected Technologies and Components
- Express (`cors`), FastAPI (`CORSMiddleware`), Django (`django-cors-headers`), Nginx/API Gateway.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Send a local `curl -H "Origin: https://evil.example" -I http://localhost:<port>/api/me` and inspect `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials`.

## 6. Expected Secure Behavior
`Access-Control-Allow-Origin` matches only an explicit allowlist of trusted origins; `null` is never allowed; `credentials: true` is never paired with `*` or reflected origins.

## 7. Reliable Detection Methods
- Code review of CORS middleware configuration and `curl -I` header checks.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `origin: true` in `cors()` is a *suspected weakness*. Observing `Access-Control-Allow-Origin: https://evil.example` and `Access-Control-Allow-Credentials: true` in a local `curl -I` response is *verified evidence*.

## 9. Framework-Specific Remediation
- **Express:** `cors({ origin: ['https://app.example.com'], credentials: true })`
- **FastAPI:** `CORSMiddleware(allow_origins=["https://app.example.com"], allow_credentials=True)`

## 10. Regression Tests
Add integration tests sending `Origin: https://untrusted.example` and asserting `Access-Control-Allow-Origin` is not echoed.

## 11. Post-Fix Verification
Re-run the `Origin` header test and confirm untrusted origins are not allowed.

## 12. False-Positive Possibilities
- Public read-only APIs intentionally using `Access-Control-Allow-Origin: *` without credentials.

## 13. Limitations and Untested Scenarios
- Live header checks are `NOT TESTED` when no local server is running.
