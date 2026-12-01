# 08 — Frontend Security

Load this domain when the detected stack includes web UIs, SPAs, or server-rendered HTML (HTML/CSS/JS/TS, React, Next.js, Vue, Angular).

## Implemented Categories
- [Cross-Site Scripting (XSS)](xss.md) — Load when rendering user-controlled data in HTML, attributes, URLs, or DOM sinks.
- [CSRF & Security Headers](csrf-and-headers.md) — Load when using cookie-authenticated endpoints, forms, CSP, or framing protections.
- [Client-Side Storage & Secrets](client-side-storage-and-secrets.md) — Load when reviewing `localStorage`/`sessionStorage` or `NEXT_PUBLIC_`/`VITE_` env vars.
- [Third-Party Scripts & Subresource Integrity (SRI)](third-party-scripts-and-sri.md) — Load when loading external CDN scripts or configuring `script-src` CSP.
