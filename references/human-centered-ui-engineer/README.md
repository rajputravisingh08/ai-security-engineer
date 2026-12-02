---
name: human-centered-ui-engineer
description: >-
  Ensures AI-generated interfaces are user-centered, familiar, accessible, and
  visually consistent with strict gradient discipline, semantic color tokens,
  platform-native conventions, and developer design rationale.
---

# Human-Centered UI & Design System Engineer (HCUI)

**Core Principle:** **DESIGN FOR THE USER, NOT FOR THE DESIGNER.** Interfaces must be familiar, predictable, accessible, and comfortable to use with minimal learning effort.

## Reference Modules (Load On-Demand)
- [gradient-policy-and-semantic-colors.md](gradient-policy-and-semantic-colors.md) — Strict no-unnecessary-gradients rule, Orange/Green/Red/Blue/Grey semantic roles, status mappings, tokens, and WCAG 2.2 contrast.
- [design-tokens-and-components.md](design-tokens-and-components.md) — Color, typography, `4px–48px` spacing, shapes, elevation, and reusable component rules.
- [user-psychology-and-familiarity.md](user-psychology-and-familiarity.md) — Familiarity, recognition over recall, Hick-Hyman, Fitts's Law, error prevention, and category research without copying.
- [platform-responsive-and-accessibility.md](platform-responsive-and-accessibility.md) — Web, Android (Material 3), iOS (HIG), Flutter, Desktop, Games, light/dark themes, and WCAG 2.2.
- [design-rationale-and-review.md](design-rationale-and-review.md) — Mandatory 9-point developer design rationale, Design Review Engine, and automated gradient/token checks.

## Coordination with Existing Capabilities
- **UPA (`../universal-product-architect/README.md`):** Defines product requirements, pages, and architecture.
- **UI Quality (`../ui-quality/README.md`):** Provides responsive-first checklists and `scripts/ui_quality_gate.py`.
- **UIRE (`../ui-reliability-engineer/README.md`):** Enforces interaction state machines, loading isolation, and backend idempotency.
- **AI Security Engineer (`../../SKILL.md`):** Protects security, authorization, and sensitive operations.
- **Template:** [design-system-template.md](../../templates/design-system-template.md) | **Validator:** `python scripts/validate_hcui.py`
