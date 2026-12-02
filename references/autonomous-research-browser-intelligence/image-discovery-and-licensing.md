# Image Discovery, Licensing & Asset Strategy

## Image Usage & Licensing Engine

Distinguish clearly between **inspiration**, **preview**, **URL**, **downloading**, **embedding**, and **commercial reuse**:
- **Pinterest, Instagram, Facebook, Google Images**: Treat as **discovery and inspiration only**. Never automatically download or hotlink images from social platforms.
- **For every selected asset**, verify: original source, license, commercial use permission, attribution requirements, modification rights, and hotlinking rules.
- **Never invent license information**. If uncertain, mark `"production_suitable": false` and `"license": "UNVERIFIED"` in the asset manifest.

## Project Mode Asset Strategies

### Demo / Educational Mode
- Prioritize fast integration with suitable licensed stock imagery (Unsplash, Pexels, Pixabay, Wikimedia Commons, Openverse) or locally stored sample assets.
- Match image subject to actual content (e.g., men's shirts/watches for men's fashion, food/interiors for restaurants).
- Avoid unnecessary paid services or dozens of generated images when a few relevant assets suffice.

### Production Mode
- Require verified commercial licenses, reliable CDN/object storage delivery, optimized formats (WebP/AVIF), meaningful `alt` text, and required attribution.
- For **Unsplash API** (`https://unsplash.com/documentation`): keep API keys in environment variables/backend config (never hardcoded in frontend), respect rate limits, and follow direct CDN hotlinking and attribution rules.

## Asset Manifest & Quality Checks

Maintain `assets/asset-manifest.json` using [Asset Manifest Template](../../templates/asset-manifest-template.json).

After integrating assets, verify:
- Image loading, dimensions, responsive mobile rendering, and `alt` text
- Broken URLs (replace failing URLs without blocking the page)
- Attribution and license status
