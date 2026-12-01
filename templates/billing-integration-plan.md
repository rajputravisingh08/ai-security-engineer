# Billing & App Store Integration Plan

## 1. Detected Stack & Integration Roles
- **App Platform / Framework:** `<detected>`
- **App Store(s):** `<e.g., Google Play, Apple App Store>`
- **Billing Provider:** `<e.g., store-native, Stripe, RevenueCat>`
- **Application Backend:** `<e.g., Cloud Functions, FastAPI, Supabase>`
- **Cloud Identity / Developer Accounts:** `<separate accounts identified; never assumed shared>`

## 2. Product Catalog & Purchase Flows
- **Products:** `<consumables, non-consumables, subscriptions>`
- **Client Initiation & Restore:** `<store SDK flow>`
- **Authoritative Server Verification:** `<backend endpoint + token/receipt binding>`
- **Entitlement & Ledger Storage:** `<server-only writes, atomic transactions>`

## 3. Separate-Account Permissions & Manual Setup (`NEEDS APPROVAL` where applicable)
| Resource-Owning Account | Principal | Minimum Role / Scope | Reason | Official Docs | Verification Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<e.g., Play Console>` | `<service account>` | `<minimum role>` | `<receipt/subscription verify>` | `<URL or NOT VERIFIED>` | `<pending>` |

## 4. Approval Gates & Rollback Plan
- **Actions Requiring Approval:** `<IAM/permission changes, production billing, real purchases>`
- **Impact & Rollback:** `<impact + rollback steps>`
