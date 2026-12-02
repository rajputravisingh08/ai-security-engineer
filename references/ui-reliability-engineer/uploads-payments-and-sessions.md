# File Uploads, Payments & Session Reliability

## 1. File Upload Reliability
- Show per-file progress, cancellation, and recoverable error messages without blocking unrelated page sections; preserve selected files on recoverable failures.
- Validate file size, extension, server-side MIME type, and file magic bytes/signature; clean up partial uploads and deduplicate upload jobs.

## 2. Payment & Transaction Reliability
- Enforce strict state machine: `CREATED -> PENDING -> SUCCESS | FAILED | CANCELLED`.
- Use server-side initiation, idempotency keys, unique transaction references, official webhook signature verification, atomic DB updates, and provider reconciliation before retrying uncertain timeouts.

## 3. Session & Authorization Reliability
- Enforce server-side roles, permissions, CSRF protection, and `HttpOnly`/`Secure`/`SameSite` cookies (or Keychain/Keystore on mobile).
- On session expiry: stop protected calls, preserve recoverable input, show a clear message, and redirect to login without infinite redirect loops.
