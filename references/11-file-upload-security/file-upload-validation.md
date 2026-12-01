# File Upload Validation & Storage

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control / A04:2021 Insecure Design
- **OWASP API Security:** API4:2023 Unrestricted Resource Consumption / API8:2023
- **OWASP ASVS:** V12 Files and Resources
- **CWE:** CWE-434 (Unrestricted Upload of File with Dangerous Type), CWE-22 (Path Traversal)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP File Upload Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-434 (`https://cwe.mitre.org/data/definitions/434.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Uploading executable scripts (`.html`, `.svg` with scripts, `.php`, `.js`) served inline from the same origin.
- Path traversal in `originalname` (`../../app.js`).
- Unbounded file sizes or archive extraction risks.

## 2. How Vulnerabilities Occur
The backend trusts `file.mimetype` or `file.originalname` from the client, stores uploads in a web-accessible directory, or serves them without `Content-Disposition: attachment`.

## 3. Realistic Attacker Scenarios
A user uploads a benign `.svg` or `.html` file containing script tags; when served inline from the app's domain, it executes in the viewer's origin (stored XSS).

## 4. Affected Technologies and Components
- Express (`multer`), FastAPI (`UploadFile`), Django (`FileField`), S3/GCS presigned uploads.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Upload a harmless text/SVG canary file (e.g., `test.txt` renamed to `.png` or a benign `.svg`) to verify magic-byte validation and `Content-Disposition` headers. **Never** upload malware, webshells, or decompression bombs. Delete test files afterward.

## 6. Expected Secure Behavior
Files are validated by magic bytes/content against an allowlist, renamed to random UUIDs, size-limited, stored outside the webroot (or in private object storage), and served with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.

## 7. Reliable Detection Methods
- Code review of upload middleware (`multer`, `UploadFile`) and static file-serving routes.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Missing `fileFilter` in `multer` is a *suspected weakness*. Uploading a harmless `.txt` file disguised as `.png` and seeing it accepted is *verified evidence*.

## 9. Framework-Specific Remediation
- **Node.js (`multer`):** Enforce `limits: { fileSize: ... }`, inspect magic bytes (e.g., `file-type`), and generate a `crypto.randomUUID()` filename.
- **Python (FastAPI):** Validate `file.content_type` + magic bytes, enforce max read size, and store with UUID filenames.

## 10. Regression Tests
Add tests uploading an oversized file and a mismatched-extension benign file, asserting `400`/`413` rejection.

## 11. Post-Fix Verification
Re-run the benign mismatched-extension upload test and confirm rejection.

## 12. False-Positive Possibilities
- Internal admin-only upload tools behind strict auth and non-inline object storage.

## 13. Limitations and Untested Scenarios
- Malware scanning (e.g., ClamAV) is out of scope for static code review and `NOT TESTED` unless configured locally.
