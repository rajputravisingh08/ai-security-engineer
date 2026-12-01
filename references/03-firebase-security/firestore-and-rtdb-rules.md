# Firestore, Realtime Database & Storage Rules

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP API Security:** API1:2023 BOLA / API5:2023 BFLA
- **OWASP ASVS:** V4 Access Control
- **CWE:** CWE-284 (Improper Access Control), CWE-862 (Missing Authorization)
- **NIST SSDF:** PW.4, PW.8
- **Cloud / Database Practices:** Firebase Security Rules Best Practices (default-deny, least privilege)
- **MITRE ATT&CK:** T1530 (Data from Cloud Storage)
- **Not Applicable:** OWASP MASVS/MASTG (server-side/cloud rules), AI application security standards.

## Authoritative Sources
- Google Firebase — Understand Firebase Security Rules (`https://firebase.google.com/docs/rules`) — Version/Date: `NOT TESTED` (live page not fetched)
- Google Firebase — Firebase Emulator Suite (`https://firebase.google.com/docs/emulator-suite`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Open rules (`allow read, write: if true;`, `".read": true, ".write": true`).
- Authenticated-but-unscoped rules (`if request.auth != null;` without `request.auth.uid == userId`).
- Missing schema/field validation or trusting client-writable `role`/`isAdmin` fields.

## 2. How Vulnerabilities Occur
Developers leave test-mode rules in `firestore.rules`, `database.rules.json`, or `storage.rules`, or check only `request.auth != null` without verifying document ownership, tenant ID, or custom claims.

## 3. Realistic Attacker Scenarios
Any signed-in user queries `/users/{otherUid}` or `/orders/{id}` directly via the Firebase client SDK because rules only check `request.auth != null`.

## 4. Affected Technologies and Components
- Cloud Firestore (`firestore.rules`), Firebase Realtime Database (`database.rules.json`), Cloud Storage for Firebase (`storage.rules`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local **Firebase Emulator Suite** (`firebase emulators:start`) with synthetic accounts and synthetic data only.
- **Setup & Cleanup:** Write unit tests using `@firebase/rules-unit-testing` with synthetic `alice` and `bob` auth contexts to verify `alice` cannot read/write `bob`'s documents. **Never** deploy or test against production Firebase projects without explicit approval (`docs/approval-policy.md`).

## 6. Expected Secure Behavior
Default-deny at the root; every collection/path explicitly enforces `request.auth.uid == userId` (or verified custom claims/tenant membership) and validates `request.resource.data` types/fields.

## 7. Reliable Detection Methods
- Inspecting `firestore.rules`, `database.rules.json`, and `storage.rules` for `if true` or unscoped `request.auth != null`.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `if request.auth != null` on `/users/{uid}` in `firestore.rules` is a *suspected weakness*. A failing `@firebase/rules-unit-testing` assertion in the local Emulator Suite where `alice` reads `bob`'s synthetic doc is *verified evidence*.

## 9. Framework-Specific Remediation
- **Firestore:** `allow read, write: if request.auth != null && request.auth.uid == userId;`
- **RTDB:** `".read": "auth != null && auth.uid === $uid"`
- **Storage:** Restrict `request.resource.size` and `contentType` alongside `request.auth.uid == userId`.

## 10. Regression Tests
Add `@firebase/rules-unit-testing` tests for unauthenticated, cross-user, and admin-claim scenarios.

## 11. Post-Fix Verification
Re-run the local Emulator Suite rules tests and confirm cross-user access is denied.

## 12. False-Positive Possibilities
- Public read-only collections (e.g., `/public_catalog/{id}`) where `allow read: if true; allow write: if false;` is intentional.

## 13. Limitations and Untested Scenarios
- Production Firebase rules changes require **User Approval** (`docs/approval-policy.md`).
- Emulator rules tests are `NOT TESTED` if Firebase Emulator Suite is not running locally.
