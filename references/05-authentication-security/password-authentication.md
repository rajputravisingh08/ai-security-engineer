# Password Authentication

## Standards Mapping
- **OWASP Web Security:** A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API2:2023 Broken Authentication
- **OWASP ASVS:** V2.1 Password Security
- **CWE:** CWE-916 (Use of Password Hash With Insufficient Computational Effort), CWE-256 (Plaintext Storage of a Password)
- **NIST SSDF / Digital Identity:** NIST SP 800-63B (Digital Identity Guidelines), NIST SSDF PW.4
- **MITRE ATT&CK:** T1110 (Brute Force)
- **Not Applicable:** OWASP MASVS/MASTG (server-side hashing), AI application security standards.

## Authoritative Sources
- OWASP Password Storage Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- NIST SP 800-63B (`https://pages.nist.gov/800-63-3/sp800-63b.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Offline cracking of weak hashes (MD5, SHA-1, unsalted SHA-256).
- Timing side-channel attacks on non-constant-time password/token comparisons.
- Online credential stuffing / brute force without rate limiting.

## 2. How Vulnerabilities Occur
Passwords are stored in plaintext, hashed with fast general-purpose hashes (SHA-256/MD5), or compared with `===` instead of a slow, salted memory-hard KDF (`Argon2id`, `bcrypt`, `scrypt`).

## 3. Realistic Attacker Scenarios
If a database backup leaks, weak MD5/SHA-256 hashes are cracked rapidly, exposing user passwords across services.

## 4. Affected Technologies and Components
- Any backend auth service (Node.js `bcrypt`/`argon2`, Python `passlib`/`argon2-cffi`, Django `PBKDF2`/`Argon2`, Spring `BCryptPasswordEncoder`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local or explicitly authorized staging environment.
- **Setup & Cleanup:** Inspect password hashing configuration and test-user database records locally to verify hash algorithm prefix (e.g., `$argon2id$`, `$2b$`). Do not run high-volume brute-force/DoS against live endpoints.

## 6. Expected Secure Behavior
Passwords are hashed with `Argon2id` (preferred) or `bcrypt`/`scrypt` with per-user salts, verified in constant time, and never logged.

## 7. Reliable Detection Methods
- Static analysis/code review of registration, login, and password-reset handlers.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Importing `hashlib.md5` in an auth module is a *hypothesis*. Confirming a test user's password is stored as plaintext or unsalted MD5 in a local DB is *evidence*.

## 9. Framework-Specific Remediation
- **Python:** Use `argon2-cffi` (`PasswordHasher().hash(password)`).
- **Node.js:** Use `argon2` or `bcrypt` (cost >= 10).

## 10. Regression Tests
Add unit tests verifying password hashes use Argon2id/bcrypt and plaintext passwords are never returned in API responses or logs.

## 11. Post-Fix Verification
Create a local test user, inspect the stored hash format, and verify login succeeds with the correct password and fails with an incorrect one.

## 12. False-Positive Possibilities
- `MD5`/`SHA-256` used for non-password cache keys or file checksums.

## 13. Limitations and Untested Scenarios
- Changing password hashing algorithms for existing production users requires a migration/rehash-on-login plan (**Approval Required** for production DB/auth changes).
