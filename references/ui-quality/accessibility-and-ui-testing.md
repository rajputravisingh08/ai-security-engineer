# Accessibility & UI Testing

## Authoritative References
- W3C — Web Content Accessibility Guidelines (WCAG) (`https://www.w3.org/WAI/standards-guidelines/wcag/`) — Version/Date: `NOT TESTED` (live page not fetched)
- W3C — WAI-ARIA Authoring Practices Guide (`https://www.w3.org/WAI/ARIA/apg/`) — Version/Date: `NOT TESTED` (live page not fetched)

## 1. Accessibility
- Cover keyboard navigation, visible focus indicators, accessible control names, form labels, color contrast, semantic HTML/landmarks, and basic screen-reader compatibility.
- **Honest Reporting:** Do not claim full WCAG conformance from heuristic or automated checks alone.

## 2. Responsive & Visual Testing
- Test mobile, tablet, desktop, and large-desktop viewports for small-screen navigation, overflow/clipping, responsive grids, typography, token consistency, control dimensions, layout shifts, and visual regression where supported.

## 3. Interaction Testing
- Test single/rapid/double clicks, duplicate request prevention, form double-submit, loading/disabled states, dialogs, dropdowns, and success/error feedback using the project's existing test framework (e.g., Playwright for web, platform tools for mobile).
