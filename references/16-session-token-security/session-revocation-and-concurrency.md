# Session Revocation & Concurrency

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication
- **OWASP ASVS:** V3.3 Session Logout and Timeout
- **CWE:** CWE-613 (Insufficient Session Expiration), CWE-384 (Session Fixation)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1539 (Steal Web Session Cookie)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Session Management Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-613 (`https://cwe.mitre.org/data/definitions/613.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Logout only clears the client cookie without invalidating the server-side session/token.
- Password change or privilege downgrade does not revoke existing active sessions.

## 2. How Vulnerabilities Occur
Stateless JWTs have no server-side revocation check, or `express-session` logout does not call `req.session.destroy()`.

## 3. Realistic Attacker Scenarios
A synthetic user logs out, but replaying their previous `Cookie` or `Authorization` header locally still accesses `/api/me`.

## 4. Affected Technologies and Components
- `express-session`, Redis session stores, stateless JWT auth, Django sessions.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment with synthetic accounts/tokens only.
- **Setup & Cleanup:** Capture a synthetic session cookie/token, call `/auth/logout`, then replay the old cookie/token against `/api/me` and check for `401`.

## 6. Expected Secure Behavior
Logout destroys server-side session state (or revokes token ID `jti` / increments `tokenVersion`); password changes invalidate all other active sessions.

## 7. Reliable Detection Methods
- Code review of `/logout`, `/change-password`, and session validation middleware.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `/logout` only calling `res.clearCookie()` without `session.destroy()` is a *suspected weakness*. Replaying the synthetic cookie locally after logout and receiving `200 OK` is *verified evidence*.

## 9. Framework-Specific Remediation
- **Express:** Call `req.session.destroy()` on logout and `res.clearCookie('sid')`.
- **JWT:** Store a `tokenVersion` on the user record (or `jti` denylist in Redis) and increment on logout/password change.

## 10. Regression Tests
Add tests verifying old session cookies/tokens return `401` after logout and after password change.

## 11. Post-Fix Verification
Re-run the post-logout replay test and confirm `401`.

## 12. False-Positive Possibilities
- Short-lived access tokens (<5 min) paired with immediate refresh-token revocation.

## 13. Limitations and Untested Scenarios
- Multi-region cache propagation delays are `NOT TESTED` in single-node local environments.
