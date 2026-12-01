# Refresh Token Rotation

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication
- **OWASP ASVS:** V3.3 Session Logout and Timeout / V3.5 Token-Based Session Management
- **CWE:** CWE-384 (Session Fixation), CWE-613 (Insufficient Session Expiration)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1528 (Steal Application Access Token)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OAuth 2.0 Security Best Current Practice — RFC 9700 (`https://datatracker.ietf.org/doc/html/rfc9700`) — Version/Date: `NOT TESTED` (live RFC not fetched)
- OWASP Session Management Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Reusing a refresh token indefinitely without rotation.
- Failing to detect refresh-token replay (reuse of an already-rotated token).

## 2. How Vulnerabilities Occur
The `/auth/refresh` endpoint issues a new access token while keeping the same long-lived refresh token active, or does not revoke the token family on reuse.

## 3. Realistic Attacker Scenarios
A synthetic refresh token is used twice in a local test; both calls succeed instead of the second call revoking the session family.

## 4. Affected Technologies and Components
- Custom JWT/refresh-token endpoints, Redis/DB token stores, Auth.js, Passport, FastAPI/Django JWT.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment with synthetic tokens only.
- **Setup & Cleanup:** Exchange a synthetic refresh token once, then replay the old refresh token and verify it is rejected (`401`). Never use live user tokens.

## 6. Expected Secure Behavior
Each refresh issues a new refresh token, invalidates the previous one, and revokes the entire token family if a previously used token is replayed.

## 7. Reliable Detection Methods
- Code review of `/auth/refresh` handler and refresh-token database/Redis schema.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Replaying a synthetic refresh token locally and receiving `200 OK` with a new access token is *verified evidence*.

## 9. Framework-Specific Remediation
- Store hashed refresh tokens with `used` / `familyId` metadata; on refresh, mark old token used and issue a new one; on replay of a used token, revoke the family.

## 10. Regression Tests
Add an integration test replaying a rotated synthetic refresh token and asserting `401` + family revocation.

## 11. Post-Fix Verification
Re-run the replay test and confirm `401` rejection.

## 12. False-Positive Possibilities
- Short-lived, sender-constrained (mTLS/DPoP) tokens managed by an external IdP.

## 13. Limitations and Untested Scenarios
- External IdP refresh rotation is `NOT TESTED` offline.
