# Security & Resource Assessment Report

## 1. Project Information
- **Project Name:** `<project-name>`
- **Date:** `<YYYY-MM-DD>`
- **Technology Stack:** `<languages, frameworks, databases, storage, CDN, cloud/infra>`
- **Testing Scope:** `<local / staging / explicitly authorized target>`
- **Assessor:** AI Security Engineer

---

## 2. Summary Metrics & Status Definitions

- **Total Checks Performed:** `<number>`
- **Passed (`PASS`):** `<number>`
- **Warnings (`WARNING`):** `<number>` *(non-critical resource, performance, or configuration findings)*
- **Fixed & Verified (`FIXED`):** `<number>`
- **Failed / Unresolved (`FAIL`):** `<number>`
- **Needs Approval (`NEEDS APPROVAL`):** `<number>`
- **Not Tested / Blocked (`NOT TESTED` / `BLOCKED`):** `<number>`

> **Metric States:**
> - **Measured:** Directly observed from local/authorized execution or instrumentation.
> - **Estimated:** Calculated from static/code analysis; must state **units, scope, assumptions, and method**.
> - **Unavailable (`NOT TESTED`):** Could not be measured or estimated due to missing tools, sandbox limits, or scope.
>
> **Disclaimer:** This assessment reflects only the checks actually executed within the stated scope and available tools. No security assessment can guarantee an application is 100% secure.

---

## 3. Infrastructure, Storage & Resource Status

- **Detected Databases & Rules Status:** `<providers, unknown/unrecognized DBs, rules/authz status>`
- **Storage Provider & Access Status:** `<provider, public/private exposure, signed URLs>`
- **Upload & End-to-End Deletion Verification:** `<DB record, storage object, variants, CDN cache consistency>`
- **Orphaned-File Findings:** `<count / details or NOT TESTED>`
- **CDN & Cache Status:** `<provider, cache headers, private-content caching, invalidation>`
- **Request, Bandwidth & Query Analysis:** `<page-open fetches, duplicate calls, pagination, listeners>`
- **Cost Metrics (Measured / Estimated / Unavailable):** `<values with units, method, scope, assumptions>`
- **Before / After Measurements:** `<when available, or Unavailable>`

---

## 4. Confirmed Vulnerabilities & Findings

| ID | Title | Severity | Status | Location | Summary |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SEC-001` | `<e.g., IDOR on /api/orders/:id>` | `High` | `FIXED` | `<file:line>` | `<brief description>` |

---

## 5. Evidence, Remediation Details & Retest Results

### `SEC-001`: `<Title>`
- **Severity:** `Critical | High | Medium | Low | Informational`
- **Status:** `PASS | FAIL | WARNING | FIXED | PARTIAL | NOT TESTED | BLOCKED | NEEDS APPROVAL | FALSE POSITIVE`
- **Location:** `<file path and line range>`
- **Evidence:** `<command output, request/response, or code snippet>`
- **Remediation Details:** `<what was changed>`
- **Retest Results:** `<exact test/command run after fix and observed result>`

---

## 6. Automatically Fixed Issues

- None.

---

## 7. Approval-Required Issues

*(Include **Impact**, **Rollback Plan**, and **Verification Plan**.)*

- None.

---

## 8. Unresolved Vulnerabilities

- None.

---

## 9. Not-Tested Areas & Limitations

*(List unperformed checks and reasons.)*

---

## 10. Remaining Risks

- `<prioritized recommendations and residual risks>`
