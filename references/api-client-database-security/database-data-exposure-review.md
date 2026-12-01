# Database and Data-Exposure Review

1. **Attack techniques and vulnerability classes:** Public/unscoped DB reads/writes, missing RLS/Firestore rules, Admin SDK authz bypass, excessive API response fields.
2. **How vulnerabilities occur:** Deploying permissive rules (`allow read, write: if true;`), omitting RLS policies, or using Firebase/Supabase Admin SDK without explicit server-side ownership checks.
3. **Realistic attacker scenarios:** An attacker queries an unrestricted collection/table or receives sensitive fields (tokens, PII, internal flags) in an over-broad API response.
4. **Affected technologies and components:** PostgreSQL, MySQL, MongoDB, SQLite, Redis, DynamoDB, Firebase (Firestore/RTDB/Storage), Supabase.
5. **Safe, authorized testing procedures:** Review rules/schemas/queries statically; test with synthetic data in local emulators or fixtures. **Never** download or export production databases.
6. **Expected secure behavior:** Default-deny rules/RLS, least-privilege DB roles, explicit Admin SDK authz checks, bounded pagination, and minimal response projections.
7. **Reliable detection methods:** Inspect Firestore/RTDB/Storage rules, SQL RLS policies, ORM projections, and Admin SDK handlers for missing ownership/tenant filters.
8. **Finding verification:** Attempt unauthorized read/write in local emulator/fixture with synthetic records.
9. **Framework-specific remediation:**
   - **Firebase Firestore (`NOT VERIFIED` offline — verify exact rules syntax in Firebase docs):** Enforce default-deny; on **read/update/delete**, verify ownership against existing `resource.data`; on **create**, verify ownership against incoming `request.resource.data` (never rely on `resource.data` for new documents); on **update**, also ensure the incoming owner/tenant field in `request.resource.data` remains equal to the existing owner/tenant field in `resource.data` unless a separately authorized ownership-transfer workflow explicitly permits a change.
   - **Firebase Realtime Database (`NOT VERIFIED` offline):** Enforce `.read` and `.write` ownership rules per path using `auth.uid` and `$uid` path variables.
   - **Supabase / PostgreSQL RLS (`NOT VERIFIED` offline):** Enable Row-Level Security on all exposed tables and define separate `USING` (read/update/delete) and `WITH CHECK` (insert/update) policies bound to the authenticated user/tenant.
   - **Admin SDK / Privileged Backend:** Perform explicit server-side authorization checks whenever Admin SDK or `service_role` bypasses client rules. Never weaken security rules to make a test or feature pass.
10. **Regression tests:** Test unauthorized DB reads/writes, sensitive-field omission, and bounded pagination.
11. **Post-fix verification:** Re-run emulator/fixture rules tests and confirm unauthorized access is denied.
12. **False-positive possibilities:** Intentionally public read-only collections (e.g., public app config) with strict write denial.
13. **Limitations and untested scenarios:** Live production database rules/IAM are `NOT TESTED` and require approval before deployment.

**Standards Mapping:** OWASP API3:2023, ASVS V4/V8, CWE-284 / CWE-200, NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.

## Authoritative Sources
- OWASP API Security Top 10 (API3:2023 Broken Object Property Level Authorization) — `https://owasp.org/API-Security/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- OWASP ASVS (Application Security Verification Standard) — `https://owasp.org/www-project-application-security-verification-standard/` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- Firebase Security Rules Documentation — `https://firebase.google.com/docs/rules` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- PostgreSQL Row Security Policies Documentation — `https://www.postgresql.org/docs/current/ddl-rowsecurity.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-284 (Improper Access Control) — `https://cwe.mitre.org/data/definitions/284.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- MITRE CWE-200 (Exposure of Sensitive Information to an Unauthorized Actor) — `https://cwe.mitre.org/data/definitions/200.html` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
- NIST Secure Software Development Framework (SSDF) — `https://csrc.nist.gov/projects/ssdf` *(known URL; live version/date `NOT VERIFIED (offline — not fetched)`)*
