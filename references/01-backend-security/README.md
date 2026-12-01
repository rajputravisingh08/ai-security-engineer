# 01 — Backend Security

Load this domain when the detected stack includes any server-side runtime or framework (Node.js/Express/NestJS, Python/Django/Flask/FastAPI, PHP/Laravel, Java/Spring Boot, Go, .NET).

## Implemented Categories
- [Command, Code & Template Injection](injection.md) — Load when backend code executes shell commands, evaluates expressions, or renders server-side templates.
- [Server-Side Request Forgery (SSRF)](ssrf.md) — Load when backend code fetches external URLs, webhooks, or remote media.
- [Insecure Deserialization](insecure-deserialization.md) — Load when deserializing untrusted payloads (`pickle`, `yaml`, `unserialize`, deep-merge).
- [Race Conditions & TOCTOU](race-conditions.md) — Load when handling concurrent balance, inventory, or single-use state transitions.
- [Error Handling & Logging](error-handling-logging.md) — Load when reviewing exception handlers, debug flags, and error responses.
