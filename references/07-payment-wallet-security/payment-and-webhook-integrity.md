# Payment, Wallet & Webhook Integrity

## Standards Mapping
- **OWASP Web Security:** A04:2021 Insecure Design / A08:2021 Software and Data Integrity Failures
- **OWASP API Security:** API3:2023 BOPLA / API6:2023 Unrestricted Access to Sensitive Business Flows
- **OWASP ASVS:** V11 Business Logic
- **CWE:** CWE-840 (Business Logic Errors), CWE-345 (Insufficient Verification of Data Authenticity)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (application payment/business-logic integrity control)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- Stripe Documentation — Check webhook signatures (`https://docs.stripe.com/webhooks/signature`) — Version/Date: `NOT TESTED` (live page not fetched)
- OWASP API Security Top 10:2023 — API6 (`https://owasp.org/API-Security/editions/2023/en/0xa6-unrestricted-access-to-sensitive-business-flows/`) — Version: 2023

---

## 1. Attack Techniques and Vulnerability Classes
- Client-controlled price, currency, discount, or negative quantity tampering.
- Missing webhook signature verification (forged `payment_intent.succeeded` events).
- Duplicate/replay requests crediting a wallet or issuing refunds multiple times without idempotency.

## 2. How Vulnerabilities Occur
Checkout endpoints trust `req.body.amount` from the client, webhook handlers parse JSON without verifying HMAC signatures (`stripe.webhooks.constructEvent`), or wallet/refund handlers lack idempotency keys and atomic DB transactions.

## 3. Realistic Attacker Scenarios
In a local mock, a request sends `{"itemId": "pro", "amount": 1}` or replays a webhook event twice to double-credit a synthetic wallet.

## 4. Affected Technologies and Components
- Stripe, PayPal, Razorpay, custom wallet/ledger tables, Express/FastAPI/Django checkout & webhook routes.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local mocks or provider **sandboxes** with fake test instruments only.
- **Setup & Cleanup:** Send a local mock checkout with a tampered price, an unsigned webhook payload, or a duplicate idempotency key. **Never** create real transactions or access real customer/payment data.

## 6. Expected Secure Behavior
Prices/totals are computed server-side from authoritative catalog records; webhooks verify cryptographic signatures using raw request bodies; wallet/refund mutations use idempotency keys and atomic transactions.

## 7. Reliable Detection Methods
- Code review of checkout, webhook, refund, and wallet-balance endpoints.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `req.body.amount` passed to `paymentIntents.create()` is a *suspected weakness*. Observing a local mock checkout accept a tampered `amount: 1` is *verified evidence*.

## 9. Framework-Specific Remediation
- Look up item price server-side; verify webhook signatures with raw body (`express.raw({ type: 'application/json' })` + `constructEvent`); enforce unique `idempotencyKey` constraints and atomic DB transactions.

## 10. Regression Tests
Add local mock tests for tampered price rejection, invalid webhook signature (`400`), and duplicate webhook/refund idempotency.

## 11. Post-Fix Verification
Re-run the local mock tests and confirm tampered/unsigned/duplicate requests are rejected or idempotent.

## 12. False-Positive Possibilities
- Donation/custom-amount endpoints where user-entered amounts are explicitly validated (`amount >= minAmount`).

## 13. Limitations and Untested Scenarios
- Payment/wallet architecture changes require **User Approval** (`docs/approval-policy.md`).
- Live provider sandbox behavior is `NOT TESTED` offline.
