# Dependency & Lockfile Security

## Standards Mapping
- **OWASP Web Security:** A06:2021 Vulnerable and Outdated Components / A08:2021 Software and Data Integrity Failures
- **OWASP API Security:** API8:2023 Security Misconfiguration (indirect)
- **OWASP ASVS:** V14.2 Dependency
- **CWE:** CWE-1104 (Use of Unmaintained Third Party Components), CWE-829 (Inclusion of Functionality from Untrusted Control Sphere)
- **NIST SSDF:** PW.4, PS.3, RV.1
- **MITRE ATT&CK:** T1195.002 (Compromise Software Supply Chain)
- **Not Applicable:** OWASP MASVS/MASTG (unless reviewing mobile SDKs/Gradle/CocoaPods), AI application security standards.

## Authoritative Sources
- OWASP Dependency-Check (`https://owasp.org/www-project-dependency-check/`) — Version/Date: `NOT TESTED` (live page not fetched)
- NIST SSDF — SP 800-218 (`https://csrc.nist.gov/publications/detail/sp/800-218/final`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Known-vulnerable or unmaintained/abandoned dependencies (CVEs).
- Lockfile and manifest drift; unpinned ranges (`*`, `latest`).
- Dependency confusion, typosquatting, malicious `postinstall`/`setup.py` scripts, compromised maintainer releases, and risky transitive dependencies.

## 2. How Vulnerabilities Occur
Projects omit lockfiles, install unverified packages, run arbitrary `postinstall` scripts in CI, or use unpinned version ranges across internal/public registries.

## 3. Realistic Attacker Scenarios
A build pipeline resolves an internal package name from a public registry (dependency confusion) or executes a malicious `postinstall` script during `npm install`.

## 4. Affected Technologies and Components
- npm/yarn/pnpm (`package.json`, `package-lock.json`), Python (`requirements.txt`, `pyproject.toml`), Go (`go.mod`/`go.sum`), Java (`pom.xml`), Rust (`Cargo.lock`), Flutter (`pubspec.lock`), PHP (`composer.lock`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Local offline/static manifest & lockfile review, or local `npm audit` / `pip-audit` / `trivy` / `dependency-check` against owned manifests.
- **Setup & Cleanup:** **Never** install unknown packages or execute suspicious package scripts as a test.

## 6. Expected Secure Behavior
Dependencies are pinned via committed lockfiles; registries are scoped/trusted; install scripts are restricted (`--ignore-scripts` where feasible); provenance/checksums are verified; dependency surface is minimized.

## 7. Reliable Detection Methods
- Static inspection of manifests/lockfiles and running `npm audit`, `pip-audit`, `trivy`, or OWASP Dependency-Check when available.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** A CVE appearing in an advisory is a *suspected weakness*. Confirming the affected version is present in the lockfile **and** the vulnerable function/config is reachable in code is *verified evidence*.

## 9. Framework-Specific Remediation
- Commit lockfiles (`package-lock.json`, `poetry.lock`, `go.sum`); apply verified updates; review breaking/major upgrades before applying; remove unused dependencies.

## 10. Regression Tests
Add CI checks (`npm ci` / `pip-audit` / `trivy fs`) failing on high/critical reachable CVEs or lockfile drift.

## 11. Post-Fix Verification
Re-run the local dependency scanner and existing test suite after upgrading.

## 12. False-Positive Possibilities
- Dev-only build tools (`eslint`, `pytest`) with CVEs not reachable in production runtime.

## 13. Limitations and Untested Scenarios
- Transitive runtime reachability and live advisory databases are `NOT TESTED` in offline/no-scanner environments.
