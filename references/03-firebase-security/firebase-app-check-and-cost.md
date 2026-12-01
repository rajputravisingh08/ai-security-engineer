# Firebase App Check, Abuse & Cost Controls

## Standards Mapping
- **OWASP Web Security:** A04:2021 Insecure Design
- **OWASP API Security:** API4:2023 Unrestricted Resource Consumption
- **OWASP ASVS:** V11 Business Logic / V13 API and Web Service
- **CWE:** CWE-770 (Allocation of Resources Without Limits or Throttling), CWE-287 (Improper Authentication — App Check is attestation, not user authz)
- **NIST SSDF:** PW.4, PW.8
- **Cloud / Database Practices:** Firebase App Check & Firestore/RTDB Query Cost Best Practices
- **MITRE ATT&CK:** Not Applicable (resource/cost abuse and client-attestation control)
- **Not Applicable:** OWASP MASVS/MASTG (except mobile Play Integrity / App Attest provider setup), AI application security standards.

## Authoritative Sources
- Google Firebase — App Check (`https://firebase.google.com/docs/app-check`) — Version/Date: `NOT TESTED` (live page not fetched)
- Google Firebase — Manage Firestore Costs & Usage (`https://firebase.google.com/docs/firestore/pricing`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Missing App Check enforcement allowing automated script abuse of Firebase APIs.
- Treating App Check as a substitute for user authentication/authorization.
- Unbounded `getDocs(collection(db, 'items'))` on screen open, missing `limit()`/pagination, uncleaned `onSnapshot` listeners, and excessive bandwidth/reads.

## 2. How Vulnerabilities Occur
Client code fetches entire collections on mount without `limit()` or cursor pagination, forgets to unsubscribe `onSnapshot` listeners on unmount, or relies on App Check alone without Firestore/RTDB security rules.

## 3. Realistic Attacker Scenarios
Opening a screen in a local fixture triggers an unbounded collection read and leaves duplicate `onSnapshot` listeners active, multiplying read counts and bandwidth.

## 4. Affected Technologies and Components
- Firebase App Check, Cloud Firestore (`getDocs`, `onSnapshot`, `limit`, `startAfter`), Firebase Realtime Database, Firebase Storage.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local **Firebase Emulator Suite** or synthetic fixtures only.
- **Setup & Cleanup:** Inspect query calls for `limit()` and listener cleanup (`unsubscribe()`), and count reads in a local emulator fixture. **Never** incur real billing or test production projects.

## 6. Expected Secure Behavior
App Check is enabled as defense-in-depth alongside strict server-side Auth/Rules; queries use `limit()` + cursor pagination (`startAfter`); `onSnapshot` listeners are cleaned up on unmount; caching avoids redundant reads.

## 7. Reliable Detection Methods
- Static code review for `getDocs(collection(...))` without `limit(`, `onSnapshot(` without returned unsubscribe cleanup, and missing `enforceAppCheck: true` on sensitive Cloud Functions.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `getDocs(collection(db, 'posts'))` without `limit()` in a React `useEffect` is *verified evidence* of an unbounded query.
- **Metric States:** Report read/bandwidth counts as **Measured** (observed in local emulator), **Estimated** (calculated from code with stated units/assumptions), or **Unavailable (`NOT TESTED`)**—never invent billing figures.

## 9. Framework-Specific Remediation
- Add `limit(25)` and `startAfter(lastDoc)` pagination; return the `onSnapshot` unsubscribe function from `useEffect`; enable `enforceAppCheck: true` on callable functions while keeping full `request.auth` + Security Rules enforcement.

## 10. Regression Tests
Add unit/emulator tests verifying list queries include `limit` and component unmount calls the listener unsubscribe function.

## 11. Post-Fix Verification
Re-run the local fixture/test and confirm bounded query size and listener cleanup.

## 12. False-Positive Possibilities
- Small, static reference collections (e.g., 5 app config categories) intentionally cached client-side.

## 13. Limitations and Untested Scenarios
- Live Firebase billing quotas, Play Integrity/App Attest device attestation, and production read/bandwidth metrics are `NOT TESTED` offline.
