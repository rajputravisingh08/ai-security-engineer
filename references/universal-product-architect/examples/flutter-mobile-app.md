# Example Blueprint: Offline-First Flutter App

- **Architecture:** Feature-first (`lib/app/`, `lib/core/`, `lib/features/<feature>/{data,domain,presentation}/`).
- **Local Storage & Sync:** Drift/SQLite or Isar for offline records + Repository sync queue with conflict resolution.
- **Testing:** Unit tests (repositories/viewmodels), widget tests, integration tests.
