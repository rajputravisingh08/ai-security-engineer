# 02 — Database Security

Load this domain when the detected stack includes SQL or NoSQL databases (PostgreSQL, MySQL, SQLite, MongoDB, Redis, Supabase).

## Implemented Categories
- [SQL Injection](sql-injection.md) — Load when using relational databases, raw SQL, or ORM raw-query escape hatches.
- [NoSQL Injection](nosql-injection.md) — Load when using document/key-value stores (e.g., MongoDB) with user-controlled query objects or filters.
- [Database Least-Privilege Roles](least-privilege-roles.md) — Load when reviewing database connection strings, roles, and permissions.
- [Database Encryption & Backups](encryption-and-backups.md) — Load when reviewing TLS settings (`sslmode`) and backup handling.
