# Developer Design Rationale & Review Engine

## 1. Mandatory Developer Explanation
After designing a significant page, component, or workflow, explain concisely:
1. Design decision made and why.
2. User problem solved and supporting usability principle.
3. Why the semantic color, layout, and navigation pattern were chosen.
4. Alternatives considered and accessibility considerations.

## 2. Design Review & Automated Validation
- Audit **Color, Typography, Navigation, Interaction, Layout, Accessibility, Responsive, and Psychology** before completing UI work.
- Automated checks (`scripts/validate_hcui.py --scan-gradients [path]`, Playwright, axe-core, Lighthouse) should **flag** gradients for human/design-system review rather than blindly deleting intentional brand gradients.
