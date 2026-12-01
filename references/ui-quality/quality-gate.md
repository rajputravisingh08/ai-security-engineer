# Repeatable UI Quality Gate & Safe Fixing

1. **Inventory & Execution:** Detect UI stack, routes/screens, and available lint/type/test/browser tools (`scripts/ui_quality_gate.py`). Run only applicable, available checks using the project's existing tools.
2. **Honest Reporting:** Report failures, warnings, unavailable checks, and missing coverage honestly. Never claim all viewports, devices, routes, or states were tested when they were not.
3. **Efficient & Safe Fixing:** Fix root causes at the appropriate shared token, component, layout, or page layer. Avoid unrelated behavior changes, unnecessary abstractions, repeated full scans, weakening security/accessibility, deleting failing tests, or unapproved deployment/publishing.
