# MFA & Account Recovery

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication
- **OWASP ASVS:** V2.8 / V2.5 Credential Recovery & MFA
- **CWE:** CWE-287 (Improper Authentication), CWE-640 (Weak Password Recovery Mechanism)
- **NIST SSDF / Digital Identity:** NIST SP 800-63B, NIST SSDF PW.4
- **MITRE ATT&CK:** T1111 (Multi-Factor Authentication Interception), T1556 (Modify Authentication Process)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Multifactor Authentication Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- NIST SP 800-63B (`https://pages.nist.gov/800-63-3/sp800-63b.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- MFA bypass by skipping the second step (issuing a full session before MFA verification).
- Reusable or non-expiring OTP/recovery codes; predictable password-reset tokens.

## 2. How Vulnerabilities Occur
The login endpoint issues a valid session/JWT before MFA is verified, or recovery tokens are not single-use/time-limited.

## 3. Realistic Attacker Scenarios
A user with a valid password but no MFA code navigates directly to `/api/me` using the pre-MFA cookie and gains access.

## 4. Affected Technologies and Components
- Custom TOTP (`speakeasy`, `pyotp`), SMS/email OTP flows, password-reset endpoints.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment with synthetic test accounts.
- **Setup & Cleanup:** Authenticate step 1 with a synthetic account and test whether protected routes accept the pre-MFA token. Use bounded local checks only; never run high-volume OTP guessing.

## 6. Expected Secure Behavior
Pre-MFA tokens are scoped strictly to `/auth/mfa/verify`; recovery/OTP codes are cryptographically random, single-use, and short-lived.

## 7. Reliable Detection Methods
- Code review of login, MFA verification, and password-reset token generation/invalidation.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Issuing a standard session cookie at step 1 is *verified evidence* of MFA bypass risk.

## 9. Framework-Specific Remediation
- Issue a short-lived `mfa_pending` token at step 1; upgrade to a full session only after TOTP/WebAuthn verification.

## 10. Regression Tests
Add tests asserting pre-MFA tokens receive `401`/`403` on protected routes and reused recovery codes are rejected.

## 11. Post-Fix Verification
Re-run the pre-MFA route access test and confirm `401`/`403`.

## 12. False-Positive Possibilities
- Auth middleware that explicitly checks `session.mfaVerified === true` on every protected route.

## 13. Limitations and Untested Scenarios
- Live SMS/email delivery providers are `NOT TESTED` offline.
