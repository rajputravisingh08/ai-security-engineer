# Adapter Authoring Guide

Add new app stores, billing providers, or backend/cloud services without rewriting core orchestration:

1. **Keep Roles Separate:** Register each integration under its exact role (`app_store`, `billing_provider`, `backend_cloud`, or `cloud_identity`).
2. **Update `data/billing-provider-registry.json`:** Add an entry with `provider_id`, `category`, `status` (`SUPPORTED`, `PARTIALLY SUPPORTED`, `REQUIRES_ADAPTER`, `REQUIRES_MANUAL_SETUP`, or `UNAVAILABLE`), `capabilities`, `required_access`, `limitations`, and `official_docs` (use `NOT VERIFIED` if not live-fetched).
3. **Validate Locally:** Run `python scripts/billing_provider_registry.py --validate` and `python -m unittest tests/test_billing_provider_registry.py -v`.
4. **Document Limitations:** Explicitly list what is static-only vs. `NOT TESTED` / `REQUIRES_MANUAL_SETUP`.
