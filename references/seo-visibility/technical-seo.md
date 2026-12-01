# Technical SEO & Crawlability

## Static Checks Implemented in `scripts/seo_audit.py`

- **Static HTML metadata (`.html`, `.htm`)**: checks for non-empty `<title>`, `<meta name="description">`, `<link rel="canonical">`, `<html lang="...">`, `<h1>` heading, and `<img>` `alt` attributes.
- **Structured data (`application/ld+json`)**: validates JSON syntax inside detected JSON-LD `<script>` blocks.
- **`robots.txt`**: checks for `User-agent:` directives when present. `robots.txt` is crawler guidance only and is never treated as access control.
- **`sitemap.xml`**: validates XML well-formedness and root element (`<urlset>` or `<sitemapindex>`) when present, without fetching `<loc>` URLs.

## Checks Marked `NOT TESTED` / `Unknown / Not verified`

- **Dynamic framework templates (`.tsx`, `.jsx`, `.vue`, `.svelte`)**: reported as `NOT TESTED` (`dynamic_page_metadata`) because rendered DOM metadata requires runtime inspection.
- **Live indexing status**: always reported as `Unknown / Not verified` offline; requires Google Search Console or live HTTP verification.
