---
trigger: always_on
description: "Strictly consult ChatGPT in the browser for a responsive multi-device UI/UX plan before implementing or redesigning any UI."
---

# Mandatory UI/UX Planning Rule (All Devices)

Whenever anyone asks to create, redesign, fix, or make any web app, webpage, or UI/UX responsive:

1. **Consult ChatGPT First**:
   - Before writing or modifying UI layout code, use the `browser` subagent to open `https://chatgpt.com`.
   - Describe the app's exact structure, views, and requirements, and ask ChatGPT for a concrete, production-ready UI/UX plan and layout blueprint covering **Mobile (`360–767px`)**, **Tablet (`768–1023px`)**, and **Desktop (`1024px+`)**.
   - *(If ChatGPT is gated by login/CAPTCHA, report the block clearly instead of bypassing any gate.)*

2. **Build for Every Device Properly (Never Shrink Desktop)**:
   - **Desktop (`1024px+`)**: Full persistent navigation and spacious multi-column layouts/tables.
   - **Tablet (`768–1023px`)**: Collapsible drawer/rail navigation (`☰` toggle) and balanced 2-column layouts with zero clipping.
   - **Mobile (`360–767px`)**: Clean bottom navigation (with a `More` sheet if >4 views), stacked mobile cards (`data-label`) instead of wide squeezed tables, `44px+` touch targets, `min-width: 0` on grid/flex children, and zero horizontal page overflow.

3. **Verify Across All Viewports**:
   - After implementing the UI, test the live page in Chrome across **Desktop (`1280x800`)**, **Tablet (`768x1024`)**, and **Mobile (`390x844`)** to confirm zero horizontal overflow, proper layout stacking, and clean interaction.
