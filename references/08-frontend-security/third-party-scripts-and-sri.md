# Third-Party Scripts & Subresource Integrity (SRI)

## Standards Mapping
- **OWASP Web Security:** A08:2021 Software and Data Integrity Failures
- **OWASP API Security:** Not Applicable (browser script loading)
- **OWASP ASVS:** V14.2 Dependency / Third-Party Integrity
- **CWE:** CWE-353 (Missing Support for Integrity Check), CWE-829 (Inclusion of Functionality from Untrusted Control Sphere)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1195 (Supply Chain Compromise)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- MDN Web Docs — Subresource Integrity (`https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-829 (`https://cwe.mitre.org/data/definitions/829.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Loading external CDN `<script>`/`<link>` tags without `integrity="sha384-..."` and `crossorigin="anonymous"`.
- Overly permissive `script-src` in CSP (`'unsafe-inline'`, `*`).

## 2. How Vulnerabilities Occur
HTML templates include third-party CDN scripts without SRI hashes or CSP restrictions.

## 3. Realistic Attacker Scenarios
If a third-party CDN package is compromised, browsers execute the modified script without integrity verification.

## 4. Affected Technologies and Components
- HTML templates, Next.js `_document`, React `index.html`, Vue/Angular `index.html`.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local repository / local dev server only.
- **Setup & Cleanup:** Inspect `<script src="https://...">` tags for `integrity` attributes and `CSP` headers.

## 6. Expected Secure Behavior
External CDN scripts use `integrity="sha384-..."` + `crossorigin="anonymous"` (or are self-hosted), and CSP restricts `script-src` to trusted origins.

## 7. Reliable Detection Methods
- Static HTML/JSX search for external `<script src=` tags lacking `integrity=`.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** An external `<script src="https://cdn...">` without `integrity=` in `index.html` is *verified evidence* of missing SRI.

## 9. Framework-Specific Remediation
- Self-host critical dependencies via npm/bundler, or add `integrity="sha384-..." crossorigin="anonymous"` to CDN tags.

## 10. Regression Tests
Add a build/HTML check asserting external `<script>` tags include `integrity` attributes.

## 11. Post-Fix Verification
Re-run the HTML check and confirm SRI attributes or self-hosting.

## 12. False-Positive Possibilities
- First-party scripts served from `'self'` with strict CSP.

## 13. Limitations and Untested Scenarios
- Runtime dynamically injected scripts are `NOT TESTED` in static HTML review.
