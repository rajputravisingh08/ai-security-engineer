# Capability & Tool Discovery

1. **Distinguish Two Layers:**
   - **Agent Tools & External Applications:** Tools used by the coding agent itself (shell, Python, browser automation, design/media tools, web search).
   - **Application Provider Adapters:** Services used by the developer's application (`scripts/provider_registry.py`).
2. **Honest Capability States:** Never infer subscription access, entitlements, or installed software. Report each capability as:
   - `available and verified`
   - `available but not verified`
   - `partially supported`
   - `requires user setup`
   - `unavailable`
3. **External AI Tools:** Ask about an external AI tool or subscription only when it would materially improve the result, comparing quality, cost/free tier, integration, privacy, reliability, ease of use, and output format. Never claim a subscription includes a capability unless verified.
