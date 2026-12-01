# 03 — Firebase Security

Load this domain when the detected stack uses Firebase (`firebase.json`, `firestore.rules`, `database.rules.json`, `storage.rules`, or Firebase SDKs).

## Implemented Categories
- [Firestore, Realtime Database & Storage Rules](firestore-and-rtdb-rules.md) — Load when reviewing Firebase Security Rules, default-deny, ownership, schema validation, or custom claims.
- [Firebase Authentication, Cloud Functions, Hosting & Indexes](firebase-auth-and-functions.md) — Load when reviewing `onCall`/`onRequest` Cloud Functions, custom claims, Hosting headers/rewrites, or `firestore.indexes.json`.
- [Firebase App Check, Abuse & Cost Controls](firebase-app-check-and-cost.md) — Load when reviewing App Check enforcement, unbounded queries, `onSnapshot` listener cleanup, pagination, bandwidth, or read/write cost controls.
