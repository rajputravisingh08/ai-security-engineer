# Example Blueprint: News Website

- **Classification:** Content & Publishing Web Platform (SSR/SEO-focused, e.g., Next.js + PostgreSQL).
- **Key Pages:** Homepage, Category Pages, Article Details, Search, Author Pages, Login/Register (optional), User Bookmarks/Profile, Admin CMS Dashboard.
- **Database:** `users`, `authors`, `categories`, `articles`, `bookmarks`, `comments` with slug/published_at indexes.
- **User Journey:**
```mermaid
flowchart TD
    V[Visitor] --> H[Homepage]
    H --> C[Category Page]
    C --> A[Article Details]
    H --> S[Search]
    A --> B[Bookmark / Share]
```
