# End-to-End Trust Boundaries

1. **Attack techniques and vulnerability classes:** Client-side privileged operation bypass, missing server-side trust boundary enforcement.
2. **How vulnerabilities occur:** Executing wallet/entitlement mutations, role changes, payment verification, or private third-party API calls directly from client code.
3. **Realistic attacker scenarios:** An attacker replays or modifies a client request to grant themselves admin roles or wallet credits.
4. **Affected technologies and components:** Web/mobile clients, API gateways, serverless functions, backend services, databases.
5. **Safe, authorized testing procedures:** Map client -> backend -> auth -> database boundaries; test privileged endpoints in local fixtures/emulators with unprivileged synthetic users.
6. **Expected secure behavior:** Route privileged operations through trusted backend code (or verified provider security rules) with authenticated principal and policy checks.
7. **Reliable detection methods:** Trace privileged mutations (roles, balances, admin actions, private reads) to verify they execute server-side with authz checks.
8. **Finding verification:** Confirm an unprivileged synthetic client can or cannot invoke the privileged operation directly.
9. **Framework-specific remediation:** Move privileged logic to authenticated backend routes/Cloud Functions; enforce least-privilege rules.
10. **Regression tests:** Test unauthenticated and low-privilege access to every privileged endpoint.
11. **Post-fix verification:** Re-run privilege-escalation tests and confirm `401`/`403` rejection.
12. **False-positive possibilities:** Client UI hiding buttons while the backend still enforces authorization.
13. **Limitations and untested scenarios:** Live cloud gateway/IAM policies not deployed locally are `NOT TESTED`.

**Standards Mapping:** OWASP API5:2023 (BFLA), ASVS V4, CWE-602 / CWE-285, NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.

## Authoritative Sources
- OWASP API Security Top 10 (API5:2023 Broken Function Level Authorization) — `https://owasp.org/API-Security/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- OWASP ASVS (Application Security Verification Standard) — `https://owasp.org/www-project-application-security-verification-standard/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- NIST SSDF — `https://csrc.nist.gov/projects/ssdf` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-602 / CWE-285 — `https://cwe.mitre.org/data/definitions/602.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-285 (Improper Authorization) — `https://cwe.mitre.org/data/definitions/285.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
