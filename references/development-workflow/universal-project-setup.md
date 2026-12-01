# Universal Future Project Setup (`"Setup this repository."`)

Guides AI coding agents when a developer opens any project folder and asks **"Setup this repository."**

## 22-Step Universal Repository Setup Workflow
1. Inspect project folder structure (read-only, symlink-safe).
2. Identify programming languages (`scripts/detect_stack.py` / manifests).
3. Identify frameworks and package managers.
4. Identify frontend, backend, and mobile components.
5. Identify databases and external services (and unknown providers requiring review).
6. Identify existing agent instructions (`AGENTS.md`, `SKILL.md`, `.claude/`, `.agents/`).
7. Identify existing project skills and playbooks.
8. Identify build and test commands from actual manifests (never invent commands).
9. Identify required environment variable **names** from `.env.example` / `.env.template` (never read or print `.env` values).
10. Identify missing development/security tools (prefer free/OSS tools first).
11. Identify missing documentation (`README.md`, setup/architecture notes).
12. Identify missing tests.
13. Identify relevant security requirements (Domains `01`–`18` and cross-cutting capabilities).
14. Identify project-specific setup steps.
15. Create or update one concise setup plan (`templates/setup-plan.md` / `SETUP_PLAN.md`) if needed.
16. Configure the project for the detected compatible AI coding agent using canonical instructions (`AGENTS.md` / `SKILL.md`) without duplicating large files across every agent.
17. Add only minimal necessary project-local instructions; **never overwrite existing user instructions** (merge carefully or skip existing files).
18. Create a project-specific skill playbook (`templates/reusable-skill.md`, `status: draft`) only when a workflow is genuinely missing.
19. Install or configure free tools **only when explicitly authorized** (`docs/approval-policy.md`).
20. Run safe local setup and validation commands (e.g., `python scripts/setup_repository.py --root . --mode inspect`).
21. Verify that the project can be built or tested (or mark `NOT TESTED` / `BLOCKED` honestly).
22. Produce a concise setup report (`templates/setup-report.md` / `SETUP_REPORT.md`).

## Agent Compatibility Layer
- **Google Antigravity:** `.agents/skills/` workspace scope, `~/.gemini/config/skills/` global scope; canonical `AGENTS.md` / `SKILL.md`.
- **OpenAI Codex:** `AGENTS.md` and `.agents/skills/` (`$HOME/.agents/skills/` global).
- **Claude Code:** `CLAUDE.md` and `.claude/skills/` (`~/.claude/skills/` global).
- **Cursor:** `NOT VERIFIED` against a Cursor-owned official page; inspect local workspace rules before writing Cursor-specific files.
