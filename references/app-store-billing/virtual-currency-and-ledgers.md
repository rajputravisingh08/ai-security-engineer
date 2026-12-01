# Virtual Currency and Ledgers

1. **Attack techniques and vulnerability classes:** Race-condition double-spending, negative-amount/integer-overflow credits, non-idempotent purchase crediting.
2. **How vulnerabilities occur:** Read-modify-write balance updates without database transactions, or crediting coins on duplicate webhook/receipt submissions.
3. **Realistic attacker scenarios:** An attacker sends concurrent spend requests or replays a consumable purchase token to double-credit virtual currency.
4. **Affected technologies and components:** Wallet/ledger tables, Firestore transactions, SQL `SERIALIZABLE` / row-locked updates.
5. **Safe, authorized testing procedures:** Run concurrent local unit/emulator tests for spend/credit operations and duplicate transaction IDs.
6. **Expected secure behavior:** Use append-only ledger entries + atomic database transactions with `balance >= amount` checks and unique idempotency keys (`provider_tx_id`).
7. **Reliable detection methods:** Search for non-transactional `balance = balance - amount` or missing idempotency keys on consumable credit endpoints.
8. **Finding verification:** Execute concurrent spend or duplicate credit calls in local tests and verify balance never goes negative or double-credits.
9. **Framework-specific remediation:** Wrap balance mutations in atomic DB transactions with unique ledger-entry keys and reconciliation checks.
10. **Regression tests:** Test concurrent spends, negative amounts, duplicate consumable tokens, and ledger-to-balance reconciliation.
11. **Post-fix verification:** Re-run concurrency and duplicate-credit tests and confirm exact balance invariant.
12. **False-positive possibilities:** Client-side optimistic UI counters that are reconciled against authoritative server ledger responses.
13. **Limitations and untested scenarios:** High-scale production contention is `NOT TESTED` in local unit tests.

**Standards Mapping:** OWASP API4:2023 / ASVS V11, CWE-362 (Race Condition), CWE-840, NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.
