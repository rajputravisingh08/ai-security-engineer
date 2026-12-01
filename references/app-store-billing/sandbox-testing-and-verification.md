# Sandbox Testing & Verification Tiers

Never conflate test tiers. Report each tier with its exact evidence and limitations:

1. **Unit & Local Mocked Tests:** Fast, offline tests with mocked store/provider responses. Proves local logic only—**not** provider integration.
2. **Local Backend / Emulator Tests:** e.g., Firebase Emulator Suite, local SQLite/Postgres. Proves rules, transactions, and webhook handlers locally.
3. **Provider Sandbox Tests:** e.g., Stripe test mode (`sk_test_`), RevenueCat sandbox. Requires sandbox credentials; uses fake test instruments only.
4. **Store License-Tester / Sandbox Account Tests:** Google Play license testers, Apple Sandbox Apple IDs. Requires developer-configured test accounts.
5. **Real Store Tests:** Production store transactions. **Prohibited** without explicit user approval (`NEEDS APPROVAL`).
6. **Developer-Account-Gated / Unavailable Checks:** Any check requiring unconfigured developer accounts, IAM permissions, or missing credentials must be reported as `NOT TESTED` or `BLOCKED`.

## Required Test Scenarios
Cover: success, failure, cancellation, invalid purchase, duplicate transaction/notification, replay, renewal, expiration, refund/revocation, restore, network failure, backend retry, out-of-order events, and unauthorized entitlement access.
