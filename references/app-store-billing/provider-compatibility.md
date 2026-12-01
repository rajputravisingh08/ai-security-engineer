# Provider Compatibility Matrix

Statuses below describe **this skill's documented guidance and static/local validation capability**. They do **not** imply that a user's account is connected, that credentials exist, or that live provider APIs were tested.

Machine-readable metadata: [`data/billing-provider-registry.json`](../../data/billing-provider-registry.json) (validated by `scripts/billing_provider_registry.py`).

## App Stores & Mobile Billing

| Provider ID | Category | Status | Notes & `NOT VERIFIED` Boundaries |
| :--- | :--- | :--- | :--- |
| `google-play` | App Store | `PARTIALLY SUPPORTED` | Static/architectural guidance for Play Billing, RTDN, and Play Developer API; live API/console checks `NOT TESTED` / `REQUIRES_MANUAL_SETUP`. |
| `apple-app-store` | App Store | `PARTIALLY SUPPORTED` | Static/architectural guidance for StoreKit 2, App Store Server API/Notifications, and App Store Connect API keys (Key ID / Issuer ID); live Apple API checks `NOT TESTED`. |
| `amazon-appstore` | App Store | `REQUIRES_ADAPTER` | Receipt Verification Service (RVS) details `NOT VERIFIED` against live docs; requires store adapter. |
| `samsung-galaxy-store` | App Store | `REQUIRES_ADAPTER` | IAP server verification API details `NOT VERIFIED` against live docs; requires store adapter. |
| `huawei-appgallery` | App Store | `REQUIRES_ADAPTER` | AppGallery IAP server API details `NOT VERIFIED` against live docs; requires store adapter. |

## Billing Providers

| Provider ID | Category | Status | Notes & `NOT VERIFIED` Boundaries |
| :--- | :--- | :--- | :--- |
| `stripe` | Billing Provider | `PARTIALLY SUPPORTED` | Static/architectural guidance for Checkout, PaymentIntents, and webhook signature verification; live Stripe API calls `NOT TESTED`. |
| `revenuecat` | Billing Provider | `PARTIALLY SUPPORTED` | Static/architectural guidance for entitlement sync and webhook auth; live RevenueCat API checks `NOT TESTED`. |
| `adapty` | Billing Provider | `REQUIRES_ADAPTER` | SDK/webhook details `NOT VERIFIED` against live docs; add via billing-provider adapter. |
| `paddle` | Billing Provider | `REQUIRES_ADAPTER` | Paddle Billing webhook/API details `NOT VERIFIED` against live docs; add via billing-provider adapter. |
| `store-native` | Billing Provider | `PARTIALLY SUPPORTED` | Direct store-to-backend verification without a third-party aggregator; depends on target store adapter. |

## Backend & Cloud Services

| Provider ID | Category | Status | Notes & `NOT VERIFIED` Boundaries |
| :--- | :--- | :--- | :--- |
| `firebase` | Backend / Cloud | `PARTIALLY SUPPORTED` | Auth, Firestore/RTDB rules, Cloud Functions, App Check static guidance; live Firebase project/deploy `REQUIRES_MANUAL_SETUP` / `NEEDS APPROVAL`. |
| `gcp-iam` | Cloud Identity | `PARTIALLY SUPPORTED` | Service-account and least-privilege IAM guidance; live IAM changes `REQUIRES_MANUAL_SETUP` / `NEEDS APPROVAL`. |
| `aws-iam` | Cloud Identity | `REQUIRES_ADAPTER` | IAM role/Secrets Manager guidance; live AWS checks `NOT TESTED`. |
| `supabase` | Backend / Cloud | `REQUIRES_ADAPTER` | Edge Functions/RLS billing patterns; live Supabase project checks `NOT TESTED`. |
