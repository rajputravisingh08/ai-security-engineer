# Command, Code & Template Injection

## Standards Mapping
- **OWASP Web Security:** A03:2021 Injection
- **OWASP API Security:** API8:2023 Security Misconfiguration (where applicable); API10:2023 Unsafe Consumption of APIs (indirect)
- **OWASP ASVS:** V5 Validation, Sanitization and Encoding
- **CWE:** CWE-77 (Command Injection), CWE-78 (OS Command Injection), CWE-94 (Code Injection), CWE-1336 (SSTI)
- **NIST SSDF:** PW.4 (Use secure coding practices), PW.7 (Review/analyze code)
- **MITRE ATT&CK:** T1059 (Command and Scripting Interpreter)
- **Not Applicable:** OWASP MASVS/MASTG (mobile-specific client controls do not apply directly to server-side execution), AI application security standards (unless LLM output is passed directly to `eval`/shell).

## Authoritative Sources
- OWASP Top 10:2021 — A03 Injection (`https://owasp.org/Top10/A03_2021-Injection/`) — Version: 2021
- CWE-78: OS Command Injection (`https://cwe.mitre.org/data/definitions/78.html`) — Version/Date: `NOT TESTED` (live version not fetched)
- OWASP ASVS (`https://owasp.org/www-project-application-security-verification-standard/`) — Version/Date: `NOT TESTED` (exact minor version not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- OS command injection via shell metacharacters (`;`, `&&`, `|`, `` ` ``, `$()`).
- Dynamic code evaluation (`eval`, `exec`, `Function` constructor).
- Server-Side Template Injection (SSTI) in Jinja2, EJS, Pug, Twig, or Handlebars.

## 2. How Vulnerabilities Occur
Untrusted user input (query params, JSON fields, filenames, headers) is concatenated into a shell command, `eval()` call, or unescaped template string instead of being passed as data/arguments.

## 3. Realistic Attacker Scenarios
1. A PDF-export endpoint passes a user-supplied filename to `child_process.exec("wkhtmltopdf " + filename)`. An attacker supplies `file.pdf; id` to execute arbitrary OS commands.
2. An email preview endpoint renders `jinja2.Template(user_bio).render()`, allowing `{{7*7}}` or object traversal.

## 4. Affected Technologies and Components
- Node.js (`child_process.exec`, `eval`, `vm`), Python (`subprocess` with `shell=True`, `os.system`, `eval`, `jinja2.Template`), PHP (`exec`, `shell_exec`), Java (`Runtime.exec`), Go (`os/exec` invoking `sh -c`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local dev server or explicitly authorized staging environment only.
- **Setup & Cleanup:** Use a benign, non-destructive marker (e.g., `echo INJECTION_TEST` or arithmetic `{{7*7}}`). Do not read `/etc/passwd`, exfiltrate data, or modify system files. Remove any test artifacts after verification.

## 6. Expected Secure Behavior
User input is treated strictly as literal data. Shell execution is avoided in favor of native libraries; where OS processes are required, arguments are passed as an array without a shell.

## 7. Reliable Detection Methods
- Static analysis (Semgrep rules for `shell=True`, `child_process.exec`, `os.system`, `eval`).
- Code review tracing untrusted request inputs to command/template sinks.

## 8. Finding Verification
- **Hypothesis vs. Evidence vs. Exploitation:** Seeing `shell=True` in code is an *indicator/hypothesis*. Observing a benign local marker (e.g., `49` rendered from `{{7*7}}` in a local fixture) is *evidence*. Full RCE is *exploitation* and is **not** required to confirm the vulnerability.

## 9. Framework-Specific Remediation
- **Python:** Use `subprocess.run(["tool", arg], shell=False, check=True)` with strict allowlist validation.
- **Node.js:** Replace `exec()` with `execFile()` or `spawn()` with `shell: false` and an argument array.
- **Templates:** Use auto-escaping template files (`render_template("file.html", data=user_input)`), never `Template(user_input)`.

## 10. Regression Tests
Add unit/integration tests passing shell metacharacters (`; echo test`, `$(id)`) and template expressions (`{{7*7}}`) and asserting they are rejected or rendered literally.

## 11. Post-Fix Verification
Re-run the local safe probe and regression test suite; confirm the marker is not executed/evaluated and existing functionality passes.

## 12. False-Positive Possibilities
- `subprocess.run` with `shell=False` and hardcoded command + validated enum arguments.
- `eval` used strictly on static, build-time constants (still discouraged, but not user-reachable).

## 13. Limitations and Untested Scenarios
- Static scanners may miss indirect injection through database-stored values (second-order injection) or custom wrapper functions.
- Automated dynamic testing is `NOT TESTED` when no local server or shell is available.
