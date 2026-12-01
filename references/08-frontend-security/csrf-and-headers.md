# CSRF & Security Headers

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control / A05:2021 Security Misconfiguration
- **OWASP API Security:** API8:2023 Security Misconfiguration
- **OWASP ASVS:** V4.2 Operation Level Access Control / V14.4 HTTP Security Headers
- **CWE:** CWE-352 (Cross-Site Request Forgery), CWE-1021 (Improper Restriction of Rendered UI Layers / Clickjacking)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1185 (Browser Session Hijacking — related context)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Cross-Site Request Forgery Prevention Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- OWASP HTTP Headers Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Cross-Site Request Forgery (CSRF) on state-changing cookie-authenticated endpoints.
- Clickjacking via missing `X-Frame-Options` / `CSP frame-ancestors`.
- Missing `Content-Security-Policy` (CSP), `X-Content-Type-Options: nosniff`, or `Strict-Transport-Security` (HSTS).

## 2. How Vulnerabilities Occur
State-changing routes rely on ambient session cookies (`SameSite=None` or unset) without anti-CSRF tokens, or web servers omit defensive HTTP response headers.

## 3. Realistic Attacker Scenarios
A malicious third-party page submits a hidden HTML form `POST` to `https://app.local/api/account/email` using the victim's ambient session cookie.

## 4. Affected Technologies and Components
- Express (`helmet`, `csurf`/custom double-submit), Django (`CsrfViewMiddleware`), Next.js, Nginx, Apache.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Send a state-changing `POST` request locally with a missing/invalid CSRF token or inspect HTTP response headers with `curl -I http://localhost:<port>`.

## 6. Expected Secure Behavior
State-changing cookie-authenticated requests require a valid anti-CSRF token (or `SameSite=Lax`/`Strict` + custom header check), and responses include `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, and `frame-ancestors 'none'` (or `'self'`).

## 7. Reliable Detection Methods
- Inspecting middleware configuration (`helmet`, `CsrfViewMiddleware`) and HTTP response headers.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing `helmet` in `app.js` is a *suspected weakness*. Observing a local `POST` succeed without a CSRF token or `curl -I` showing missing security headers is *verified evidence*.

## 9. Framework-Specific Remediation
- **Express:** Enable `helmet()` and enforce `SameSite=Lax`/`Strict` cookies plus CSRF token validation for cookie-based forms.
- **Django:** Keep `django.middleware.csrf.CsrfViewMiddleware` enabled; configure `SECURE_CONTENT_TYPE_NOSNIFF = True` and `X_FRAME_OPTIONS = "DENY"`.

## 10. Regression Tests
Add integration tests asserting state-changing cookie requests without a CSRF token return `403` and responses include required security headers.

## 11. Post-Fix Verification
Re-run the local header check and missing-CSRF-token test; confirm `403` and expected headers.

## 12. False-Positive Possibilities
- Stateless APIs using `Authorization: Bearer <token>` headers (not ambient cookies) are generally not vulnerable to classic CSRF.

## 13. Limitations and Untested Scenarios
- Header/CSRF checks against a live server are `NOT TESTED` when no local server is running.
