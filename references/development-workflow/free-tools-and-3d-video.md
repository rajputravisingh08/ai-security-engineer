# Free & Open-Source Tools, Safe Installation & 3D/Video Workflows

## 1. Free and Open-Source Tools First
Investigate tooling in this priority order before recommending paid options:
1. Existing tools already installed on the host.
2. Free and open-source software (OSS).
3. Free plugins and free legitimate integrations.
4. Free-tier services (never assume a free tier or subscription without checking).
5. Paid options **only** if no suitable free solution exists and with explicit developer approval.

Before using or installing any new tool, inspect: official source, license, maintenance status, required permissions, dependencies, security risks, compatibility, and installation requirements. Never execute untrusted downloaded scripts blindly.

## 2. Safe Tool Installation & Configuration
- Check official installation method, environment compatibility, admin-privilege requirements, and system config impact.
- Prefer project-local dependencies and portable tools; never purchase paid tools or overwrite existing user configuration without approval.
- Install/configure only when permitted, verify that the tool works, and document the setup.
- If an external account/login is required, ask the developer to sign in through the host's secure UI—never request passwords/keys in chat.

## 3. Video Editing and 3D Animation Workflow
When a task requests a video, animation, or 3D scene:
1. Research animation principles, modeling, rigging, materials, lighting, camera setup, composition, rendering, timing, video export, and free/OSS software (e.g., Blender) before generating low-quality output from guesswork.
2. Never assume Blender or any renderer is installed; check host capabilities honestly.
3. If a missing workflow is needed repeatedly, draft a dedicated reusable skill (`templates/reusable-skill.md`, `status: draft`).
4. Execute in order: storyboard/scene plan -> permitted assets -> build scene -> animate -> render -> export -> verify playable output -> fix visual/technical issues.
5. If rendering is unsupported in the current environment, deliver as much verified scene/project/storyboard work as possible and report the exact rendering limitation (`UNAVAILABLE` / `NOT TESTED`). Never pretend a rendered video exists.
