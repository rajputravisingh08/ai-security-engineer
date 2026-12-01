# Client Exposure and Secret Boundaries

1. **Attack techniques and vulnerability classes:** Client bundle secret extraction, mobile binary reverse engineering, public-prefixed env var leakage.
2. **How vulnerabilities occur:** Placing private server credentials (service-account JSON, DB passwords, Admin SDK keys, signing/payment secrets) in frontend/mobile builds or `NEXT_PUBLIC_` / `VITE_` / `REACT_APP_` env vars.
3. **Realistic attacker scenarios:** An attacker inspects a production JS bundle or decompiles an APK/IPA, extracts an Admin SDK or private API key, and bypasses backend authorization.
4. **Affected technologies and components:** Web SPAs/SSR (`Next.js`, `Vite`, `React`), mobile apps (`Android`, `iOS`, `Flutter`, `React Native`), CI/CD build configs.
5. **Safe, authorized testing procedures:** Scan source, build configs, and `.gitignore` locally without printing secret values.
6. **Expected secure behavior:** Ship only public client identifiers (with provider restrictions/rules) to clients; keep private credentials in server/secret-manager environments.
7. **Reliable detection methods:** Search client-bundled files and public env prefixes for private key markers (`BEGIN PRIVATE KEY`, `service_account`, `sk_live_`).
8. **Finding verification:** Confirm the credential is in a client-shipped artifact or tracked config (without printing the secret value).
9. **Framework-specific remediation:** Move privileged calls to a trusted backend; rotate exposed credentials with user approval.
10. **Regression tests:** Verify `.gitignore` and CI secret-scanning rules block client-bundle secret inclusion.
11. **Post-fix verification:** Re-scan client build/config and confirm private keys are absent.
12. **False-positive possibilities:** Publishable/public client keys intentionally designed for client use (e.g., Firebase web `apiKey`, Stripe `pk_test_`).
13. **Limitations and untested scenarios:** Live cloud key rotation and compiled production binaries not built locally are `NOT TESTED`.

**Standards Mapping:** OWASP MASVS-STORAGE, ASVS V14, CWE-798, NIST SSDF PS.1, MITRE ATT&CK T1552.

## Authoritative Sources
- OWASP MASVS (Mobile Application Security Verification Standard) — `https://mas.owasp.org/MASVS/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- OWASP ASVS (Application Security Verification Standard) — `https://owasp.org/www-project-application-security-verification-standard/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- NIST Secure Software Development Framework (SSDF) — `https://csrc.nist.gov/projects/ssdf` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-798 (Use of Hard-coded Credentials) — `https://cwe.mitre.org/data/definitions/798.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE ATT&CK T1552 (Unsecured Credentials) — `https://attack.mitre.org/techniques/T1552/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
