# SQL Injection

## Standards Mapping
- **OWASP Web Security:** A03:2021 Injection
- **OWASP API Security:** API8:2023 Security Misconfiguration (where applicable)
- **OWASP ASVS:** V5.3 Output Encoding and Injection Prevention
- **CWE:** CWE-89 (SQL Injection)
- **NIST SSDF:** PW.4, PW.7
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application)
- **Not Applicable:** OWASP MASVS/MASTG (except local SQLite on mobile, covered in mobile modules), AI application security standards (unless LLM-generated SQL is executed directly).

## Authoritative Sources
- OWASP SQL Injection Prevention Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-89 (`https://cwe.mitre.org/data/definitions/89.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- In-band (error-based, UNION-based), blind boolean-based, and time-based SQL injection.
- Second-order SQL injection via stored user input interpolated into later queries.

## 2. How Vulnerabilities Occur
User input is concatenated or formatted directly into SQL strings (`f"SELECT * FROM users WHERE id = {user_id}"`) instead of using parameterized queries / prepared statements, or passed unsafely into ORM raw-query methods (`sequelize.query`, `cursor.execute` with `%` or `+`).

## 3. Realistic Attacker Scenarios
An attacker sends `' OR '1'='1` or `1; --` in a login or search parameter to bypass authentication or read unauthorized rows.

## 4. Affected Technologies and Components
- PostgreSQL, MySQL, SQLite, SQL Server, Oracle; ORMs (Prisma `$queryRawUnsafe`, Sequelize `query`, Django `raw()`/`extra()`, SQLAlchemy `text()`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local database or explicitly authorized staging environment only.
- **Setup & Cleanup:** Use benign syntax/boolean probes (e.g., `'`, `' OR '1'='1`, `' AND '1'='2`) on a local test database. Never run `DROP`, `DELETE`, `SLEEP()`/`WAITFOR` DoS payloads, or data-exfiltration queries.

## 6. Expected Secure Behavior
All SQL queries use parameterized placeholders (`$1`, `?`, `%s` bound by driver) or safe ORM query builders; dynamic identifiers (table/column names for `ORDER BY`) are validated against a strict allowlist.

## 7. Reliable Detection Methods
- Static analysis (Semgrep rules for string interpolation in SQL sinks).
- Code review of all raw SQL calls and ORM escape hatches.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** String interpolation in a query is a *hypothesis*. Observing a SQL syntax error or altered boolean response on a local test DB is *evidence*. Dumping tables is *exploitation* and is not required.

## 9. Framework-Specific Remediation
- **Python (psycopg/sqlite3):** `cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))`
- **Node.js (pg/mysql2):** `pool.query("SELECT * FROM users WHERE id = $1", [userId])`
- **Prisma:** Use `prisma.user.findUnique(...)` or tagged template `prisma.$queryRaw`, never `$queryRawUnsafe`.

## 10. Regression Tests
Add integration tests passing `' OR '1'='1` and `'; --` into query parameters and asserting no SQL error occurs and unauthorized records are not returned.

## 11. Post-Fix Verification
Re-run the local boolean/syntax probe and regression tests; confirm the query treats input as a literal value.

## 12. False-Positive Possibilities
- Static strings concatenated only with internal constants or allowlisted column names.

## 13. Limitations and Untested Scenarios
- Stored procedures containing dynamic `EXEC()` inside the database may not be visible in application-layer SAST.
- Dynamic DB testing is `NOT TESTED` when no local database instance is running.
