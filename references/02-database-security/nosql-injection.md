# NoSQL Injection

## Standards Mapping
- **OWASP Web Security:** A03:2021 Injection
- **OWASP API Security:** API8:2023 Security Misconfiguration (where applicable)
- **OWASP ASVS:** V5.3 Output Encoding and Injection Prevention
- **CWE:** CWE-943 (Improper Neutralization of Special Elements in Data Query Logic)
- **NIST SSDF:** PW.4, PW.7
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- OWASP Web Security Testing Guide — Testing for NoSQL Injection (`https://owasp.org/www-project-web-security-testing-guide/`) — Version/Date: `NOT TESTED` (live page not fetched)
- CWE-943 (`https://cwe.mitre.org/data/definitions/943.html`) — Version/Date: `NOT TESTED` (live version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Operator injection using query objects (`{"$ne": null}`, `{"$gt": ""}`, `{"$regex": ".*"}`).
- JavaScript injection in `$where` or MapReduce queries.

## 2. How Vulnerabilities Occur
Express/Fastify/Flask endpoints pass parsed JSON request bodies (`req.body.username`) directly into `collection.findOne({ username: req.body.username })` without verifying the input is a primitive string.

## 3. Realistic Attacker Scenarios
An attacker sends `{"username": {"$ne": null}, "password": {"$ne": null}}` to a MongoDB-backed login endpoint and authenticates as the first user in the collection.

## 4. Affected Technologies and Components
- MongoDB, Mongoose, PyMongo, CouchDB, Redis (command injection via CRLF).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local database or explicitly authorized staging environment only.
- **Setup & Cleanup:** Send a benign JSON object `{"$ne": null}` to a local test endpoint and observe whether it matches unintended records or throws a type error.

## 6. Expected Secure Behavior
All query inputs are strictly schema-validated (e.g., Zod, Joi, Pydantic) to ensure expected primitive types (`string`, `number`) and reject `$`-prefixed operator keys.

## 7. Reliable Detection Methods
- Static analysis for `req.body` or `request.json` passed directly into `.find()`, `.findOne()`, or `.updateOne()`.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Passing `req.body` to `findOne` is a *hypothesis*. Observing `{"$ne": null}` return a record on a local fixture is *evidence*.

## 9. Framework-Specific Remediation
- **Node.js (Express/Mongoose):** Validate inputs with Zod (`z.string()`) or `express-mongo-sanitize` to strip `$` and `.` keys.
- **Python (PyMongo/FastAPI):** Use Pydantic models with explicit `str` types so dict payloads are rejected with `422`.

## 10. Regression Tests
Add tests sending `{"$ne": null}` and `{"$gt": ""}` in JSON fields and asserting a `400`/`422` validation error.

## 11. Post-Fix Verification
Re-run the local operator-injection test and confirm `400`/`422` is returned.

## 12. False-Positive Possibilities
- Endpoints already guarded by strict Pydantic/Zod schema validation.

## 13. Limitations and Untested Scenarios
- Dynamic testing is `NOT TESTED` if no local MongoDB/NoSQL instance is running.
