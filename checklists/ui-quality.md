# UI Quality & Consistency Checklist

- [ ] **Responsive-First:** Mobile, tablet, desktop, and large-screen layouts planned (consulting ChatGPT first per [Mandatory UI/UX Planning Rule](../references/ui-quality/ui-chatgpt-plan.md)); no horizontal overflow or clipping ([Responsive-First Planning](../references/ui-quality/responsive-first-planning.md)).
- [ ] **Design System & Copy:** Shared tokens/components reused; concise copy; no Lorem Ipsum; consistent language/localization ([Design System & Content](../references/ui-quality/design-system-and-content.md)).
- [ ] **Interactions & Toasts:** Loading/disabled states, duplicate-submit prevention, closeable dialogs, shared toast service without stack traces ([Interactions & Notifications](../references/ui-quality/interactions-and-notifications.md)).
- [ ] **Accessibility & Tests:** Keyboard/focus, labels, contrast, and semantic structure checked; responsive/interaction tests run where supported ([Accessibility & UI Testing](../references/ui-quality/accessibility-and-ui-testing.md)).
- [ ] **Quality Gate:** Failures, warnings, and `NOT TESTED` / `UNAVAILABLE` viewports or tools reported honestly ([Repeatable Quality Gate](../references/ui-quality/quality-gate.md)).
