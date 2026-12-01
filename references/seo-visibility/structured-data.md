# Structured Data

## Sources
- Google Search Central — Structured Data Policies (`https://developers.google.com/search/docs/appearance/structured-data/sd-policies`) — Accessed: `2026-12-02` (live fetch: `NOT VERIFIED` in offline session)

## Rules & Verification
- **Syntax != Eligibility != Appearance:** Valid JSON-LD syntax does not guarantee rich-result eligibility or actual search display.
- **Truthfulness:** Structured data must match visible, verified page content. Never fabricate reviews, ratings, prices, or organization facts.
- **Static Checks:** `scripts/seo_audit.py` checks JSON-LD syntax validity where present; live rich-result eligibility is `NOT TESTED`.
