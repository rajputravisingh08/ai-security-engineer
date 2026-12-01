# Cross-Client Authorization Testing (BOLA / IDOR & Tokens)

1. **Attack techniques and vulnerability classes:** Broken Object Level Authorization (BOLA/IDOR), client-supplied `userId` spoofing, unverified JWT/session claims.
2. **How vulnerabilities occur:** Trusting a client-supplied `userId`/`accountId`/`orderId`/`walletId`/`organizationId` without verifying ownership against the verified session/token.
3. **Realistic attacker scenarios:** Synthetic User A authenticates and requests User B's `profileId`, `orderId`, or `documentId` by swapping the ID in the path/body/query.
4. **Affected technologies and components:** REST/GraphQL/RPC endpoints, token/session middleware, SQL/NoSQL queries, Firestore/RLS rules.
5. **Safe, authorized testing procedures:** Use two synthetic identities (User A and User B) in local fixtures, emulators, or authorized staging to test own-object access vs. cross-user access.
6. **Expected secure behavior:** Derive identity from the verified token/session (validating signature, `exp`, `iss`, `aud`, scopes); authorize exact object ownership and tenant boundaries server-side.
7. **Reliable detection methods:** Audit every endpoint accepting an object ID (`userId`, `orderId`, `fileId`, `organizationId`, etc.) for ownership/tenant checks.
8. **Finding verification:** Confirm User A receives `403`/`404` when accessing User B's synthetic object.
9. **Framework-specific remediation:** Scope queries by `authenticated_user_id` / `tenant_id`; enforce server-side ownership checks and token validation.
10. **Regression tests:** Test anonymous, expired/wrong-aud/wrong-iss tokens, own-object access, and cross-user/cross-tenant access.
11. **Post-fix verification:** Re-run two-identity BOLA/IDOR tests and confirm cross-user access is denied.
12. **False-positive possibilities:** Publicly intended resources (e.g., public catalog items) where cross-user read is expected.
13. **Limitations and untested scenarios:** Production multi-tenant data isolation is `NOT TESTED` without authorized staging.

**Standards Mapping:** OWASP API1:2023 (BOLA), ASVS V4, CWE-639, NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.

## Authoritative Sources
- OWASP API Security Top 10 (API1:2023 Broken Object Level Authorization) — `https://owasp.org/API-Security/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- OWASP ASVS (Application Security Verification Standard) — `https://owasp.org/www-project-application-security-verification-standard/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- NIST SSDF — `https://csrc.nist.gov/projects/ssdf` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-639 (Authorization Bypass Through User-Controlled Key) — `https://cwe.mitre.org/data/definitions/639.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
