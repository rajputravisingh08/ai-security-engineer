# Encryption & Key Management

## Standards Mapping
- **OWASP Web Security:** A02:2021 Cryptographic Failures
- **OWASP API Security:** Not Applicable (cryptographic/key management control)
- **OWASP ASVS:** V6 Stored Cryptography
- **CWE:** CWE-321 (Use of Hard-coded Cryptographic Key), CWE-327 (Use of a Broken or Risky Cryptographic Algorithm)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1552.001 (Credentials In Files)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Cryptographic Storage Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-327 (`https://cwe.mitre.org/data/definitions/327.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Hardcoded encryption keys or static IVs/nonces in source code.
- Weak/deprecated ciphers (ECB mode, DES, RC4, MD5/SHA-1 for integrity).

## 2. How Vulnerabilities Occur
Developers hardcode AES keys or reuse static IVs (`Buffer.alloc(16, 0)`), or use `AES-ECB` which leaks plaintext patterns.

## 3. Realistic Attacker Scenarios
A hardcoded encryption key committed to the repository allows anyone with repo access to decrypt stored synthetic records.

## 4. Affected Technologies and Components
- Node.js `crypto`, Python `cryptography`/`pycryptodome`, Java `Cipher`, Go `crypto/aes`.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local repository and synthetic test keys only.
- **Setup & Cleanup:** Search code for hardcoded keys, static IVs, and `ECB`/`DES`/`RC4`. **Never** rotate production credentials or keys without explicit user approval (`docs/approval-policy.md`).

## 6. Expected Secure Behavior
Use authenticated encryption (`AES-256-GCM` or `ChaCha20-Poly1305`) with unique random nonces per encryption and keys loaded from a KMS/secret manager.

## 7. Reliable Detection Methods
- Secret scanning (Gitleaks) and static analysis (Semgrep rules for weak ciphers/static IVs).

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `Cipher.getInstance("AES/ECB/PKCS5Padding")` or a hardcoded key string in source code is *verified evidence*.

## 9. Framework-Specific Remediation
- **Python (`cryptography`):** Use `AESGCM` with `os.urandom(12)` nonce and env/KMS-managed key.
- **Node.js (`crypto`):** Use `crypto.createCipheriv('aes-256-gcm', key, crypto.randomBytes(12))`.

## 10. Regression Tests
Add unit tests verifying unique ciphertexts for identical plaintexts (random nonce) and authenticated tag verification.

## 11. Post-Fix Verification
Re-run unit tests and secret scan; confirm no hardcoded keys or weak ciphers remain.

## 12. False-Positive Possibilities
- Deterministic test vectors inside unit test files clearly marked as synthetic fixtures.

## 13. Limitations and Untested Scenarios
- Cloud KMS key-rotation schedules are `NOT TESTED` from application code alone.
