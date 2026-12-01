# Insecure Deserialization

## Standards Mapping
- **OWASP Web Security:** A08:2021 Software and Data Integrity Failures
- **OWASP API Security:** API8:2023 Security Misconfiguration (where applicable)
- **OWASP ASVS:** V5.5 Deserialization Prevention
- **CWE:** CWE-502 (Deserialization of Untrusted Data)
- **NIST SSDF:** PW.4, PW.7
- **MITRE ATT&CK:** T1059 (Command and Scripting Interpreter — via gadget chains)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Deserialization Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-502 (`https://cwe.mitre.org/data/definitions/502.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Unsafe binary/object deserialization (`pickle.loads`, `yaml.load` without `SafeLoader`, Java `ObjectInputStream`, PHP `unserialize`).
- Prototype pollution in JavaScript (`JSON.parse` + recursive merge into `__proto__`/`constructor`).

## 2. How Vulnerabilities Occur
Untrusted client data (cookies, request bodies, queue messages) is passed to a deserializer that instantiates arbitrary classes or mutates object prototypes.

## 3. Realistic Attacker Scenarios
An API endpoint deserializes a base64-encoded session cookie using Python `pickle.loads()`, allowing an attacker to supply a crafted object payload.

## 4. Affected Technologies and Components
- Python (`pickle`, `marshal`, `yaml.load`), Java (`ObjectInputStream`), PHP (`unserialize`), Node.js (`node-serialize`, unsafe deep-merge utilities).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Inspect code for unsafe deserialization sinks; in a local fixture, send a benign malformed/type-mismatched payload to verify rejection. Never send destructive RCE payloads.

## 6. Expected Secure Behavior
Use safe data-only formats (`JSON`) with strict schema validation; use `yaml.safe_load()` in Python; never deserialize untrusted binary objects.

## 7. Reliable Detection Methods
- Static analysis (Semgrep rules for `pickle.loads`, `yaml.load`, `ObjectInputStream`, `unserialize`).

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Finding `pickle.loads(req_data)` in source code is *verified evidence* of an unsafe sink; full RCE is *exploitation* and is not required.

## 9. Framework-Specific Remediation
- **Python:** Replace `pickle.loads` with `json.loads` + Pydantic; replace `yaml.load` with `yaml.safe_load`.
- **Java:** Use JSON/Jackson with strict typing; avoid `ObjectInputStream` on untrusted data.

## 10. Regression Tests
Add unit tests passing non-JSON or `__proto__`-polluting payloads and asserting they are rejected or safely ignored.

## 11. Post-Fix Verification
Re-run static checks and unit tests; confirm unsafe deserializers are removed.

## 12. False-Positive Possibilities
- `pickle.loads` used exclusively on cryptographically signed (HMAC-verified) internal data or local trusted cache files.

## 13. Limitations and Untested Scenarios
- Complex gadget chains in third-party libraries may not be visible without dependency analysis.
