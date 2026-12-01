# Server-Side Request Forgery (SSRF)

## Standards Mapping
- **OWASP Web Security:** A10:2021 Server-Side Request Forgery (SSRF)
- **OWASP API Security:** API7:2023 Server Side Request Forgery
- **OWASP ASVS:** V12 Files and Resources / V13 API and Web Service
- **CWE:** CWE-918 (Server-Side Request Forgery)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application), T1552.005 (Cloud Instance Metadata API)
- **Not Applicable:** OWASP MASVS/MASTG (server-side control), AI application security standards (unless an AI agent tool fetches arbitrary URLs).

## Authoritative Sources
- OWASP Top 10:2021 — A10 SSRF (`https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/`) — Version: 2021
- OWASP API Security Top 10:2023 — API7 (`https://owasp.org/API-Security/editions/2023/en/0xa7-server-side-request-forgery/`) — Version: 2023
- CWE-918 (`https://cwe.mitre.org/data/definitions/918.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Basic SSRF to internal services (`127.0.0.1`, `localhost`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`).
- Cloud metadata access (`169.254.169.254`, `metadata.google.internal`).
- Filter bypasses via IPv6 (`[::1]`), decimal/octal IPs, HTTP redirects, or DNS rebinding.

## 2. How Vulnerabilities Occur
The backend accepts a URL (e.g., webhook URL, avatar import, link preview) and fetches it directly without validating the scheme, resolving DNS, and blocking private/loopback/link-local IP ranges.

## 3. Realistic Attacker Scenarios
An attacker registers a webhook URL pointing to `http://169.254.169.254/latest/meta-data/` or an internal admin service on `http://127.0.0.1:8080/internal/stats`.

## 4. Affected Technologies and Components
- Any backend HTTP client (`fetch`, `axios`, `requests`, `urllib`, `HttpClient`, `net/http`) handling user-supplied URLs.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Point the target parameter to a local listener (e.g., `http://127.0.0.1:<local_test_port>/ssrf-canary`) or a local mock endpoint. Never probe real cloud metadata endpoints or third-party internal networks without authorization.

## 6. Expected Secure Behavior
Only `https://` (or explicitly allowed schemes) and allowlisted domains/IPs are permitted; private, loopback, and link-local IP ranges are blocked after DNS resolution, and redirects are disabled or re-validated.

## 7. Reliable Detection Methods
- Static analysis for HTTP client calls receiving request parameters.
- Manual code review of URL-fetching, webhook, and PDF/image-rendering endpoints.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** A URL parameter passed to `requests.get()` is a *hypothesis*. Observing the local test listener receive an outbound request from the server is *evidence*. Accessing internal secrets is *exploitation* and is not required.

## 9. Framework-Specific Remediation
- Validate URL scheme (`https` only) and enforce a strict domain allowlist where possible.
- Resolve the hostname to IP addresses before connecting, reject private/loopback/link-local/multicast IPs (`ipaddress.ip_address(ip).is_private` in Python), and disable automatic HTTP redirects.

## 10. Regression Tests
Add tests submitting `http://127.0.0.1:8080`, `http://[::1]/`, and `http://169.254.169.254/` and asserting the request is rejected with `400`/`403` before any outbound connection is made.

## 11. Post-Fix Verification
Re-run the local SSRF canary test and regression suite; confirm the local listener receives zero requests and valid external URLs (if allowed) still work.

## 12. False-Positive Possibilities
- Outbound requests to hardcoded, non-user-controlled third-party APIs.
- URLs validated against a strict, exact-match domain allowlist.

## 13. Limitations and Untested Scenarios
- DNS rebinding (TOCTOU between DNS check and HTTP connect) requires pinning the resolved IP or using an egress proxy.
- Dynamic SSRF checks are `NOT TESTED` in read-only or network-isolated sandboxes.
