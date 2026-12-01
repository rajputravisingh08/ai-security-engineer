# Creative Assets, Research-Informed Content & Reusable Playbooks

## 1. Design, Icon, Image, and Video Workflows
Extend [`references/ui-quality/`](../ui-quality/README.md) without duplicating it:
- **UI Design:** Understand user needs and existing design system first; plan layout, hierarchy, responsiveness, and accessibility; produce original work; verify rendered UI at relevant viewports when an authorized browser is available (otherwise mark `NOT TESTED`).
- **Icons:** Inspect existing assets and installed icon libraries first; prefer consistent, license-compatible installed libraries; do not install libraries without approval; avoid random emoji as UI icons.
- **Images:** Discover actual image tools and permissions first; define purpose, format, dimensions, and output path; verify the output file exists, opens, and renders; never claim an unavailable tool was used.
- **Video:** Discover actual video tools and authorized assets; define storyboard, aspect ratio, resolution, duration, and format; verify playable output or mark rendering `UNAVAILABLE`.
- **Figma / Canva:** Use only if explicitly exposed and authorized by the host; never assume connected accounts.

## 2. Research-Informed Content & SEO
Extend [`references/seo-visibility/`](../seo-visibility/README.md) without duplicating it:
- Read user instructions and source docs; research reliable sources when claims need verification; draft original content with provenance; verify links/metadata locally; never publish without approval.
- Never promise rankings, indexing, AI citations, or rich results; keep legal/trust pages as drafts requiring developer/legal review.

## 3. Reusable Task-Specific Playbooks (Process Guidance)
- Search existing references, templates, and host skills before proposing a new playbook; avoid duplicates and one-off trivial playbooks.
- Place playbooks in a documented project location (never auto-install into user-level agent directories).
- State scope, prerequisites, workflow, provenance, approval boundaries, validation steps, and limitations.
- Mark new playbooks `draft` until exercised on a real authorized task or representative local fixture with recorded evidence. Structural validation (`scripts/skill_playbook_registry.py`) verifies file existence, safe in-root paths, required template headings (`templates/reusable-skill.md`), and metadata—it does **not** prove recorded evidence is truthful; review and actual execution are still required before marking `validated`.
- Generated playbooks must never override `SKILL.md`, `SECURITY.md`, `docs/approval-policy.md`, or user instructions.
