# AI Security Engineer — Complete Setup Guide

A practical, step-by-step guide to downloading, installing, verifying, and using **AI Security Engineer** (`v1.0.0`) on Windows, macOS, and Linux.

---

## 1. What is AI Security Engineer?

**AI Security Engineer** is an open-source, modular Agent Skill (`SKILL.md`) and Python 3.9+ offline toolkit that helps compatible AI coding agents:
- Detect project stacks, frameworks, databases, and installed tools cleanly (`scripts/detect_stack.py`).
- Perform structured threat modeling and evidence-based security reviews across **18 security domains (46 categories)** plus API/Client/Token/Database, App Store/Billing, UI Quality, and SEO/Visibility workflows.
- Bootstrap new or existing repositories non-destructively when asked **`"Setup this repository."`** (`scripts/setup_repository.py`).

> **Scope & Accuracy Notice:** Installing this skill adds documentation, templates, and read-only Python helper scripts. It does **not** automatically install third-party scanners (`semgrep`, `gitleaks`, `trivy`, etc.), execute active scans without authorization, or guarantee detection of every vulnerability.

---

## 2. Requirements and Prerequisites

- **Python:** **Python 3.9+** (standard library only; zero third-party `pip` packages are required for bundled scripts and offline tests).
- **Git (optional for cloning):** Git CLI if you prefer `git clone` over downloading the ZIP archive.
- **Compatible AI Coding Agent:** Google Antigravity, OpenAI Codex, or Claude Code (Cursor and other agents are `NOT VERIFIED`; see agent notes below).
- **External Security Scanners (Optional):** Tools such as `semgrep`, `gitleaks`, `trivy`, `npm`, `pip-audit`, `checkov`, or `playwright` are optional and must be installed separately only if needed and approved.

Confirm Python is available:
```bash
python --version
```

---

## 3. Download ZIP or Clone Repository

### Option A: Clone with Git (Recommended)
```bash
git clone https://github.com/rajputravisingh08/ai-security-engineer.git
cd ai-security-engineer
```

### Option B: Download Release ZIP (`v1.0.0`)
1. Open https://github.com/rajputravisingh08/ai-security-engineer/releases/tag/v1.0.0.
2. Download **`Source code (zip)`** (`https://github.com/rajputravisingh08/ai-security-engineer/archive/refs/tags/v1.0.0.zip`).
3. Extract the archive and rename the extracted folder to `ai-security-engineer`.

> **Important:** Always copy the **entire** `ai-security-engineer/` directory—including `SKILL.md` and its sibling folders (`references/`, `checklists/`, `scripts/`, `templates/`, `data/`, `docs/`)—so relative paths inside `SKILL.md` resolve properly.

---

## 4. Install in Google Antigravity

