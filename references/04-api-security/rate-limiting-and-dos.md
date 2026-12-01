# Rate Limiting & Resource Protection

## Standards Mapping
- **OWASP API Security:** API4:2023 Unrestricted Resource Consumption
- **OWASP Web Security:** A04:2021 Insecure Design
- **OWASP ASVS:** V11 Business Logic / V13 API and Web Service
- **CWE:** CWE-770 (Allocation of Resources Without Limits or Throttling), CWE-307 (Improper Restriction of Excessive Authentication Attempts)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1110 (Brute Force)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards (except token/cost throttling for LLM endpoints).

## Authoritative Sources
- OWASP API Security Top 10:2023 — API4 (`https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/`) — Version: 2023
- CWE-770 (`https://cwe.mitre.org/data/definitions/770.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Missing rate limits on login, OTP, password-reset, or expensive search/export endpoints.
- Unbounded pagination (`?limit=1000000`) or oversized JSON payloads.

## 2. How Vulnerabilities Occur
API routes omit rate-limiting middleware, request body size caps, and maximum pagination limits.

## 3. Realistic Attacker Scenarios
An automated script sends repeated OTP verification requests to `/api/auth/verify-otp` without throttling.

## 4. Affected Technologies and Components
- Express (`express-rate-limit`), FastAPI (`slowapi`), Django REST Framework (`AnonRateThrottle`), Nginx (`limit_req_zone`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment only.
- **Setup & Cleanup:** Send a **bounded, low-rate** sequence (e.g., 5–10 requests in a local fixture with a low test threshold like 3/min) to verify `429 Too Many Requests` is returned. **Never** generate traffic intended to exhaust CPU, memory, or network resources.

## 6. Expected Secure Behavior
Sensitive endpoints enforce per-IP/per-user rate limits returning `429`, request body sizes are capped, and pagination `limit` is clamped to a safe maximum.

## 7. Reliable Detection Methods
- Code review of router/middleware setup for rate-limiting, body-parser limits, and pagination bounds.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing rate-limiter middleware in code is a *suspected weakness*. Observing 5 consecutive local requests to `/login` all return `200`/`401` with no `429` or `RateLimit-*` headers when a limit should apply is *verified evidence*.

## 9. Framework-Specific Remediation
- **Express:** Apply `express-rate-limit` on `/api/auth/*` and `express.json({ limit: '100kb' })`.
- **FastAPI:** Apply `slowapi` limiter decorators and Pydantic `Field(le=100)` on `limit`.

## 10. Regression Tests
Add a local unit/integration test asserting `429` is returned after exceeding the configured test threshold.

## 11. Post-Fix Verification
Re-run the bounded low-rate test and confirm `429` is returned.

## 12. False-Positive Possibilities
- Rate limiting enforced upstream at an API gateway, Cloudflare, or Nginx reverse proxy.

## 13. Limitations and Untested Scenarios
- Upstream gateway/WAF rate limits are `NOT TESTED` from application code alone.
