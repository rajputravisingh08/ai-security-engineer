# Mandatory UI/UX Planning Rule (All Apps, Websites & Devices)

Whenever creating, redesigning, fixing, or making any **mobile app, desktop app, website, webpage, web app, or UI/UX** responsive:

1. **Consult ChatGPT First**:
   - Before writing or modifying UI layout code, use the browser automation tool (`https://chatgpt.com`) when available and authorized.
   - Describe the app or website's exact platform (Mobile App / Desktop App / Website / Web App), structure, screens/views, and requirements, and ask ChatGPT for a concrete, production-ready UI/UX plan and layout blueprint covering **Mobile (`360–767px` / phones)**, **Tablet (`768–1023px` / tablets)**, and **Desktop (`1024px+` / laptops & monitors)**.
   - *(If ChatGPT is gated by login/CAPTCHA, report the block clearly instead of bypassing any gate.)*

2. **Build for Every Device Properly (Never Shrink Desktop or Stretch Phone)**:
   - **Desktop (`1024px+`)**: Full persistent navigation and spacious multi-column layouts/tables.
   - **Tablet (`768–1023px`)**: Collapsible drawer/rail navigation (`☰` toggle or `NavigationRail`) and balanced 2-column layouts with zero clipping.
   - **Mobile (`360–767px` / Phones)**: Clean bottom navigation (with a `More` sheet if >4 views), stacked mobile cards (`data-label` or native adaptive cards) instead of wide squeezed tables, `44px+` touch targets, `min-width: 0` / proper flex/expanded constraints, and zero horizontal overflow.

3. **Verify Across All Devices & Screen Sizes**:
   - After implementing the UI, test the live app/page across **Desktop (`1280x800`)**, **Tablet (`768x1024`)**, and **Mobile (`390x844`)** (in Chrome for web/web apps, or device previews/emulators for native/Flutter apps) to confirm zero overflow, proper layout adaptation, and clean interaction.