Google Antigravity supports the `SKILL.md` Agent Skills layout:
1. Copy the entire `ai-security-engineer/` directory into one of:
   - **Workspace scope:** `<your-project>/.agents/skills/ai-security-engineer/`
   - **User/global scope (macOS/Linux):** `~/.gemini/config/skills/ai-security-engineer/`
   - **User/global scope (Windows):** `%USERPROFILE%\.gemini\config\skills\ai-security-engineer\`
2. Start a new Antigravity session (hot-reload behavior without starting a new session is `NOT VERIFIED`).

*(Note: Legacy `.agent/skills/` is superseded by `.agents/skills/`. See [installation.md](installation.md).)*

---

## 5. Install in OpenAI Codex

OpenAI Codex supports `SKILL.md` skills and canonical `AGENTS.md` project instructions:
1. Copy the entire `ai-security-engineer/` directory into one of:
   - **Workspace scope:** `<your-project>/.agents/skills/ai-security-engineer/`
   - **User/global scope (macOS/Linux):** `$HOME/.agents/skills/ai-security-engineer/`
   - **User/global scope (Windows):** `%USERPROFILE%\.agents\skills\ai-security-engineer\`
2. Start a new Codex session so the skill is discovered.

---

## 6. Install in Claude Code

Claude Code discovers `SKILL.md` skills from `.claude/skills/`:
1. Copy the entire `ai-security-engineer/` directory into one of:
   - **Workspace scope:** `<your-project>/.claude/skills/ai-security-engineer/`
   - **User/global scope (macOS/Linux):** `~/.claude/skills/ai-security-engineer/`
   - **User/global scope (Windows):** `%USERPROFILE%\.claude\skills\ai-security-engineer\`
2. Start a new Claude Code session to load the skill.

> **Unverified Agents:** **Cursor** and other third-party agents without verified official documentation in this repository are marked `NOT VERIFIED`. Check your local Cursor version's Rules/Skills documentation before copying files.

---

## 7. Workspace / Project-Level Installation

Use workspace installation when you want a specific repository and team collaborators to use the same skill layout:
1. From inside your target project root, copy `ai-security-engineer/` into `.agents/skills/ai-security-engineer/` (Antigravity/Codex) or `.claude/skills/ai-security-engineer/` (Claude Code).
2. Example on macOS/Linux:
   ```bash
   mkdir -p .agents/skills
   cp -R /path/to/ai-security-engineer .agents/skills/ai-security-engineer
   ```
3. Verify `SKILL.md` exists at `.agents/skills/ai-security-engineer/SKILL.md` (or `.claude/skills/ai-security-engineer/SKILL.md`).

---

## 8. User / Global Installation

Use user/global installation when you want the skill available across multiple repositories on your machine:
1. Copy `ai-security-engineer/` to your agent's global folder:
   - **Google Antigravity (macOS/Linux):** `~/.gemini/config/skills/ai-security-engineer/`
   - **OpenAI Codex (macOS/Linux):** `$HOME/.agents/skills/ai-security-engineer/`
   - **Claude Code (macOS/Linux):** `~/.claude/skills/ai-security-engineer/`
2. Keep the entire folder intact (`SKILL.md`, `references/`, `scripts/`, `templates/`, `data/`, `docs/`).

---

## 9. Windows Installation Paths

On Windows (PowerShell), copy the extracted or cloned `ai-security-engineer/` directory to the exact path for your agent:

- **Google Antigravity (Global):**
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
  Copy-Item -Recurse -Force ".\ai-security-engineer" "$env:USERPROFILE\.gemini\config\skills\ai-security-engineer"
  ```
- **OpenAI Codex (Global):**
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills" | Out-Null
  Copy-Item -Recurse -Force ".\ai-security-engineer" "$env:USERPROFILE\.agents\skills\ai-security-engineer"
  ```
- **Claude Code (Global):**
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
  Copy-Item -Recurse -Force ".\ai-security-engineer" "$env:USERPROFILE\.claude\skills\ai-security-engineer"
  ```
- **Workspace Scope (Any Supported Agent, PowerShell):**
  - Antigravity / Codex: `<your-project>\.agents\skills\ai-security-engineer\SKILL.md`
  - Claude Code: `<your-project>\.claude\skills\ai-security-engineer\SKILL.md`

---

## 10. Verify Skill Discovery

1. Start a new session in your coding agent inside a project folder.
2. Ask the agent:
   > *"What skills are available? Inspect `ai-security-engineer` (`SKILL.md`) without modifying files."*
3. Confirm the agent locates `SKILL.md` and can reference `scripts/` and `references/` without inventing unavailable tools.

---

## 11. First-Use Example: `"Setup this repository."`

To configure any future software repository safely without overwriting existing instructions:
1. Open the target project folder in your coding agent and prompt:
   > **`"Setup this repository."`**
