# Subscriptions and Lifecycle

1. **Attack techniques and vulnerability classes:** Stale-entitlement abuse after cancellation/refund/revocation, grace-period/billing-retry state desynchronization.
2. **How vulnerabilities occur:** Backend only checks initial purchase and never processes renewals, expirations, grace periods, or revocations.
3. **Realistic attacker scenarios:** A user purchases a monthly subscription, immediately requests a store refund, and retains permanent premium access because revocation events are ignored.
4. **Affected technologies and components:** Subscription state machines, store notification handlers, scheduled reconciliation jobs.
5. **Safe, authorized testing procedures:** Simulate renewal, grace period, billing retry, expiration, cancellation, and refund/revocation payloads in local unit/emulator tests.
6. **Expected secure behavior:** Track canonical states (`active`, `grace_period`, `billing_retry`, `expired`, `revoked`, `canceled`) with `expires_at` timestamps and revoke access on refund/revocation.
7. **Reliable detection methods:** Check whether subscription handlers only handle `INITIAL_BUY` / `checkout.session.completed` and ignore `REVOKED` / `REFUNDED` / `EXPIRED`.
8. **Finding verification:** Replay a simulated revocation event locally and verify entitlement status transitions to `revoked`.
9. **Framework-specific remediation:** Implement full lifecycle state transitions and periodic server-side reconciliation for missed notifications.
10. **Regression tests:** Cover renewal, grace period, billing retry, expiration, cancellation, refund, and out-of-order lifecycle events.
11. **Post-fix verification:** Re-run lifecycle state-machine tests and confirm revocation removes access.
12. **False-positive possibilities:** Intentional access retention until `expires_at` after user-initiated auto-renew cancellation (non-refunded).
13. **Limitations and untested scenarios:** Real store renewal timing and sandbox acceleration behavior are `NOT TESTED` offline.

**Standards Mapping:** OWASP ASVS V4, CWE-840 (Business Logic Errors), NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.
