# Database Encryption & Backups

## Standards Mapping
- **OWASP Web Security:** A02:2021 Cryptographic Failures
- **OWASP API Security:** Not Applicable (infrastructure/storage control)
- **OWASP ASVS:** V6 Stored Cryptography
- **CWE:** CWE-311 (Missing Encryption of Sensitive Data), CWE-319 (Cleartext Transmission of Sensitive Information)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1040 (Network Sniffing), T1005 (Data from Local System)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Cryptographic Storage Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-311 (`https://cwe.mitre.org/data/definitions/311.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Unencrypted database connections (`sslmode=disable`).
- Unencrypted backups or backup files committed to repositories / public buckets.

## 2. How Vulnerabilities Occur
Connection strings disable TLS for convenience, or `pg_dump`/`mysqldump` scripts store plaintext `.sql` backups in web-accessible or unencrypted locations.

## 3. Realistic Attacker Scenarios
A plaintext `.sql` backup file left in a public directory or repo exposes synthetic/real user records.

## 4. Affected Technologies and Components
- PostgreSQL, MySQL, MongoDB, Redis, AWS RDS, Cloud SQL, S3/GCS backup scripts.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local configuration review using synthetic data only.
- **Setup & Cleanup:** Inspect connection strings for `sslmode=disable` and search the repo for `.sql`/`.dump` files. Never access real backups or personal data.

## 6. Expected Secure Behavior
DB connections enforce TLS (`sslmode=require` or `verify-full`); backups are encrypted at rest and stored in private, access-controlled storage.

## 7. Reliable Detection Methods
- Static search for `sslmode=disable`, `tls=false`, and committed `.sql`/`.bak` files.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `sslmode=disable` in a production/staging config is *verified evidence* of cleartext DB transport configuration.

## 9. Framework-Specific Remediation
- Enforce `sslmode=require` (or `verify-full`) in DB connection strings and remove any `.sql`/`.dump` artifacts from the repository.

## 10. Regression Tests
Add a config-validation test asserting `sslmode=disable` is not present in non-local configs.

## 11. Post-Fix Verification
Re-run the config-validation check and confirm TLS is required.

## 12. False-Positive Possibilities
- `localhost` dev containers where TLS is terminated at a local sidecar.

## 13. Limitations and Untested Scenarios
- Cloud-provider KMS encryption-at-rest settings are `NOT TESTED` from repository files alone.
