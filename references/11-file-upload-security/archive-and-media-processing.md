# Archive & Media Processing

## Standards Mapping
- **OWASP Web Security:** A04:2021 Insecure Design / A05:2021 Security Misconfiguration
- **OWASP API Security:** API4:2023 Unrestricted Resource Consumption
- **OWASP ASVS:** V12.3 / V12.4 File Execution & Storage
- **CWE:** CWE-22 (Path Traversal / Zip Slip), CWE-409 (Improper Handling of Highly Compressed Data)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP File Upload Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-22 (`https://cwe.mitre.org/data/definitions/22.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Zip Slip: archive entries containing `../../` paths that overwrite files outside the extraction directory.
- Unbounded archive extraction (nested archives or excessive uncompressed size) or unsafe image/PDF parser invocation.

## 2. How Vulnerabilities Occur
Code extracts `.zip`/`.tar` entries using `os.path.join(dest, entry.name)` without canonicalizing and verifying the resolved path stays inside `dest`, or extracts without total uncompressed byte/file-count limits.

## 3. Realistic Attacker Scenarios
A benign test `.zip` containing a `../escape.txt` entry is extracted outside the intended upload folder.

## 4. Affected Technologies and Components
- Python (`zipfile`, `tarfile`, `Pillow`), Node.js (`adm-zip`, `unzipper`, `sharp`), Java (`ZipInputStream`), ImageMagick.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local fixture only.
- **Setup & Cleanup:** Test path-traversal handling with a harmless, tiny `.zip` containing a single `../test.txt` entry in a temporary directory, then clean up. **Never** use archive bombs, malware, or resource-exhaustion payloads.

## 6. Expected Secure Behavior
Extracted paths are resolved (`Path.resolve()`) and verified to start with `dest.resolve()`; total extracted size, file count, and nesting depth are strictly bounded.

## 7. Reliable Detection Methods
- Static analysis/code review of `extractall()`, `adm-zip`, and `tarfile` extraction loops.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `zipfile.extractall(dest)` without path validation is a *suspected weakness*. Observing a harmless `../test.txt` entry write outside `dest` in a local temp dir is *verified evidence*.

## 9. Framework-Specific Remediation
- Validate every archive entry's resolved path (`target.is_relative_to(dest.resolve())` in Python 3.9+) and enforce max file count + max total uncompressed bytes.

## 10. Regression Tests
Add a unit test extracting a synthetic `.zip` with a `../escape.txt` entry and asserting it is rejected.

## 11. Post-Fix Verification
Re-run the synthetic Zip Slip unit test and confirm rejection.

## 12. False-Positive Possibilities
- Modern standard-library `zipfile.extractall()` in newer runtimes that strip leading `..` (still verify explicitly).

## 13. Limitations and Untested Scenarios
- Native C-library vulnerabilities in media codecs (e.g., ImageMagick) require dependency scanning (`trivy`) and are `NOT TESTED` by code review alone.
