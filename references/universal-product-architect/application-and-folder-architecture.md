# Application & Folder Architecture Patterns

Never force one generic folder structure onto every language or platform.

## 1. Platform Patterns
- **Web (React / Next.js / Vue / Svelte / Node / Python / PHP):** Choose static, SSR, SPA, PWA, modular monolith, or microservices based on actual scale. Group by `features/` (`components/`, `pages/`, `hooks/`, `services/`, `types/`, `tests/`) + shared `components/ui/`.
- **Flutter (Feature-First):** `lib/app/`, `lib/core/`, `lib/features/<feature>/{data,domain,presentation}/`, `test/`, `integration_test/` (per official Flutter architecture guidance).
- **Android (Kotlin):** Jetpack Compose or Views, MVVM + Clean Architecture, Repository pattern, Hilt/DI, Room/DataStore, Retrofit, WorkManager.
- **iOS (Swift / SwiftUI):** Modular MVVM, SwiftData/CoreData, URLSession/async-await, Keychain, accessibility.
- **Desktop (Electron / Tauri / .NET WPF/WinUI / Qt / JavaFX):** Separate UI shell from local DB/file-system services and OS packaging.
- **Games (Unity / Unreal / Godot):** Separate `scenes/`, `entities/`, `controllers/`, `systems/` (physics, audio, save, networking/matchmaking), `ui/`, and `assets/`.
- **APIs & Backends:** REST, GraphQL, WebSockets, gRPC, serverless, or event-driven queues—justified by latency and concurrency needs.

## 2. Monorepo Trade-Offs
Use `apps/` + `packages/` only when multiple platforms share types/UI; explain build/CI complexity trade-offs before recommending.
