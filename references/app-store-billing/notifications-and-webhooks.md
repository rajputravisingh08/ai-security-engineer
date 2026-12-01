# Notifications and Webhooks

1. **Attack techniques and vulnerability classes:** Forged webhook/RTDN payloads, replay attacks, out-of-order event state regression.
2. **How vulnerabilities occur:** Accepting unsigned HTTP POST webhooks, skipping timestamp/JWS verification, or overwriting newer entitlement state with delayed older events.
3. **Realistic attacker scenarios:** An attacker sends a forged `invoice.paid` or `SUBSCRIPTION_RENEWED` JSON payload to an unauthenticated webhook endpoint.
4. **Affected technologies and components:** Stripe webhooks, Paddle webhooks, RevenueCat/Adapty webhooks, Google Play RTDN (Pub/Sub), Apple App Store Server Notifications V2 (JWS).
5. **Safe, authorized testing procedures:** Unit-test signature/JWS verification with valid, tampered, expired-timestamp, duplicate, and out-of-order test payloads.
6. **Expected secure behavior:** Verify official signatures/JWS/Pub/Sub auth on raw request body before parsing; enforce idempotency on `event_id` and monotonic event ordering.
7. **Reliable detection methods:** Inspect webhook handlers for missing signature verification, parsed-body re-serialization before HMAC, or missing `event_id` deduplication.
8. **Finding verification:** Send an unsigned or tampered-signature payload in local tests and confirm `400`/`401` rejection.
9. **Framework-specific remediation:** Use official SDK signature verification on raw bytes, store processed `event_id`s, and ignore stale events older than current state timestamp.
10. **Regression tests:** Test invalid signature, duplicate delivery, out-of-order delivery, and transient backend retry (`500` -> idempotent retry).
11. **Post-fix verification:** Re-run webhook security tests and confirm forged/stale events are rejected or ignored.
12. **False-positive possibilities:** Signature verification handled in an upstream API gateway/middleware before the route handler.
13. **Limitations and untested scenarios:** Live Pub/Sub push delivery and Apple JWS root certificate chain rotation are `NOT TESTED` offline.

**Standards Mapping:** OWASP API2:2023 / API8:2023, CWE-345 (Insufficient Verification of Data Authenticity), NIST SSDF PW.4, MITRE ATT&CK: `Not Applicable`.
