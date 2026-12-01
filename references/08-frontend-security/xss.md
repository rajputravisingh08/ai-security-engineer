# Cross-Site Scripting (XSS)

## Standards Mapping
- **OWASP Web Security:** A03:2021 Injection
- **OWASP API Security:** Not Applicable (API responses are JSON/data; applies only if API serves HTML/SVG)
- **OWASP ASVS:** V5.3 Output Encoding and Injection Prevention
- **CWE:** CWE-79 (Improper Neutralization of Input During Web Page Generation)
- **NIST SSDF:** PW.4, PW.7
- **MITRE ATT&CK:** T1059.007 (JavaScript), T1189 (Drive-by Compromise)
- **Not Applicable:** OWASP MASVS/MASTG (except hybrid WebViews), AI application security standards (unless LLM output is rendered unsanitized into HTML/DOM).

## Authoritative Sources
- OWASP Cross Site Scripting Prevention Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-79 (`https://cwe.mitre.org/data/definitions/79.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Reflected XSS (input echoed in immediate HTTP response).
- Stored XSS (malicious markup persisted in DB and rendered to other users).
- DOM-based XSS (client-side JS reads `location.search`, `hash`, or `postMessage` and writes to unsafe sinks).

## 2. How Vulnerabilities Occur
Untrusted input is inserted into HTML body, attributes, `href`/`src` URLs (`javascript:`), or unsafe DOM APIs (`innerHTML`, `outerHTML`, `document.write`, `dangerouslySetInnerHTML`, `v-html`) without context-aware encoding or sanitization.

## 3. Realistic Attacker Scenarios
A user submits `<img src=x onerror=alert(1)>` in a profile bio or comment field; when another user views the page, the script executes in their browser origin.

## 4. Affected Technologies and Components
- React (`dangerouslySetInnerHTML`, `href={userUrl}`), Next.js, Vue (`v-html`), Angular (`bypassSecurityTrustHtml`), vanilla JS (`innerHTML`), server-side templates.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Submit a harmless canary string (e.g., `<b>XSS_CANARY</b>` or `xss-canary"'><`) using test accounts. Never steal cookies, exfiltrate tokens, or target third-party sites. Delete test records afterward.

## 6. Expected Secure Behavior
All untrusted data is context-appropriately encoded by default; URLs are restricted to `http:`/`https:`; rich HTML is sanitized with an allowlist sanitizer (e.g., DOMPurify) before rendering.

## 7. Reliable Detection Methods
- Static analysis (Semgrep rules for `dangerouslySetInnerHTML`, `v-html`, `innerHTML`, `document.write`).
- Manual code review of URL bindings (`href`, `src`) and rich-text rendering.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Seeing `dangerouslySetInnerHTML` in code is a *suspected weakness*. Observing an unescaped harmless canary (`<b>XSS_CANARY</b>`) render as an active HTML element in a local browser/DOM is *verified evidence*. Session hijacking is *exploitation* and is not required.

## 9. Framework-Specific Remediation
- **React/Next.js:** Use default JSX `{value}` interpolation; if HTML is required, sanitize with `DOMPurify.sanitize(html)` and validate URLs against `https:`/`http:`.
- **Vue:** Use `{{ value }}` instead of `v-html`, or sanitize with DOMPurify.

## 10. Regression Tests
Add unit/Playwright tests rendering `<b>XSS_CANARY</b>` and `javascript:alert(1)` and asserting they are escaped or stripped.

## 11. Post-Fix Verification
Re-run the local canary test and regression suite; confirm the canary renders as literal text.

## 12. False-Positive Possibilities
- `dangerouslySetInnerHTML` fed exclusively by static build-time strings or already-sanitized DOMPurify output.

## 13. Limitations and Untested Scenarios
- DOM-based XSS triggered only by complex client-side state may be missed by static analysis; dynamic browser testing is `NOT TESTED` if Playwright/browser tools are unavailable.
