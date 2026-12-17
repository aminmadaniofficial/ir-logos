# Contributing to `ir-logos`

Thank you for helping grow `ir-logos`! Please follow these guidelines when adding or updating logos.

## 1. File Format & Quality
- **SVG only** (`.svg`). Do not upload raster images (PNG/JPG) or SVGs that wrap embedded `<image>` base64 rasters.
- Keep SVGs clean and optimized (you can run them through [SVGO](https://github.com/svg/svgo) or [SVGOMG](https://jakearchibald.github.io/svgomg/)).
- Ensure the `<svg>` root element has a proper `viewBox` attribute so it scales cleanly at any size.
- Remove unnecessary metadata, editor comments, and fixed `width`/`height` attributes when possible (or keep clean proportions).

## 2. File Naming & Placement
- Use **lowercase `kebab-case`** for all slugs and filenames (e.g., `zarinpal.svg`, `snapp-food.svg`, `arvancloud-icon.svg`).
- Place the file in the appropriate category under `logos/iran/<category>/` or `logos/global/<category>/`.
- Use standard variant suffixes when applicable:
  - `<slug>.svg` (default)
  - `<slug>-icon.svg`
  - `<slug>-wordmark.svg`
  - `<slug>-dark.svg`
  - `<slug>-light.svg`

## 3. Update `data/logos.json`
Add an entry for the service in `data/logos.json` following `data/schema.json`:

```json
{
  "slug": "example-service",
  "name": "Example Service",
  "faName": "سرویس نمونه",
  "region": "iran",
  "category": "tech-cloud",
  "url": "https://example.ir",
  "colors": ["#00A693"],
  "variants": {
    "default": "logos/iran/tech-cloud/example-service.svg"
  }
}
```

## 4. Validate Locally
Run the validation script before opening a Pull Request:

```bash
python3 scripts/validate.py
```
