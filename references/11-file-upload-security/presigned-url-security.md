# Presigned URL Security

## Standards Mapping
- **OWASP Web Security:** A01:2021 Broken Access Control
- **OWASP API Security:** API1:2023 BOLA / API4:2023 Unrestricted Resource Consumption
- **OWASP ASVS:** V12.4 File Storage
- **CWE:** CWE-284 (Improper Access Control), CWE-770 (Allocation of Resources Without Limits)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK:** T1530 (Data from Cloud Storage)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- AWS S3 Presigned URLs Documentation (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-284 (`https://cwe.mitre.org/data/definitions/284.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Generating presigned upload/download URLs without checking user ownership or role.
- Long-lived presigned URLs or missing `Content-Type` / `content-length-range` conditions.

## 2. How Vulnerabilities Occur
An endpoint `/api/files/presign?key=...` accepts a client-supplied object key and signs a URL without enforcing a user-scoped prefix or size/type conditions.

## 3. Realistic Attacker Scenarios
User A requests a presigned download URL for `users/user-b/synthetic-doc.pdf` and reads User B's file.

## 4. Affected Technologies and Components
- AWS S3 (`@aws-sdk/s3-request-presigner`, `boto3`), Google Cloud Storage, Cloudflare R2, MinIO.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local emulator (e.g., MinIO/LocalStack) or explicitly authorized test bucket with synthetic files only.
- **Setup & Cleanup:** Request a presigned URL for another synthetic user's key and check whether it is denied. Never access real customer data or expose live credentials.

## 6. Expected Secure Behavior
Object keys are generated/scoped server-side (`users/{currentUser.id}/{uuid}`), URLs have short expirations (e.g., 60–300s), and upload policies enforce `content-length-range` and allowed `Content-Type`.

## 7. Reliable Detection Methods
- Code review of presigned URL generation endpoints.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** Accepting `req.query.key` directly in `getSignedUrl()` is a *suspected weakness*. Receiving a valid signed URL for another synthetic user's key locally is *verified evidence*.

## 9. Framework-Specific Remediation
- Generate keys server-side with `userId` prefix, enforce short `expiresIn`, and use `createPresignedPost` with `content-length-range`.

## 10. Regression Tests
Add tests asserting User A cannot obtain a presigned URL for User B's key.

## 11. Post-Fix Verification
Re-run the cross-user presign test and confirm `403`/`404`.

## 12. False-Positive Possibilities
- Presigned URLs for intentionally public assets.

## 13. Limitations and Untested Scenarios
- Live cloud bucket IAM policies are `NOT TESTED` without an emulator or authorized test environment.