2. Or run the repository bootstrap helper directly in non-destructive `write-setup` mode:
   ```bash
   python scripts/setup_repository.py --root /path/to/your-project --mode write-setup --agent canonical
   ```
   - Supported `--agent` values: `canonical`, `antigravity`, `codex`, `claude`, `all`.
   - Generates `SETUP_PLAN.md`, `SETUP_REPORT.md`, and `AGENTS.md` (plus `CLAUDE.md` when `claude`/`all` is selected) **only if those files do not already exist**. Existing user files are never overwritten.
   - Extracts environment variable **names** only from `.env.example` / `.env.template` / `.env.sample`; never reads `.env` secrets.

---

## 12. Read-Only Repository Inspection

Before making any file changes in a project, run safe read-only inspection commands:

```bash
# Inspect project stack, languages, frameworks, and installed security CLIs
python scripts/detect_stack.py /path/to/your-project

# Read-only universal repository setup inspection (JSON)
python scripts/setup_repository.py --root /path/to/your-project --mode inspect --json

# Check structure, .gitignore coverage, and potential unignored secret files
python scripts/structure_validator.py /path/to/your-project
```

---

## 13. Available Helper Scripts and Their Exact Commands

All scripts in `scripts/` use Python 3.9+ standard library only and follow safe read-only or non-executing defaults:

| Script | Exact Command | Purpose |
| :--- | :--- | :--- |
| `detect_stack.py` | `python scripts/detect_stack.py [path]` | Read-only language, framework, database, cloud, and CLI scanner discovery. |
| `setup_repository.py` | `python scripts/setup_repository.py --root [path] --mode {inspect,write-setup} [--agent {canonical,antigravity,codex,claude,all}] [--json]` | Inspect project setup or create absent `SETUP_PLAN.md`, `SETUP_REPORT.md`, and `AGENTS.md`/`CLAUDE.md`. |
| `structure_validator.py` | `python scripts/structure_validator.py [path]` | Read-only `.gitignore`, unignored secret-file, and duplicate-content audit (symlink-safe). |
| `run_scanners.py` | `python scripts/run_scanners.py --inventory` | Safe scanner orchestrator (defaults to `--inventory`; supports `--dry-run`, and gates `--execute` with `--authorized-target` & `--scope`). |
| `provider_registry.py` | `python scripts/provider_registry.py --list` | Read-only listing of registered provider adapter contracts as JSON. |
| `resource_audit.py` | `python scripts/resource_audit.py [path]` | Read-only static resource, listener, and deletion-consistency audit. |
| `generate_report.py` | `python scripts/generate_report.py --input findings.json [--output report.md] [--force]` | Generate sanitized Markdown security report from structured JSON findings. |
| `ui_quality_gate.py` | `python scripts/ui_quality_gate.py [path]` | Read-only UI framework/config/route inventory and quality-gate report. |
| `seo_audit.py` | `python scripts/seo_audit.py --root [path] [--json]` | Conservative offline static HTML metadata, `robots.txt`, `sitemap.xml`, and JSON-LD syntax audit. |
| `check_markdown_links.py` | `python scripts/check_markdown_links.py [--root .]` | Offline internal Markdown link checker across the repository. |
| `agent_capability_registry.py` | `python scripts/agent_capability_registry.py --validate` | Read-only offline validator for `data/agent-capability-registry.json`. |
| `billing_provider_registry.py` | `python scripts/billing_provider_registry.py --validate` | Read-only offline validator for `data/billing-provider-registry.json`. |
| `skill_playbook_registry.py` | `python scripts/skill_playbook_registry.py --validate` | Read-only offline validator for `data/skill-playbooks.json` and playbook headings/paths. |

---

## 14. Run Project Validation / Tests

From the `ai-security-engineer/` repository root, run the full offline validation suite:

```bash
python -m unittest discover -s tests -v
python scripts/check_markdown_links.py
python scripts/structure_validator.py .
python scripts/agent_capability_registry.py --validate
python scripts/billing_provider_registry.py --validate
python scripts/skill_playbook_registry.py --validate
python scripts/setup_repository.py --root . --mode inspect --json
```

