# Granular Loading & API Request Reliability

## 1. Four Loading Levels (Never Use Unnecessary Full-Screen Overlays)
- **Page-Level:** Only when the route cannot render without initial data.
- **Section-Level:** Independent major dashboard sections.
- **Component-Level:** Individual cards, tables, charts, images, notifications (each with its own local skeleton/placeholder and Retry action on error).
- **Action-Level:** Inline spinners inside Save, Submit, Upload, Delete, Payment, OTP, or Login buttons.
- **State Isolation:** Use `isBalanceLoading`, `isTransactionsLoading`, `isImageLoading`—never one global `isLoading` boolean.

## 2. Timeouts, Race Conditions & Retries
- **Timeouts:** Every network call must have a timeout/cancellation path so spinners never hang indefinitely.
- **Race Conditions:** Use `AbortController`, request IDs, or latest-request-wins so an older slow response (e.g., `"Apple"`) never overwrites a newer response (`"Google"`).
- **Retries:** Retry only idempotent operations on `429` (respecting `Retry-After`), transient `5xx`, or network drops using exponential backoff + jitter. Never auto-retry invalid credentials, `4xx` validation errors, or un-reconciled payments.
- **Normalized Errors:** Show user-friendly messages; never expose raw stack traces, SQL errors, or secrets.
