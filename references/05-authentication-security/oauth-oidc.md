# OAuth 2.0 & OpenID Connect (OIDC)

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication
- **OWASP ASVS:** V2 / V3 Authentication & Session Management
- **CWE:** CWE-352 (CSRF), CWE-601 (Open Redirect), CWE-347 (Improper Verification of Cryptographic Signature)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1528 (Steal Application Access Token)
- **Not Applicable:** AI application security standards.

## Authoritative Sources
- OAuth 2.0 Security Best Current Practice — RFC 9700 (`https://datatracker.ietf.org/doc/html/rfc9700`) — Version/Date: `NOT TESTED` (live RFC not fetched)
- OWASP OAuth2 Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Missing `state` parameter leading to login CSRF.
- Permissive `redirect_uri` validation (open redirect / token leakage).
- Missing PKCE (`code_challenge`) on public clients.
- Unverified OIDC ID token signatures or missing `aud`/`iss`/`nonce` checks.

## 2. How Vulnerabilities Occur
Custom OAuth/OIDC callbacks skip `state` verification, accept wildcard `redirect_uri` values, or decode JWT ID tokens without verifying the provider's JWKS signature.

## 3. Realistic Attacker Scenarios
An attacker crafts a link with a missing/reused `state` parameter to bind their own OAuth account to a victim's session (login CSRF).

## 4. Affected Technologies and Components
- Custom OAuth2 clients, Passport.js, Auth.js/NextAuth, Authlib, Spring Security OAuth2, mobile OAuth flows.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment.
- **Setup & Cleanup:** Inspect the `/auth/callback` handler locally by sending a mismatched `state` parameter and verifying it is rejected.

## 6. Expected Secure Behavior
Authorization Code flow with PKCE is used; `state` and `nonce` are cryptographically random and verified; `redirect_uri` uses exact-match allowlisting; ID tokens are verified against the provider's JWKS (`iss`, `aud`, `exp`).

## 7. Reliable Detection Methods
- Code review of OAuth authorization URL generation and callback handlers.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Missing `state` check in callback code is a *hypothesis*. Completing a local callback request with a forged/missing `state` and receiving a session cookie is *evidence*.

## 9. Framework-Specific Remediation
- Use established OIDC libraries (e.g., Auth.js, Authlib, Spring Security) with PKCE enabled, strict `redirect_uri` exact matching, and full ID token signature/claim validation.

## 10. Regression Tests
Add integration tests asserting `/auth/callback` rejects missing or mismatched `state` with `400`/`403`.

## 11. Post-Fix Verification
Re-run the mismatched `state` test and confirm rejection.

## 12. False-Positive Possibilities
- Managed auth providers/SDKs that handle `state` and PKCE internally.

## 13. Limitations and Untested Scenarios
- Changing auth providers or production OAuth client configurations requires **User Approval** (`docs/approval-policy.md`).
- Live third-party IdP flows are `NOT TESTED` in offline environments.
