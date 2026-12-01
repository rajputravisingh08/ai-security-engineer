# Containers & Infrastructure-as-Code (IaC)

## Standards Mapping
- **OWASP Web Security:** A05:2021 Security Misconfiguration
- **OWASP API Security:** API8:2023 Security Misconfiguration
- **OWASP ASVS:** V14 Configuration
- **CWE:** CWE-250 (Execution with Unnecessary Privileges), CWE-732 (Incorrect Permission Assignment)
- **NIST SSDF:** PW.4, PW.8
- **Cloud / Database Practices:** Docker & Kubernetes Least-Privilege / IaC Best Practices
- **MITRE ATT&CK:** T1611 (Escape to Host — container context)
- **Not Applicable:** OWASP MASVS/MASTG, AI application security standards.

## Authoritative Sources
- Docker Docs — Dockerfile Best Practices (`https://docs.docker.com/build/building/best-practices/`) — Version/Date: `NOT TESTED` (live page not fetched)
- Checkov Documentation (`https://www.checkov.io/`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Running containers as `root` (`USER root` or omitted `USER`), `privileged: true`, or mounting host Docker socket (`/var/run/docker.sock`).
- Unpinned base images (`:latest`), secrets in `ENV`/`ARG`, overly permissive `0.0.0.0/0` ingress or wildcard IAM (`*`) in Terraform/IaC.

## 2. How Vulnerabilities Occur
Default Dockerfiles omit a non-root `USER`, `docker-compose.yml` exposes internal DB ports (`5432:5432`) to `0.0.0.0`, or Terraform modules grant `*` permissions for convenience.

## 3. Realistic Attacker Scenarios
A `Dockerfile` with `ENV API_KEY=...` and root execution exposes credentials in image layers and increases container-escape impact.

## 4. Affected Technologies and Components
- `Dockerfile`, `docker-compose.yml`, Kubernetes YAML (`Deployment`, `Pod`), Terraform (`.tf`), Helm. *(Provider-specific cloud checks align with the planned Phase 5 universal adapter registry.)*

## 5. Safe, Authorized Testing Procedures
- **Scope:** Static/config review, local fixtures, and authorized isolated environments only.
- **Setup & Cleanup:** Inspect `Dockerfile`, `docker-compose.yml`, and `.tf` files, or run `checkov` / `trivy config` locally. **Never** modify cloud infrastructure, deploy, or test production infra.

## 6. Expected Secure Behavior
Containers run as non-root `USER`, use pinned/minimal base images, avoid `privileged: true` and host socket mounts, load secrets at runtime (never `ENV`/`ARG`), and IaC enforces least-privilege network/IAM rules.

## 7. Reliable Detection Methods
- Static analysis (`checkov`, `trivy config`) and manual review of `Dockerfile`, Compose, and `.tf` files.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `privileged: true` in `docker-compose.yml` is *configuration evidence* (distinct from verified runtime exposure).

## 9. Framework-Specific Remediation
- Add `USER nonroot` in `Dockerfile`; bind local DB ports to `127.0.0.1:5432:5432`; replace `ENV` secrets with runtime secret mounts; scope Terraform IAM/security groups.

## 10. Regression Tests
Add CI IaC/container lint checks (`trivy config` / `checkov`) failing on `CRITICAL`/`HIGH` misconfigurations.

## 11. Post-Fix Verification
Re-run `trivy config` / `checkov` (or static review) and confirm findings are resolved.

## 12. False-Positive Possibilities
- Ephemeral local-only `docker-compose.yml` dev services clearly isolated from production.

## 13. Limitations and Untested Scenarios
- Live cloud IAM/network runtime state is `NOT TESTED` from repository IaC files alone.
