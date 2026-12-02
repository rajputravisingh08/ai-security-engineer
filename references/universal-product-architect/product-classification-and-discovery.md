# Product Classification & Intelligent Requirement Discovery

## 1. Product Classification
Identify the product category before choosing architecture:
- **Content / Publishing (e.g., News, Blog):** CMS, categories, authors, article pages, search, SEO, moderation.
- **E-Commerce:** Catalog, inventory, cart, checkout, payment verification, orders, delivery, returns/refunds.
- **Social Media:** Profiles, feeds, followers, media uploads, notifications, messaging, moderation.
- **Mobile Apps (Flutter / Kotlin / SwiftUI):** Offline-first sync, local storage, navigation, platform permissions.
- **Desktop Software:** Multi-window/resizing, local DB, file export/backup, OS packaging.
- **Games (2D/3D/Multiplayer):** Game loop, scenes, entities, physics, input, HUD, save system, matchmaking/anti-cheat.
- **SaaS / Booking / EdTech / Streaming:** Multi-tenancy, roles, billing/subscriptions, scheduling, media delivery.

## 2. Question-Minimization & Priority
- **Critical decisions (Ask first):** Auth method, monetization/business model, admin dashboard, offline-first sync, multi-tenancy.
- **Important decisions (Recommend default + allow override):** Tech stack, hosting, localization.
- **Optional / Implementation details:** Decide autonomously using industry defaults.
- **OTP Rule:** Never assume OTP is mandatory. Explain SMS/email OTP cost, delivery latency, and rate-limit trade-offs before asking.

## 3. Existing Project Rule
When asked to improve an existing project, inspect existing files, manifests, and conventions first; never blindly replace a working architecture.
