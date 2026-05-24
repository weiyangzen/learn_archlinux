# Research: sources/desktop/xdg-desktop-portal/doc/website/_includes/header.html

Source group: `group-017749-30ca83c39559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal/doc/website/_includes/footer.html`

- **Purpose**: Shared site footer include for the docs website layout; renders copyright and a link to website source.
- **Important symbols/config**:
  - `{{ site.title }}`: pulls project/site name from Jekyll config.
  - `{{ site.sourceurl }}`: expected config key for source repository URL.
  - Hardcoded year range: `2023-2025`.
- **Dependencies**:
  - Jekyll/Liquid templating engine.
  - Site-wide config values (`_config.yml`-style keys).
  - CSS class `site-footer` for visual styling.
- **Integration role**:
  - Likely included in the main layout (`default`/shared template), so edits affect all pages.
- **Risks**:
  - Year range will go stale unless maintained.
  - Missing `site.sourceurl` yields empty or broken source link.
- **Study notes**:
  - Check where footer is included to confirm global impact.
  - Confirm whether year should be dynamic (`site.time`) vs fixed policy.

### `sources/desktop/xdg-desktop-portal/doc/website/_includes/head.html`

- **Purpose**: Central HTML `<head>` partial for metadata, SEO/social cards, icons, stylesheet, canonical/RSS links.
- **Important symbols/config**:
  - `{{ site.primary-color }}` for `theme-color`.
  - Title fallback logic: `page.title` else `site.title`.
  - Canonical URL composed from `page.url`, `site.baseurl`, `site.url`.
  - RSS path: `"/feed.xml"` with base/url prepends.
  - Social metadata uses `site.title`, `site.description`, and `/assets/card.png`.
- **Dependencies**:
  - Jekyll Liquid filters: `replace`, `prepend`.
  - Config keys: `site.url`, `site.baseurl`, `site.title`, `site.description`, `site.primary-color`.
  - Static assets: `style.css`, favicon set, manifest, mask icon, social card image.
- **Integration role**:
  - Core document metadata include; globally affects rendering, indexing, and social previews.
- **Risks**:
  - URL composition can break if `site.url`/`baseurl` are misconfigured (bad canonical/OG links).
  - Assumes all referenced assets exist at exact paths.
  - `twitter:title` uses site title only, not per-page title; weaker per-page sharing semantics.
  - `og:url` uses `site.url` (site root), not page-specific URL.
- **Study notes**:
  - Validate generated canonical and OG URLs in built output.
  - Compare metadata strategy with desired per-page SEO behavior.
  - Verify whether compatibility meta (`X-UA-Compatible`) is still needed.

### `sources/desktop/xdg-desktop-portal/doc/website/_includes/header.html`

- **Purpose**: Shared site header with logo/title linking to site root.
- **Important symbols/config**:
  - `{{ site.title }}` displays branding text.
  - `{{ "/" | prepend: site.baseurl }}` builds home link respecting subpath deploys.
  - Structural hooks: `site-header` class and `#logo` id.
- **Dependencies**:
  - Jekyll config key `site.title` and `site.baseurl`.
  - CSS targeting header/logo selectors.
- **Integration role**:
  - Global navigation anchor at top of pages; minimal but foundational layout include.
- **Risks**:
  - If `site.baseurl` is wrong, home link breaks in non-root deployments.
  - Header is intentionally sparse (no nav/search), which may limit discoverability in larger docs sets.
- **Study notes**:
  - Locate parent layout to see whether additional nav is injected elsewhere.
  - Confirm accessibility expectations (e.g., heading hierarchy across pages).

