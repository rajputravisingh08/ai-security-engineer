# API, Client, Token & Database Security Checklist

- [ ] **Client Exposure:** No private server credentials (service-account JSON, DB passwords, Admin SDK keys, signing/payment secrets) in client bundles or public-prefixed env vars.
- [ ] **Trust Boundaries:** Privileged operations (wallet/entitlements, roles, payments, admin actions, private reads) execute in trusted backend code or verified provider rules.
- [ ] **Tokens & Sessions:** Access tokens validated on backend (signature, `exp`, `iss`, `aud`, scopes); refresh-token rotation/revocation and secure cookie/Keychain/Keystore storage reviewed.
- [ ] **BOLA / IDOR:** Every object ID (`userId`, `accountId`, `orderId`, `walletId`, `organizationId`, etc.) authorized against verified session/token using two synthetic identities.
- [ ] **Origin & Device:** CORS, IP, User-Agent, and fingerprints are not treated as authentication/authorization; App Check/attestation treated as defense-in-depth only.
- [ ] **Database & Firebase:** Default-deny rules/RLS, explicit Admin SDK authz checks, bounded queries/pagination, minimal response fields, and no production DB export.
- [ ] **Safe Testing:** Tested only on synthetic data in local fixtures, emulators, or authorized staging; `NOT TESTED` / `NEEDS APPROVAL` reported honestly.
