# Universal App Store & Billing Integration Engineer

Cross-cutting capability (not a 19th security domain) guiding secure app-store, in-app purchase (IAP), subscription, virtual-currency, billing-backend, and separate-account integrations in developer-owned applications.

## Role Separation
Never conflate these five distinct integration roles:
1. **App Store** (e.g., Google Play, Apple App Store, Amazon Appstore, Samsung Galaxy Store, Huawei AppGallery) — distributes the app, processes store-native checkout, and issues store receipts/tokens/notifications.
2. **Billing Provider** (e.g., Stripe, RevenueCat, Adapty, Paddle, or store-native) — orchestrates web checkout, cross-platform receipt validation, or subscription state.
3. **Application Backend** (e.g., Cloud Functions, FastAPI, Express, Supabase Edge Functions) — authoritative server-side verification, entitlement storage, and ledger writes.
4. **Cloud Identity** (e.g., GCP IAM service accounts, AWS IAM roles, Firebase project roles) — machine/API credentials and least-privilege runtime permissions.
5. **Developer Account** (e.g., Play Console owner, App Store Connect Account Holder, Stripe/Firebase/AWS account) — may belong to different organizations or emails; never assume shared identity.

## Progressive Loading Guide
Load only the files relevant to the detected stack and requested flow:
- [provider-compatibility.md](provider-compatibility.md) — Supported/partial/adapter statuses and `NOT VERIFIED` boundaries.
- [account-permissions-and-setup.md](account-permissions-and-setup.md) — Separate-account discovery, least-privilege roles, and approval gates.
- [mobile-store-purchases.md](mobile-store-purchases.md) — Catalog, purchase initiation, restore, acknowledgement/consumption.
- [server-verification-and-entitlements.md](server-verification-and-entitlements.md) — Authoritative server verification, ownership checks, and entitlement state.
- [subscriptions-and-lifecycle.md](subscriptions-and-lifecycle.md) — Renewals, grace periods, billing retries, cancellations, refunds, revocations.
- [virtual-currency-and-ledgers.md](virtual-currency-and-ledgers.md) — Atomic ledger writes, balance invariants, and reconciliation.
- [notifications-and-webhooks.md](notifications-and-webhooks.md) — Store notifications, webhook signature verification, idempotency, and out-of-order events.
- [secure-credentials.md](secure-credentials.md) — Secret-free workflows, `.gitignore` checks, and secret-manager usage.
- [sandbox-testing-and-verification.md](sandbox-testing-and-verification.md) — Distinct test tiers (unit/mocked, emulator, sandbox, real store) and required scenarios.
- [adapter-authoring.md](adapter-authoring.md) — Adding new store, billing-provider, or backend/cloud adapters.

## Cross-Links to Security Domains
- **Domain 07:** [Payment and Wallet Security](../07-payment-wallet-security/README.md) (`payment-and-webhook-integrity.md`)
- **Related Domains:** `03-firebase-security`, `04-api-security`, `05-authentication-security`, `06-authorization-access-control`, `09-android-security`, `10-ios-security`, `12-server-cloud-security`, `13-dependency-supply-chain`, `14-privacy-data-protection`, `16-session-token-security`, `17-business-logic-security`, `18-infrastructure-security`.
