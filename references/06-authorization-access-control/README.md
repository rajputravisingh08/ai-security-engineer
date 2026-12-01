# 06 — Authorization and Access Control

Load this domain when the detected stack enforces roles, permissions, multi-tenant isolation, or resource ownership.

## Implemented Categories
- [RBAC & ABAC Enforcement](rbac-abac.md) — Load when enforcing role-based or attribute-based access control policies.
- [Privilege Escalation](privilege-escalation.md) — Load when testing for vertical or horizontal privilege escalation across user tiers or tenants.
- [Multi-Tenant Isolation](multi-tenant-isolation.md) — Load when enforcing `tenantId`/`orgId` isolation or PostgreSQL RLS.
- [Default-Deny Middleware](default-deny-middleware.md) — Load when auditing global vs. per-route auth guards.
