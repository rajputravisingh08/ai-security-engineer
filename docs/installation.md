# Installation & Multi-Agent Compatibility Guide

> **Scope Warning:** This guide documents **installation only**. Copying this skill does not install security scanners (`semgrep`, `gitleaks`, `trivy`, etc.), Python/Node dependencies, or external credentials, and does not execute any security scans.

---

## 1. What This Skill Contains

- **Entrypoint:** `SKILL.md` (YAML frontmatter `name: ai-security-engineer`, `description`, safety rules, and 13-stage workflow).
- **Supporting Folders (must be copied together to preserve relative paths):**
  - `references/` — 18 security domains + `ui-quality/` + `development-workflow/`
  - `checklists/` — `ui-quality.md`
  - `scripts/` — Python 3.9+ stdlib-only helper scripts (`detect_stack.py`, `provider_registry.py`, `run_scanners.py`, `structure_validator.py`, `resource_audit.py`, `generate_report.py`, `ui_quality_gate.py`)
  - `templates/` — `security-report.md`, `development-plan.md`, `project-context.md`
  - `docs/` — `architecture.md`, `approval-policy.md`, `installation.md`

---

## 2. Agent-by-Agent Compatibility & Placement

> **Format vs. Runtime Capability:** `SKILL.md` placement support does **not** guarantee that every bundled script in `scripts/` will execute in every agent. Actual tool access, command execution, permissions, credentials, APIs, and network access depend on the host environment.

| Agent | Format & Placement Status | Project/Workspace Path | User/Global Path | Notes & Verification |
| :--- | :--- | :--- | :--- | :--- |
| **Google Antigravity** | `SUPPORTED` | `.agents/skills/ai-security-engineer/` | `~/.gemini/config/skills/ai-security-engineer/` | Supported by Google Antigravity Skills guidance (legacy `.agent/skills/` superseded). Hot-reload without a new session: `NOT VERIFIED`. |
| **Claude Code** | `SUPPORTED` | `.claude/skills/ai-security-engineer/` | `~/.claude/skills/ai-security-engineer/` | Supported by Anthropic Claude Code Skills (`SKILL.md` format). Hot-reload without a new session: `NOT VERIFIED`. |
| **OpenAI Codex** | `SUPPORTED` | `.agents/skills/ai-security-engineer/` | `$HOME/.agents/skills/ai-security-engineer/` | Supported by OpenAI Codex Skills (`SKILL.md` format). Hot-reload without a new session: `NOT VERIFIED`. |
| **Cursor** | `NOT VERIFIED` | `NOT VERIFIED` | `NOT VERIFIED` | No current Cursor-owned official page could be directly verified (cited `cursor.com` docs may redirect). Safe manual fallback: check your local Cursor version's Skills/Rules settings before copying. |

---

## 3. Safe Manual Installation

1. Copy the **entire** `ai-security-engineer/` directory (preserving `SKILL.md` and all sibling folders `references/`, `checklists/`, `scripts/`, `templates/`, `docs/`) into the target agent's skill directory listed above.
2. Start a new session (or reload the workspace/agent) if the skill does not appear immediately. *(Hot-reload behavior without a new session is `NOT VERIFIED`.)*
3. **Verify Discovery:** Ask the agent *"What skills are available?"* or *"Use the ai-security-engineer skill to inspect this project's stack"* and confirm it references `SKILL.md`.

---

## 4. Sources Consulted (`2026-12-01`)

*(Note: Direct HTTP page fetches and redirect-chain inspections were not performed; claims above rely on `search_web` results from `2026-12-01` and are marked `NOT VERIFIED` where a current product-owned page was not confirmed.)*

- **Agent Skills Specification** (`https://agentskills.io/`) — General `SKILL.md` frontmatter and progressive-disclosure format.
- **Anthropic Claude Code Skills** (`https://docs.anthropic.com/en/docs/claude-code/skills`) — `.claude/skills/<name>/SKILL.md` and `~/.claude/skills/<name>/SKILL.md` placement.
- **OpenAI Codex Skills** (`https://developers.openai.com/codex/skills`) — `.agents/skills/` and `$HOME/.agents/skills/` placement.
- **Google Antigravity Skills** (Google/Antigravity `search_web`, `2026-12-01`) — `.agents/skills/` workspace scope and `~/.gemini/config/skills/` global scope.
- **Cursor Documentation** — `NOT VERIFIED` (no accessible Cursor-owned page confirmed).
