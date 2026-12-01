# API, Client, Token & Database Security Assessment

## 1. Scope & Stack
- **Project:** `<non-sensitive project label>`
- **Detected Stack:** `<clients, backend/gateway, auth/tokens, databases>`

## 2. Trust Boundary & Privileged Operations Map
| Operation / Endpoint | Object IDs | Auth / Token Check | Ownership / Tenant Check | Status |
| :--- | :--- | :--- | :--- | :--- |
| `<e.g., GET /orders/{orderId}>` | `orderId` | `<verified JWT>` | `<two-identity check>` | `<PASS / FAIL / NOT TESTED>` |

## 3. Client Exposure & Database / Firebase Controls
- **Client Bundle & Env Vars:** `<status>`
- **Database / RLS / Firestore Rules & Admin SDK:** `<status>`
- **Origin / IP / Rate-Limit Controls:** `<status>`

## 4. Verification Tiers & Remaining `NOT TESTED` / `NEEDS APPROVAL`
- **Tests Run:** `<unit / local fixture / emulator / staging>`
- **Not Tested / Needs Approval:** `<list honestly>`
