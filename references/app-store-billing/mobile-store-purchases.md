# Mobile Store Purchases (Catalog, Initiation, Restore, Acknowledgement)

1. **Attack techniques and vulnerability classes:** Client-side purchase spoofing, unacknowledged/unconsumed purchase replay, catalog price tampering.
2. **How vulnerabilities occur:** Trusting client-reported `PURCHASED` state without server verification, skipping `acknowledgePurchase` / `consumeAsync` / `Transaction.finish()`, or hardcoding mutable prices client-side.
3. **Realistic attacker scenarios:** A rooted/jailbroken device hooks the billing SDK to emit a fake purchase callback and unlock premium features without paying.
4. **Affected technologies and components:** Android Play Billing Library, iOS StoreKit 2, Flutter/React Native IAP wrappers, mobile backends.
5. **Safe, authorized testing procedures:** Use unit mocks and store sandbox/license-tester accounts with fake test instruments only.
6. **Expected secure behavior:** Fetch catalog metadata from the store/server; send purchase token / signed transaction to the backend; acknowledge/finish only after server verification and durable entitlement write.
7. **Reliable detection methods:** Search client code for entitlement grants triggered directly inside `onPurchasesUpdated` / `Transaction.updates` without a backend verification call.
8. **Finding verification:** Confirm whether a mocked or tampered client callback grants access without a valid server-side verification response.
9. **Framework-specific remediation:** Route all purchase tokens/transactions through an authenticated backend endpoint before unlocking features or finishing transactions.
10. **Regression tests:** Test success, cancellation, pending/deferred state, restore purchases, and duplicate purchase token submission.
11. **Post-fix verification:** Re-run the client-bypass test and confirm access is denied until server verification succeeds.
12. **False-positive possibilities:** Client UI optimistically showing a "verifying..." spinner while awaiting server confirmation.
13. **Limitations and untested scenarios:** Live store checkout flows and device-specific OEM store SDKs are `NOT TESTED` offline.

**Standards Mapping:** OWASP MASVS-NETWORK / MASVS-CODE, CWE-602 (Client-Side Enforcement of Server-Side Security), NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable` (app-logic abuse).
