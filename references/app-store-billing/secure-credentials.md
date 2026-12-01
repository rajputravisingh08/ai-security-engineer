# Secure Credentials & Secret Hygiene

1. **Attack techniques and vulnerability classes:** Hardcoded billing/store private keys in source or mobile binaries, committed `.p8`/service-account JSON files, secret leakage in logs/reports.
2. **How vulnerabilities occur:** Embedding Stripe secret keys, App Store Connect `.p8` keys, or GCP service-account JSON in client apps, `.env` files tracked by Git, or debug logs.
3. **Realistic attacker scenarios:** An attacker decompiles a mobile app or scrapes a public repo, extracts a service-account JSON or Stripe secret key, and issues refunds or reads customer data.
4. **Affected technologies and components:** `.env`, `.p8` keys, GCP service-account JSON, AWS IAM keys, Stripe/RevenueCat/Paddle/Supabase secret keys, CI/CD secrets.
5. **Safe, authorized testing procedures:** Run local secret scanners (`gitleaks`, `structure_validator.py`) and inspect `.gitignore` without reading or printing secret values.
6. **Expected secure behavior:** Store secrets in platform secret managers or ignored local env files; never request, print, log, or serialize secret values in chat or reports.
7. **Reliable detection methods:** Scan repo for key patterns (`sk_live_`, `BEGIN PRIVATE KEY`, `"type": "service_account"`) and check `.gitignore` coverage.
8. **Finding verification:** Confirm whether a secret pattern or unignored credential file exists in the repository (without printing the secret value).
9. **Framework-specific remediation:** Move secrets to environment variables / secret managers, add patterns to `.gitignore`, and request user approval for credential rotation.
10. **Regression tests:** Verify `.gitignore` blocks `.env`, `*.p8`, and service-account JSON files, and that report generators redact secret-like values.
11. **Post-fix verification:** Re-run secret scan and `.gitignore` validation to confirm clean state.
12. **False-positive possibilities:** Publishable/public keys (e.g., `pk_test_`, `pk_live_`) or mock test fixtures clearly marked as fake.
13. **Limitations and untested scenarios:** External secret-manager IAM policies and live key rotation are `NOT TESTED` offline.

**Standards Mapping:** OWASP ASVS V2/V14, MASVS-STORAGE, CWE-798 (Use of Hard-coded Credentials), NIST SSDF PS.1, MITRE ATT&CK T1552.
