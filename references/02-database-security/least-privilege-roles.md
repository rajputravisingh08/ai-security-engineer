# Database Least-Privilege Roles

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control / A05:2021 Security Misconfiguration
- **OWASP API Security:** API8:2023 Security Misconfiguration
- **OWASP ASVS:** V1 / V6 / V14 Configuration & Data Access
- **CWE:** CWE-250 (Execution with Unnecessary Privileges), CWE-732 (Incorrect Permission Assignment)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- PostgreSQL Documentation — Database Roles (`https://www.postgresql.org/docs/current/user-manag.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-250 (`https://cwe.mitre.org/data/definitions/250.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Application connecting as `postgres`, `root`, or `sa` superuser.
- Over-privileged service accounts able to `DROP` tables, read `pg_catalog`, or access other tenants' schemas.

## 2. How Vulnerabilities Occur
Default Docker Compose or local dev configs use the database superuser in `DATABASE_URL`, and that pattern is carried into staging/production.

## 3. Realistic Attacker Scenarios
If an application SQL injection occurs, a superuser DB connection allows reading/modifying all databases on the server instead of being restricted to app tables.

## 4. Affected Technologies and Components
- PostgreSQL, MySQL, MongoDB, SQL Server, Supabase (`service_role` vs. `anon` key).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local configuration review or local test DB only.
- **Setup & Cleanup:** Inspect `DATABASE_URL`, `docker-compose.yml`, and migration scripts for superuser credentials. Never modify production DB roles without explicit approval.

## 6. Expected Secure Behavior
The runtime application uses a dedicated, non-superuser role granted only `SELECT, INSERT, UPDATE, DELETE` on required tables; schema migrations use a separate migration role.

## 7. Reliable Detection Methods
- Inspecting `.env.example`, `docker-compose.yml`, and DB init scripts.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `DATABASE_URL=postgres://postgres:...` in deployment config is *verified evidence* of superuser usage.

## 9. Framework-Specific Remediation
- Create a restricted role (`CREATE ROLE app_user WITH LOGIN PASSWORD ...; GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO app_user;`).

## 10. Regression Tests
Add a local DB test verifying the runtime role cannot execute `CREATE TABLE` or `DROP TABLE`.

## 11. Post-Fix Verification
Re-run the local role-privilege check and confirm DDL operations are denied.

## 12. False-Positive Possibilities
- Ephemeral local-only `docker-compose.yml` dev databases clearly separated from production.

## 13. Limitations and Untested Scenarios
- Live production DB role grants are `NOT TESTED` without explicit authorization and DB access.
