# Server Verification and Entitlements

1. **Attack techniques and vulnerability classes:** Receipt/token replay across accounts, IDOR on entitlement endpoints, client-writable entitlement documents (e.g., open Firestore rules).
2. **How vulnerabilities occur:** Backend verifies a receipt without binding `purchaseToken` / `originalTransactionId` to a single authenticated `userId`, or Firestore/RTDB rules allow `request.auth.uid == userId` writes to `entitlements`.
3. **Realistic attacker scenarios:** User A buys a subscription, extracts the receipt/token, and replays it while authenticated as User B to grant User B free access.
4. **Affected technologies and components:** Backend verification APIs, Firestore/RTDB security rules, Cloud Functions, Supabase RLS, SQL/NoSQL entitlement tables.
5. **Safe, authorized testing procedures:** Unit-test token-binding and ownership checks with mocked store responses; test Firestore/RTDB rules in local emulator only.
6. **Expected secure behavior:** Backend authenticates the user, verifies the token/JWS with the store/provider API, binds the transaction ID uniquely to `userId`, and writes entitlements server-side only.
7. **Reliable detection methods:** Inspect Firestore/RTDB rules and API routes for client-writable `entitlements`/`subscriptions` fields and missing unique constraints on transaction IDs.
8. **Finding verification:** Attempt cross-user token replay in local tests/emulator and confirm rejection (`409`/`403`).
9. **Framework-specific remediation:** Deny client writes to entitlement collections in Firestore/RLS; enforce unique index on `(provider, transaction_id)`.
10. **Regression tests:** Test cross-account replay, unauthenticated verification calls, and invalid/expired tokens.
11. **Post-fix verification:** Re-test cross-account replay and confirm entitlement remains unchanged.
12. **False-positive possibilities:** Read-only client listeners on `entitlements/{uid}` where writes are strictly server-only.
13. **Limitations and untested scenarios:** Live Google Play Developer API / App Store Server API calls are `NOT TESTED` without authorized credentials.

**Standards Mapping:** OWASP API1:2023 (BOLA), OWASP ASVS V4, CWE-639 / CWE-284, NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.
