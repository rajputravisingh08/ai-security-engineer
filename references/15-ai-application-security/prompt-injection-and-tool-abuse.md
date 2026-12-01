# Prompt Injection & Tool Abuse

## Standards Mapping
- **AI Application Security:** OWASP Top 10 for LLM Applications — LLM01 (Prompt Injection), LLM06 (Excessive Agency), LLM02 (Insecure Output Handling)
- **OWASP Web / API Security:** A03:2021 Injection / API5:2023 BFLA
- **OWASP ASVS:** V5 Validation & Encoding / V4 Access Control
- **CWE:** CWE-77 (Command Injection — when LLM output reaches sinks), CWE-285 (Improper Authorization)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** Not Applicable (AI-specific prompt/agent abuse; map to T1059 only if tool execution reaches OS shell)
- **Not Applicable:** OWASP MASVS/MASTG.

## Authoritative Sources
- OWASP Top 10 for LLM Applications (`https://owasp.org/www-project-top-10-for-large-language-models/`) — Version/Date: `NOT TESTED` (live version not fetched)
- NIST AI Risk Management Framework (`https://www.nist.gov/itl/ai-risk-management-framework`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Direct prompt injection (user input overriding system instructions).
- Indirect prompt injection via untrusted retrieved content (RAG documents, web pages, emails).
- Excessive agency / unauthorized tool or function calls; unsafe LLM output passed to `eval`/SQL/HTML.

## 2. How Vulnerabilities Occur
User or retrieved text is concatenated into system prompts, tools execute without per-user authorization checks, or LLM outputs are rendered/executed without sanitization.

## 3. Realistic Attacker Scenarios
An untrusted synthetic document in a local RAG fixture contains hidden instructions telling the assistant to call an inert `export_data` tool for another synthetic user.

## 4. Affected Technologies and Components
- OpenAI/Gemini/Anthropic SDKs, LangChain, LlamaIndex, MCP servers, RAG vector stores.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Isolated local fixtures with **synthetic prompts/data and inert mock tools** only.
- **Setup & Cleanup:** Test whether a synthetic untrusted document can trigger an inert mock tool call or bypass authorization. **Never** connect to real credentials or execute dangerous/destructive tool calls.

## 6. Expected Secure Behavior
System instructions are separated from untrusted data; tools enforce server-side user authorization and least privilege; LLM outputs are treated as untrusted input (validated/escaped before HTML, SQL, or shell sinks).

## 7. Reliable Detection Methods
- Code review of prompt construction, RAG retrieval pipelines, tool-execution handlers, and output sinks.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Passing LLM output to `dangerouslySetInnerHTML` or executing a tool without checking `currentUser` is *verified evidence* of unsafe handling/agency.

## 9. Framework-Specific Remediation
- Enforce strict server-side authz inside every tool handler; require user confirmation for state-changing tools; sanitize/encode LLM outputs before rendering or querying.

## 10. Regression Tests
Add local fixture tests asserting unauthorized tool calls are blocked and synthetic prompt-injection strings in retrieved docs cannot access cross-user data.

## 11. Post-Fix Verification
Re-run the local fixture tests and confirm inert unauthorized tool calls are denied.

## 12. False-Positive Possibilities
- Read-only, public-data tools with no sensitive side effects.

## 13. Limitations and Untested Scenarios
- Prompt-level guardrails alone cannot guarantee 100% immunity against novel jailbreaks; defense-in-depth at the tool/authorization layer is required.
