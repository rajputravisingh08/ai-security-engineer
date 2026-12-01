# 04 — API Security

Load this domain when the detected stack exposes REST, GraphQL, RPC, or WebSocket endpoints.

## Implemented Categories
- [Broken Object Level Authorization (BOLA / IDOR)](bola-idor.md) — Load when endpoints accept object IDs (path, query, or body) to read or mutate resources.
- [Broken Function Level Authorization (BFLA)](broken-function-level-authorization.md) — Load when endpoints expose admin, privileged, or role-restricted actions.
- [Rate Limiting & Resource Protection](rate-limiting-and-dos.md) — Load when reviewing throttling, body size limits, and pagination bounds.
- [Mass Assignment (BOPLA)](mass-assignment.md) — Load when binding request bodies directly to ORM models.
- [CORS & API Security Headers](cors-and-headers.md) — Load when reviewing cross-origin resource sharing and API response headers.
