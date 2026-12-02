# UI/UX, Page Specification & Responsive Architecture

Coordinate with `../ui-quality/README.md` for visual quality gates and design tokens.

## 1. Per-Page / Screen Specification
Every non-trivial page/screen must specify:
- Name, purpose, user role, route/URL, layout structure (header, sidebar, nav, main content, footer).
- Interactive components (cards, forms, buttons, tables, filters, search, modals, drawers).
- Data dependencies, API requirements, and **all 11 UI states**: `default`, `loading`, `success`, `error`, `empty`, `disabled`, `hover`, `focus`, `active`, `validation`, and `offline` (where relevant).
- Responsive behavior and WCAG accessibility requirements.

## 2. Content-Driven Responsive Design
- **Web:** Small/large mobile, tablet, small laptop, desktop, ultra-wide; mobile drawer, collapsible sidebar, adaptive forms/tables, zero horizontal overflow.
- **Mobile:** Portrait/landscape, safe areas, keyboard visibility, foldable/tablet layouts, accessibility font scaling.
- **Desktop:** Window resizing, minimum dimensions, multi-window, keyboard shortcuts, high-DPI.

## 3. Design System Tokens
Define color tokens (light/dark if needed), typography scale, spacing, grid, radii, shadows/elevation, and component variants consistently.
