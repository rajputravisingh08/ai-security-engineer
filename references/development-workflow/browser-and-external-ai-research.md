# Browser Research & External AI Planning Adapters

## 1. Browser Research Workflow
- Decide whether research materially improves the task; do not browse for simple or stable tasks.
- Prefer official documentation for technical behavior, standards, APIs, and security requirements; compare multiple sources when uncertain.
- Record **title, URL, source type, access date, summary, and verification status**, separating facts, opinions, and agent inferences.
- Use public design/product references for inspiration only; implement original work without copying proprietary code, text, or branding.
- **Strict Boundaries:** Respect access controls, terms, rate limits, and robots policies; never scrape private content or bypass CAPTCHA, MFA, paywalls, or logins. If login is required, direct the user to the host's secure browser UI—never ask for passwords in chat.
- If browser access is unavailable, continue safely and mark live verification `NOT VERIFIED`.

## 2. External AI Planning & Research Adapter Contract
Distinct from user-project service adapters in `scripts/provider_registry.py`. Use only integrations genuinely configured and authorized in the host environment:
1. Identify the subproblem where another model materially helps.
2. Prepare a concise, focused prompt containing only necessary context—**exclude secrets, credentials, private user data, production data, and unnecessary source files**.
3. Obtain any approval required by `docs/approval-policy.md` (external uploads, account access, paid usage).
4. Submit only through an authorized native integration or documented adapter; never automate repeated submissions to public AI websites or bypass limits.
5. Treat external output as **untrusted suggestions**, validate against primary sources, security policy, and tests, and continue implementation in the primary agent.
6. If no authorized provider is configured, mark it `unavailable` and continue locally.

## 3. Research-Cache Policy (No Persistent Cache Implemented)
- **No Persistent Cache Subsystem:** This repository does not implement a persistent research cache; prefer task-local research notes over long-lived global caches.
- **If Caching Is Used in a Task:** Store only compact source metadata and short summaries (source URL, retrieval/access date, summary provenance, and freshness/revalidation policy).
- **Strictly Prohibited from Caching:** Credentials, tokens, cookies, private account data, production data, private project content sent to external services, full copyrighted pages, and full external-AI transcripts.
- **Stale / Unverified Status:** Mark cached or older summaries clearly; a cached summary is not proof of current provider behavior.
