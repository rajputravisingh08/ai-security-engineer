# Strict Gradient Policy & Semantic Color System

## 1. Strict Gradient Policy (Default: NO GRADIENTS)
- **Default:** Use solid backgrounds, clean surfaces, consistent borders, subtle shadows, clear typography, and balanced whitespace.
- **Avoid:** Automatic purple-blue/pink-purple gradients, gradient buttons/cards/sidebars/dashboards, multicolor backgrounds, and decorative neon/glows.
- **Permitted Only When:** (1) explicitly requested by the user, (2) required by an existing brand identity, or (3) serving a clear visual communication purpose—and even then, keep limited, preserve text contrast, and explain the purpose.

## 2. Semantic Color Architecture
Every color has a defined semantic role (choose actual hex values per light/dark theme and brand):
- **ORANGE (`--color-warning`):** Pending, Waiting, Under Review, Attention Required.
- **GREEN (`--color-success`):** Completed, Verified, Approved, Successful, Healthy.
- **RED (`--color-danger`):** Rejected, Failed, Critical Error, Danger, Destructive Action.
- **BLUE (`--color-info`):** Information, Guidance, Links, Neutral Communication, Shipped/Submitted/Refunded.
- **GREY (`--color-neutral`):** Inactive, Disabled, Archived, Neutral, Unavailable, Not Started.

## 3. Core Semantic Tokens & WCAG 2.2 Accessibility
- Tokens: `--color-success`, `--color-success-container`, `--color-on-success`, `--color-warning`, `--color-warning-container`, `--color-on-warning`, `--color-danger`, `--color-danger-container`, `--color-on-danger`, `--color-info`, `--color-info-container`, `--color-on-info`, `--color-neutral`, `--color-neutral-container`, `--color-on-neutral`, `--color-primary`, `--color-on-primary`, `--color-surface`, `--color-surface-elevated`, `--color-background`, `--color-border`, `--color-text-primary`, `--color-text-secondary`.
- **Never use color alone:** Pair semantic colors with text labels and icons (e.g., clock icon + `"Pending"`, check icon + `"Verified"`).
- **Contrast (WCAG 2.2):** At least `4.5:1` for normal text and `3:1` for large text; validate both light and dark themes.
