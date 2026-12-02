# Framework Patterns, Accessibility, Observability & Testing

## 1. Framework Adaptation
- **Web (React/Next/Vue/Angular/Svelte):** `AbortController` in effects/queries, per-mutation pending state, `aria-busy` / `aria-live`.
- **Flutter:** Separate async state per widget/provider; avoid rebuilding entire screens on local actions.
- **Android (Kotlin):** `ViewModel` + `StateFlow` + `viewModelScope` coroutines with lifecycle-aware collection.
- **iOS (SwiftUI):** `async/await` with `Task` cancellation on `.disappear` and `@Observable`/`ObservableObject` per-action state.
- **Desktop & Games:** Input debounce, window-safe async state, server-authoritative multiplayer/reward validation.

## 2. Accessibility & Safe Observability
- **Accessibility:** Never communicate loading/errors by color alone; preserve keyboard focus and screen-reader announcements (`aria-live`, `aria-disabled`); respect `prefers-reduced-motion`.
- **Observability:** Track error rate, latency, timeout rate, duplicate-request rate, and correlation IDs—**never log passwords, OTPs, tokens, or payment secrets**.

## 3. Automated Reliability Test Matrix
Verify actual outcomes (not just disabled buttons) using Playwright, Cypress, Vitest/Jest, Flutter `integration_test`, Android instrumentation, or XCTest:
- **Buttons:** 1x, 2x, 5x, 10x rapid clicks, slow network, timeout, failure + retry, unmount mid-request, multi-session duplicate.
- **Loading:** 1 failed image, independent section loading, spinner stops on timeout, stale response ignored.
- **Auth & OTP:** 5 rapid wrong logins -> temp lockout -> expiry; expired/reused/old OTP, resend cooldown, direct API bypass.
- **Payments:** Repeated clicks, duplicate API/webhooks, timeout reconciliation.
