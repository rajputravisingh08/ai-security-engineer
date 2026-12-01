# Firebase Authentication, Cloud Functions, Hosting & Indexes

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control / A05:2021 Security Misconfiguration / A07:2021 Identification and Authentication Failures
- **OWASP API Security:** API1:2023 BOLA / API5:2023 BFLA / API8:2023 Security Misconfiguration
- **OWASP ASVS:** V2 Authentication / V4 Access Control / V14 Configuration
- **CWE:** CWE-285 (Improper Authorization), CWE-862 (Missing Authorization), CWE-798 (Hard-coded Credentials)
- **NIST SSDF:** PW.4, PW.8
- **Cloud / Database Practices:** Firebase Auth, Cloud Functions & Hosting Best Practices
- **MITRE ATT&CK:** T1078 (Valid Accounts)
- **Not Applicable:** OWASP MASVS/MASTG (server/cloud rules & functions), AI application security standards.

## Authoritative Sources
- Google Firebase — Control Access with Custom Claims (`https://firebase.google.com/docs/auth/admin/custom-claims`) — Version/Date: `NOT TESTED` (live page not fetched)
- Google Firebase — Cloud Functions Security (`https://firebase.google.com/docs/functions/security`) — Version/Date: `NOT TESTED` (live page not fetched)
- Google Firebase — Configure Hosting (`https://firebase.google.com/docs/hosting/full-config`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Missing `context.auth` or custom-claim checks in `onCall` / `onRequest` Cloud Functions.
- Trusting client-supplied `uid`, `role`, `balance`, or `amount` in Cloud Functions instead of `context.auth.uid` and server-side state.
- Hardcoded secrets in `functions/` instead of Secret Manager (`defineSecret`); missing security headers or overly broad `rewrites` in `firebase.json` Hosting; missing composite/single-field indexes causing full-collection scans or rule-bypassing queries.

## 2. How Vulnerabilities Occur
Callable or HTTP Cloud Functions skip `request.auth` validation, trust client-provided user IDs/roles, or omit input schema validation. Hosting configs omit `headers` (`CSP`, `X-Content-Type-Options`, `X-Frame-Options`).

## 3. Realistic Attacker Scenarios
An unauthenticated HTTP request invokes an `onRequest` Cloud Function that updates a synthetic user's role or wallet balance because `Authorization` Bearer ID-token verification was omitted.

## 4. Affected Technologies and Components
- Firebase Authentication, Custom Claims, Cloud Functions (`firebase-functions` v1/v2 `onCall` & `onRequest`), Firebase Hosting (`firebase.json`), `firestore.indexes.json`.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local **Firebase Emulator Suite** with synthetic accounts and synthetic data only.
- **Setup & Cleanup:** Call local emulated `onCall`/`onRequest` functions without auth tokens or with a non-admin synthetic token to verify `401`/`403` rejection. Never test production Firebase projects without explicit authorization.

## 6. Expected Secure Behavior
Every privileged Cloud Function verifies `request.auth` (and `admin.auth().verifyIdToken()` for `onRequest`), derives `uid`/claims server-side, validates inputs with Zod/Joi, loads secrets via `defineSecret`, and Hosting sets defensive HTTP headers.

## 7. Reliable Detection Methods
- Code review of `functions/src/**` for `onRequest`/`onCall` auth checks, `process.env` secrets, and `firebase.json` Hosting headers.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** An `onRequest` handler without `verifyIdToken` in code is a *suspected weakness*. Receiving `200 OK` from the local Functions Emulator without an `Authorization` header is *verified evidence*.

## 9. Framework-Specific Remediation
- **Callable (`onCall`):** Check `if (!request.auth) throw new HttpsError('unauthenticated', ...)` and verify custom claims (`request.auth.token.admin === true`).
- **HTTP (`onRequest`):** Verify `Authorization: Bearer <token>` via `getAuth().verifyIdToken(token)`.
- **Hosting:** Add `headers` in `firebase.json` (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Content-Security-Policy`).

## 10. Regression Tests
Add local Emulator Suite tests verifying unauthenticated and non-admin calls to privileged functions return `unauthenticated`/`permission-denied`.

## 11. Post-Fix Verification
Re-run the local Emulator Suite function tests and confirm `401`/`403` rejection.

## 12. False-Positive Possibilities
- Intentionally public `onRequest` webhooks that verify provider cryptographic signatures (e.g., Stripe) instead of Firebase ID tokens.

## 13. Limitations and Untested Scenarios
- Production Cloud Functions IAM invoker settings and live Hosting CDN headers are `NOT TESTED` offline.
