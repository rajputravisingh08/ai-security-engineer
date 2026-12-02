# Platform Guidelines, Responsive Design & Accessibility

## 1. Platform-Native Conventions
- **Web:** Responsive grids, keyboard navigation, hover/focus states, adaptive tables/forms.
- **Android:** Material Design 3, system back behavior, touch targets, dynamic screen sizes.
- **iOS:** Apple Human Interface Guidelines (HIG), native navigation, safe areas, system controls, gestures.
- **Flutter / Desktop / Games:** Material/Cupertino adaptive themes; desktop window resizing, shortcuts, context menus; clear HUD hierarchy and accessible game controls.

## 2. Light/Dark Themes & WCAG 2.2
- Never reuse light-theme colors unchanged in dark mode without validating contrast.
- Support keyboard navigation, visible focus indicators, screen-reader labels, text scaling, `prefers-reduced-motion`, and responsive reflow without clipping.

## 3. Official Sources (`NOT VERIFIED` Offline)
- Apple HIG (`https://developer.apple.com/design/human-interface-guidelines/`), Material Design 3 (`https://m3.material.io/`), W3C WCAG 2.2 (`https://www.w3.org/TR/WCAG22/`), Nielsen Norman Group (`https://www.nngroup.com/articles/ten-usability-heuristics/`), Web.dev (`https://web.dev/`), MDN (`https://developer.mozilla.org/`), Flutter (`https://docs.flutter.dev/`). *(Known URLs; live versions `NOT VERIFIED (offline)`.)*
