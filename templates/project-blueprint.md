# PROJECT ARCHITECTURE BLUEPRINT

### 1. Project Overview
`<What is being built and why?>`

### 2. Product Classification
`<Website / SaaS / Mobile App / Desktop Software / Game / API>`

### 3. Requirement Summary
- **Functional:** `<core capabilities>`
- **Non-Functional:** `<performance, availability, offline, localization>`

### 4. User Roles
`<Visitor, User, Moderator, Admin, Operator>`

### 5. Feature Breakdown
- **Core:** `<must-have>`
- **Secondary / Optional:** `<nice-to-have>`

### 6. Complete Page & Screen Architecture
`<Per-page spec using templates/page-specification-template.md>`

### 7. Authentication Architecture
`<Login, Register, Recovery, MFA/OTP (only if needed), server-enforced sessions>`

### 8. UI/UX Design Architecture
`<Design tokens, typography, spacing, components, light/dark mode>`

### 9. Responsive Architecture
`<Mobile, tablet, laptop, desktop/ultra-wide layouts & content-driven breakpoints>`

### 10. User Journey & Flowcharts
```mermaid
flowchart TD
    A[Visitor] --> B[Landing / Home]
    B --> C[Core Action]
```

### 11. Technology Stack
`<Recommended stack and rationale>`

### 12. Folder & File Architecture
`<Platform-specific tree + file responsibilities>`

### 13. Database Architecture
`<Entities, relationships, indexes, rules, backups>`

### 14. Backend & API Architecture
`<Endpoints, services, queues, rate limits>`

### 15. Security Architecture
`<Authz/BOLA checks, secret hygiene, AI Security Engineer handoff>`

### 16. Hosting & Infrastructure
`<Deployment, storage, CDN, monitoring>`

### 17. Cost Analysis
`<Best overall, lowest cost, scalable, high-control options with assumptions>`

### 18. Testing Strategy
`<Unit, integration, UI/responsive, security, E2E>`

### 19. Development Roadmap
`<Phased delivery plan>`

### 20. Assumptions & Pending Decisions
`<Only unresolved critical/important decisions>`

### 21. Production Readiness Assessment
`<Planned vs. verified vs. incomplete>`

### 22. Final Approval
*"Would you like me to turn this blueprint into a complete production-level project and start implementation?"*
