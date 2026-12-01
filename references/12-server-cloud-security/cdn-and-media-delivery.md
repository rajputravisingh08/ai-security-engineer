# CDN & Media Delivery Security

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control / A05:2021 Security Misconfiguration
- **OWASP API Security:** API8:2023 Security Misconfiguration
- **OWASP ASVS:** V14.4 HTTP Security Headers / V8 Data Protection
- **CWE:** CWE-525 (Use of Web Browser Cache Containing Sensitive Information), CWE-444 (HTTP Request Smuggling / Cache Poisoning context)
- **NIST SSDF:** PW.4, PW.8
- **Cloud / Database Practices:** CDN Cache-Control, Origin Access Control & Signed URL Best Practices
- **MITRE ATT&CK:** T1530 (Data from Cloud Storage)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- MDN Web Docs — HTTP Caching (`https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching`) — Version/Date: `NOT TESTED` (live page not fetched)
- Cloudflare Docs — Cache-Control & Origin Cache (`https://developers.cloudflare.com/cache/`) — Version/Date: `NOT TESTED` (live page not fetched)
- AWS CloudFront — Restricting Access to Origin (`https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Web cache deception / cache poisoning via unkeyed headers or path confusion.
- Private/authenticated responses or deleted private files remaining cached and served by the CDN.
- Direct origin bypass (accessing the S3/GCS bucket or origin server directly, bypassing CDN WAF/auth).
- Missing TLS, weak security headers, or unauthenticated media-transformation URLs.

## 2. How Vulnerabilities Occur
Private API or file-download responses omit `Cache-Control: private, no-store` (or `Vary: Authorization, Cookie`), origin buckets remain publicly readable, or file-deletion workflows delete the DB/storage object without purging/invalidating the CDN cache.

## 3. Realistic Attacker Scenarios
A synthetic private file is deleted from storage, but requesting its CDN URL in a local/staging cache fixture still returns `200 OK` from stale cache.

## 4. Affected Technologies and Components
- Cloudflare, AWS CloudFront, Google Cloud CDN, Azure CDN, Fastly, Bunny CDN, Cloudinary CDN, Nginx/Varnish reverse-proxy caches.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local reverse-proxy/cache fixture, staging environment, or provider sandbox only.
- **Setup & Cleanup:** Inspect `Cache-Control`, `Vary`, and `X-Cache` headers locally (`curl -I http://localhost:<port>/...`). **Never** purge or alter a production CDN without explicit user approval (`docs/approval-policy.md`).

## 6. Expected Secure Behavior
Private/user-specific responses set `Cache-Control: private, no-store`; public cacheable assets use versioned/hashed URLs; origins block direct public access (e.g., CloudFront OAC); deleted/updated private files are invalidated/expired from CDN caches and verified unreachable.

## 7. Reliable Detection Methods
- Code/config review of `Cache-Control` headers, CDN/Nginx config files, and file-deletion handlers (checking for cache invalidation calls).

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing `Cache-Control: no-store` on a private download route in code is a *suspected weakness*. Observing `Cache-Control: public, max-age=3600` on a synthetic private endpoint locally is *verified evidence*.

## 9. Framework-Specific Remediation
- Set `res.set('Cache-Control', 'private, no-store')` on authenticated/private responses; use signed URLs/cookies with short TTLs for private media; trigger CDN purge/invalidation on file deletion/update.

## 10. Regression Tests
Add integration tests asserting private endpoints return `Cache-Control: private, no-store` and deleted synthetic files are no longer served.

## 11. Post-Fix Verification
Re-run the local header check and confirm `Cache-Control: private, no-store`.

## 12. False-Positive Possibilities
- Publicly shared, immutable static assets (e.g., `/assets/app.abc123.js`) intentionally cached with `public, max-age=31536000, immutable`.

## 13. Limitations and Untested Scenarios
- Live CDN edge-cache behavior, origin-shielding, and production purge propagation are `NOT TESTED` without an authorized staging/sandbox CDN.
