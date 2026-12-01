# Origin, Device, and Abuse Controls

1. **Attack techniques and vulnerability classes:** Spoofed `Origin`/`Referer`/`User-Agent`/device IDs, CORS misinterpretation, stolen bearer token replay.
2. **How vulnerabilities occur:** Treating CORS, IP addresses, browser fingerprints, or User-Agent headers as authentication or authorization.
3. **Realistic attacker scenarios:** An attacker replays a valid bearer token from `curl` or another client, bypassing frontend-only origin/fingerprint checks.
4. **Affected technologies and components:** Web/mobile APIs, CORS middleware, API gateways, Firebase App Check, device attestation.
5. **Safe, authorized testing procedures:** Test endpoints with missing/spoofed `Origin`, `User-Agent`, and valid/invalid tokens in local/staging environments.
6. **Expected secure behavior:** Enforce real token/session authorization; use CORS, CSRF, rate limiting, App Check, or device attestation as defense-in-depth signals only.
7. **Reliable detection methods:** Search backend code for authorization decisions based solely on `Origin`, `X-Forwarded-For`, `User-Agent`, or client-generated device IDs.
8. **Finding verification:** Confirm an unauthenticated request with a spoofed `Origin`/`User-Agent` cannot access protected resources.
9. **Framework-specific remediation:** Replace header/IP-based trust with authenticated principal + authorization checks; add endpoint-appropriate rate limits.
10. **Regression tests:** Test spoofed headers and bounded rate-limit behavior locally.
11. **Post-fix verification:** Re-run header-spoofing tests and confirm authorization still depends on verified identity.
12. **False-positive possibilities:** Gateway-level IP allowlisting for internal-only admin networks paired with strong auth.
13. **Limitations and untested scenarios:** Live CDN/WAF/App Check attestation tokens are `NOT TESTED` offline.

**Standards Mapping:** OWASP API8:2023, ASVS V14, CWE-346 / CWE-290, NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.

## Authoritative Sources
- OWASP API Security Top 10 (API8:2023 Security Misconfiguration) — `https://owasp.org/API-Security/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- OWASP ASVS (Application Security Verification Standard) — `https://owasp.org/www-project-application-security-verification-standard/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- NIST SSDF — `https://csrc.nist.gov/projects/ssdf` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-346 / CWE-290 — `https://cwe.mitre.org/data/definitions/346.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-290 (Authentication Bypass by Spoofing) — `https://cwe.mitre.org/data/definitions/290.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
