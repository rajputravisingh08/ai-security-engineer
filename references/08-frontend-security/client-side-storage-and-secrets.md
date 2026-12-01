# Client-Side Storage & Secrets

## Standards Mapping
- **OWASP Web Security:** A02:2021 Cryptographic Failures / A05:2021 Security Misconfiguration
- **OWASP API Security:** Not Applicable (client-side browser storage)
- **OWASP ASVS:** V8.2 Client-Side Data Protection
- **CWE:** CWE-922 (Insecure Storage of Sensitive Information), CWE-798 (Use of Hard-coded Credentials)
- **NIST SSDF:** PW.4, PW.7
- **MITRE ATT&CK:** T1552.001 (Credentials In Files)
- **Not Applicable:** OWASP MASVS/MASTG (mobile storage covered in Android/iOS modules), AI application security standards.

## Authoritative Sources
- OWASP HTML5 Security Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-798 (`https://cwe.mitre.org/data/definitions/798.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Hardcoded API keys/secrets in frontend bundles (`NEXT_PUBLIC_`, `VITE_`, `REACT_APP_`).
- Storing session tokens or PII in `localStorage` / `sessionStorage` (accessible to any XSS).

## 2. How Vulnerabilities Occur
Developers place private/admin API keys in client-side `.env` variables or store JWTs in `localStorage` for convenience.

## 3. Realistic Attacker Scenarios
Anyone inspecting the built JS bundle extracts a hardcoded service key, or an XSS payload reads `localStorage.getItem('token')`.

## 4. Affected Technologies and Components
- React, Next.js (`NEXT_PUBLIC_*`), Vite (`VITE_*`), Vue, Angular, browser `localStorage`/`sessionStorage`.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local repository and local dev build only.
- **Setup & Cleanup:** Search frontend source and `NEXT_PUBLIC_`/`VITE_` env vars for secret key patterns. Never use or test extracted live credentials.

## 6. Expected Secure Behavior
Private API keys stay strictly on the backend; session tokens use `HttpOnly` cookies rather than `localStorage`.

## 7. Reliable Detection Methods
- Secret scanning (Gitleaks) and code review of `localStorage.setItem` and `NEXT_PUBLIC_*` / `VITE_*` variables.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** A `VITE_SECRET_KEY` in frontend code is *verified evidence* of client-side secret exposure.

## 9. Framework-Specific Remediation
- Move secret-bearing API calls to backend proxy routes; use `HttpOnly; Secure; SameSite=Lax` cookies for sessions.

## 10. Regression Tests
Add a CI check/test ensuring `NEXT_PUBLIC_`/`VITE_` env vars do not contain private key prefixes.

## 11. Post-Fix Verification
Re-run secret scan / grep on frontend bundle and confirm no private keys remain.

## 12. False-Positive Possibilities
- Intentionally public client identifiers (e.g., Firebase public `apiKey`, Stripe publishable `pk_test_...`).

## 13. Limitations and Untested Scenarios
- Third-party analytics scripts' runtime storage is `NOT TESTED` in static review.
