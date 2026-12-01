# Workflow & State-Machine Abuse

## Standards Mapping
- **OWASP Web Security:** A04:2021 Insecure Design
- **OWASP API Security:** API6:2023 Unrestricted Access to Sensitive Business Flows
- **OWASP ASVS:** V11 Business Logic
- **CWE:** CWE-840 (Business Logic Errors), CWE-841 (Improper Enforcement of Behavioral Workflow)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (application-specific business logic flaw)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP API Security Top 10:2023 — API6 (`https://owasp.org/API-Security/editions/2023/en/0xa6-unrestricted-access-to-sensitive-business-flows/`) — Version: 2023
- CWE-841 (`https://cwe.mitre.org/data/definitions/841.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Skipping required workflow steps (e.g., jumping from `cart` directly to `order/complete` without `payment/verify`).
- Replaying single-use actions (coupons, referrals, trial credits); race conditions; negative/zero quantities; trusting client-supplied totals/statuses.
- *(See also [BOLA/IDOR](../04-api-security/bola-idor.md), [Race Conditions](../01-backend-security/race-conditions.md), and [Payment Integrity](../07-payment-wallet-security/payment-and-webhook-integrity.md).)*

## 2. How Vulnerabilities Occur
Multi-step flows track state only in the client UI or fail to validate allowed state transitions (`PENDING -> PAID -> SHIPPED`) server-side.

## 3. Realistic Attacker Scenarios
In a local fixture, a synthetic user submits `POST /api/orders/101/complete` directly while the order is still `PENDING`, bypassing the payment step.

## 4. Affected Technologies and Components
- E-commerce checkouts, onboarding/KYC flows, referral/coupon systems, SaaS quota/tier enforcement.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture or explicitly authorized staging environment using **synthetic accounts and synthetic data** only.
- **Setup & Cleanup:** Attempt out-of-order state transitions or single-use coupon replay on synthetic records. **Never** test real payments, real user accounts, production balances, or destructive workflows.

## 6. Expected Secure Behavior
State machines enforce valid server-side transitions inside atomic transactions; quotas/coupons use idempotency and server-side limits; unresolved business-rule assumptions are flagged for developer confirmation.

## 7. Reliable Detection Methods
- Code review of multi-step route handlers, state-transition checks, and client-supplied status/price fields.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing state check in `/complete` is a *suspected weakness*. Observing a local `PENDING` synthetic order transition to `COMPLETED` without payment is *verified evidence*.

## 9. Framework-Specific Remediation
- Enforce explicit state-machine guards (`if order.status != 'PAID': raise Forbidden`) and atomic DB updates (`WHERE status = 'PAID'`).

## 10. Regression Tests
Add integration tests attempting out-of-order transitions and duplicate coupon/referral claims, asserting `400`/`403`/`409`.

## 11. Post-Fix Verification
Re-run the local workflow-bypass tests and confirm rejection.

## 12. False-Positive Possibilities
- State transitions enforced by a centralized workflow engine or database trigger.

## 13. Limitations and Untested Scenarios
- Unstated product/business rules require developer confirmation; dynamic testing is `NOT TESTED` without a running local fixture.
