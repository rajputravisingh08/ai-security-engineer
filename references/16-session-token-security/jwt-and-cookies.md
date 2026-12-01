# JWT & Cookie Session Security

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication
- **OWASP ASVS:** V3 Session Management
- **CWE:** CWE-614 (Sensitive Cookie in HTTPS Session Without 'Secure' Attribute), CWE-1004 (Sensitive Cookie Without 'HttpOnly' Flag), CWE-347 (Improper Verification of Cryptographic Signature)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1539 (Steal Web Session Cookie), T1528 (Steal Application Access Token)
- **Not Applicable:** AI application security standards.

## Authoritative Sources
- OWASP Session Management Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- OWASP JSON Web Token for Java Cheat Sheet / JWT BCP — RFC 8725 (`https://datatracker.ietf.org/doc/html/rfc8725`) — Version/Date: `NOT TESTED` (live RFC not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- JWT `alg: none` or algorithm confusion (`RS256` -> `HS256`), missing `exp`/`iss`/`aud` validation.
- Session cookies missing `HttpOnly`, `Secure`, or `SameSite`.
- Storing JWTs in `localStorage` (exposed to XSS) or failing to invalidate sessions on logout.

## 2. How Vulnerabilities Occur
Code uses `jwt.decode()` instead of `jwt.verify()`, omits `algorithms: ['HS256']`, or sets `res.cookie('sid', token)` without security flags.

## 3. Realistic Attacker Scenarios
An attacker modifies a JWT payload or replays a logged-out token because the server does not verify the signature, expiration, or revocation list.

## 4. Affected Technologies and Components
- `jsonwebtoken`, `jose`, `PyJWT`, `express-session`, Django sessions, NextAuth/Auth.js.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment with synthetic test tokens only.
- **Setup & Cleanup:** Inspect `Set-Cookie` headers locally and send a tampered/expired test JWT to verify rejection. Never use live user tokens.

## 6. Expected Secure Behavior
JWTs are verified with `jwt.verify()` using an explicit algorithm allowlist and `exp`/`iss`/`aud` checks; session cookies use `HttpOnly`, `Secure`, and `SameSite=Lax`/`Strict`; logout invalidates server-side session/refresh state.

## 7. Reliable Detection Methods
- Static analysis/code review for `jwt.decode`, missing `algorithms` option, and `res.cookie` calls.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `jwt.decode()` in auth middleware is a *suspected weakness*. Observing a tampered test JWT accepted with `200 OK` locally is *verified evidence*.

## 9. Framework-Specific Remediation
- **Node.js (`jsonwebtoken`):** `jwt.verify(token, secret, { algorithms: ['HS256'], issuer: 'app' })` and `res.cookie('sid', val, { httpOnly: true, secure: true, sameSite: 'lax' })`.
- **Python (`PyJWT`):** `jwt.decode(token, key, algorithms=["RS256"], audience="app")`.

## 10. Regression Tests
Add tests sending an expired JWT, a tampered-signature JWT, and checking `Set-Cookie` attributes.

## 11. Post-Fix Verification
Re-run the tampered/expired JWT and cookie-flag tests and confirm `401` rejection and secure flags.

## 12. False-Positive Possibilities
- `jwt.decode()` used only on the client UI to read non-sensitive display claims after server verification.

## 13. Limitations and Untested Scenarios
- Dynamic cookie/token replay testing is `NOT TESTED` when no local server is running.