All scripts and unit tests run completely offline without installing dependencies. *(Note: Live external scanners, provider APIs, and live runtime targets are `NOT TESTED` unless run explicitly with authorization.)*

---

## 15. Troubleshooting

- **Skill not discovered by the agent:** Verify `SKILL.md` is directly inside `.agents/skills/ai-security-engineer/` (or `.claude/skills/ai-security-engineer/`), not nested twice (e.g., `ai-security-engineer/ai-security-engineer/SKILL.md`), and start a new agent session.
- **`python` command not found on Windows/macOS:** Try `py -3 --version` on Windows or `python3 --version` on macOS/Linux, and confirm Python 3.9+ is installed and on `PATH`.
- **Relative script paths fail from another workspace:** Run helper scripts with the full path to the installed skill's `scripts/` directory, e.g., `python ~/.gemini/config/skills/ai-security-engineer/scripts/setup_repository.py --root . --mode inspect`.
- **`run_scanners.py --inventory` marks scanners unavailable:** Copying this skill does not install third-party scanners (`semgrep`, `gitleaks`, `trivy`). The skill still works via manual/static code inspection and marks unavailable automated scanners honestly as `NOT TESTED`.
- **Setup did not modify `AGENTS.md` or `SETUP_PLAN.md`:** By design, `setup_repository.py --mode write-setup` never overwrites existing files. Inspect `skipped_existing_files` in the output and merge manually if desired.

---

## 16. Security Boundaries and Authorization

This skill enforces strict safety rules ([SECURITY.md](../SECURITY.md) and [approval-policy.md](approval-policy.md)):
- **Never expose secrets:** Never paste `.env` values, private keys, service-account JSON credentials, tokens, or session cookies into prompts, logs, or reports.
- **Read-only by default:** Stack discovery, SEO audit, structure validation, and setup inspection do not mutate application code or read outside-root symlinks.
- **Explicit Approval Required (`NEEDS APPROVAL`):** Production DB/rules/IAM changes, installing tools or dependencies, credential rotation, public search/webmaster submissions, paid usage, real purchases, and production deployments require explicit user approval with an Impact, Rollback, and Verification Plan.
- **Live Testing Boundary:** Do not run `scripts/run_scanners.py --execute` against production or unauthorized third-party systems.

---

## 17. How to Report Bugs and Contribute

- **Report a Bug:** Open an issue using [.github/ISSUE_TEMPLATE/bug_report.yml](../.github/ISSUE_TEMPLATE/bug_report.yml) (never include secrets or private tokens).
- **Request a Feature or Adapter:** Open a feature request using [.github/ISSUE_TEMPLATE/feature_request.yml](../.github/ISSUE_TEMPLATE/feature_request.yml).
- **Contribute Code or Docs:** Follow [CONTRIBUTING.md](../CONTRIBUTING.md), [.github/PULL_REQUEST_TEMPLATE.md](../.github/PULL_REQUEST_TEMPLATE.md), and [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md). Ensure Python 3.9+ stdlib compatibility and pass all offline tests and Markdown link checks before opening a PR.
- **Report a Security Issue in This Skill:** Follow private reporting guidance in [SECURITY.md](../SECURITY.md); do not post exploit details in public issues.

---

## 18. Official Repository and Release Links

- **Repository:** https://github.com/rajputravisingh08/ai-security-engineer
- **Latest Release (`v1.0.0`):** https://github.com/rajputravisingh08/ai-security-engineer/releases/tag/v1.0.0
- **Source Archive (`v1.0.0` ZIP):** https://github.com/rajputravisingh08/ai-security-engineer/archive/refs/tags/v1.0.0.zip
- **GitHub Actions CI (`Validate`):** https://github.com/rajputravisingh08/ai-security-engineer/actions
- **Multi-Agent Installation Matrix:** [installation.md](installation.md)
- **Future Project Setup Overview:** [future-project-setup.md](future-project-setup.md)
- **License:** [Apache License 2.0](../LICENSE)
