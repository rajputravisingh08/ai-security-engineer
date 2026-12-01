# Brute-Force & Credential-Stuffing Protection

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication / API4:2023
- **OWASP ASVS:** V2.2 General Authenticator Security
- **CWE:** CWE-307 (Improper Restriction of Excessive Authentication Attempts)
- **NIST SSDF / Digital Identity:** NIST SP 800-63B, NIST SSDF PW.4
- **MITRE ATT&CK:** T1110 (Brute Force)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Authentication Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-307 (`https://cwe.mitre.org/data/definitions/307.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Unthrottled online password/OTP guessing.
- Account enumeration via distinct error messages or response timing.

## 2. How Vulnerabilities Occur
Login and reset endpoints lack per-account/per-IP rate limiting, exponential backoff, or generic error responses.

## 3. Realistic Attacker Scenarios
An automated script tests common passwords against a synthetic account without triggering `429 Too Many Requests` or temporary lockout.

## 4. Affected Technologies and Components
- Express (`express-rate-limit`), FastAPI (`slowapi`), Django (`django-axes`), Redis-backed counters.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Bounded local fixture only with synthetic test accounts.
- **Setup & Cleanup:** Send a small, bounded sequence (e.g., 5–6 failed attempts against a local fixture with a low test threshold like 3) to verify `429`/lockout. **Never** perform high-volume authentication attempts.

## 6. Expected Secure Behavior
Failed login/OTP attempts are throttled (`429` or temporary lockout), and login errors use generic messages (`"Invalid credentials"`).

## 7. Reliable Detection Methods
- Code review of `/login`, `/forgot-password`, and `/verify-otp` for rate-limiters and error messages.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing rate-limiter on `/login` is a *suspected weakness*. Observing 6 consecutive failed local attempts without `429` when a threshold is expected is *verified evidence*.

## 9. Framework-Specific Remediation
- **Express:** Apply `express-rate-limit` + per-account Redis backoff on `/login`.
- **Django:** Enable `django-axes` or DRF `AnonRateThrottle`/`UserRateThrottle`.

## 10. Regression Tests
Add a local test sending 4+ failed synthetic logins and asserting `429` is returned.

## 11. Post-Fix Verification
Re-run the bounded local test and confirm `429` + generic error message.

## 12. False-Positive Possibilities
- Rate limiting enforced upstream at Cloudflare/API Gateway/Nginx.

## 13. Limitations and Untested Scenarios
- Upstream WAF/gateway throttling is `NOT TESTED` from application code alone.
