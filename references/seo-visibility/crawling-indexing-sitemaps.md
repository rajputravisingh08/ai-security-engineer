# Crawling, Indexing, Sitemaps & Webmaster Evidence

## Sources
- Google Search Central — Crawling & Indexing (`https://developers.google.com/search/docs/crawling-indexing/`) — Accessed: `2026-12-02` (live fetch: `NOT VERIFIED` in offline session)

## Core Distinctions
- **Discovery != Crawling != Indexing != Ranking:** A sitemap or URL submission does **not** prove a URL is indexed or will rank.
- **`robots.txt` Is Not Access Control:** Never rely on `robots.txt` to protect private, admin, or user-specific routes; enforce authentication and authorization (Domains 05–06).
- **Honest Status Vocabulary:** `Discovered`, `Crawled`, `Indexed`, `Excluded`, `Not indexed`, `Unknown / Not verified`. Static local audits **must** report `Unknown / Not verified` unless authorized Search Console/webmaster evidence is supplied.
