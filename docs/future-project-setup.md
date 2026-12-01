# Future Repository Setup Guide

Use **AI Security Engineer** as a universal setup and security engineering system in any future project folder.

## 1. Quick Start
1. Install or copy `ai-security-engineer/` into your agent's skill directory (see [installation.md](installation.md)).
2. Open any future project folder in Google Antigravity, OpenAI Codex, Claude Code, or another compatible agent.
3. Say: **`"Setup this repository."`**

## 2. What Happens Automatically
- **Discovery:** Runs read-only stack, manifest, framework, database, env-var-name (never `.env` values), build/test-command, and tool discovery (`scripts/setup_repository.py --mode inspect`).
- **Safe Agent Configuration:** Creates minimal canonical project instructions (`AGENTS.md`) and `SETUP_PLAN.md` / `SETUP_REPORT.md` only when absent—existing user files are **never overwritten**.
- **Free/OSS Tool Discovery & Skill Creation:** Checks already-installed and free/open-source tools first, and drafts missing project-specific skill playbooks (`templates/reusable-skill.md`, `status: draft`) only when warranted.
- **No-Shell Fallback:** If the host agent lacks shell execution, follow the 22-step manual checklist in [universal-project-setup.md](../references/development-workflow/universal-project-setup.md) directly.

## 3. Updating or Safely Removing Setup Files
- Generated `SETUP_PLAN.md`, `SETUP_REPORT.md`, or `AGENTS.md` are standalone project-local Markdown files and can be edited or deleted anytime without affecting your application source code.
- If a setup task requires installing dependencies, changing IAM/cloud accounts, or modifying production configs, the agent pauses and asks for explicit approval (`docs/approval-policy.md`).
