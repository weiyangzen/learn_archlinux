# Research: sources/base-system/systemd/docs/_includes/footer.html

Source group: `group-008421-76dc04fe534f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/docs/_includes/footer.html`

- **Purpose**: Defines the shared site footer include for systemd docs pages.
- **Important symbols/configuration**:
  - `<footer class="site-footer">` establishes the styling hook.
  - Static copyright line: `&copy; systemd, 2026`.
  - Link to docs source tree: `https://github.com/systemd/systemd/tree/main/docs`.
- **Dependencies**:
  - CSS classes (e.g., `site-footer`) must be defined in site stylesheet (`style.css` referenced elsewhere).
  - Included by layout templates (not shown) via include mechanism.
- **Integration role**:
  - Provides consistent attribution and source-code discoverability across pages.
- **Risks / maintenance concerns**:
  - Hardcoded year (`2026`) will drift unless manually updated.
  - Hardcoded branch/path (`main/docs`) could stale if repo structure changes.
- **Study notes**:
  - Keep this include minimal and stable; it is a low-complexity global fragment with high visibility.

## `sources/base-system/systemd/docs/_includes/head.html`

- **Purpose**: Shared HTML `<head>` include for docs pages, handling metadata, title, canonical URL, stylesheet, and favicon.
- **Important symbols/configuration**:
  - Liquid templating:
    - Title fallback: `page.title` else `site.title`.
    - Canonical URL normalization: strips `index.html`, prepends `site.baseurl` + `site.url`.
    - Stylesheet path: `{{ "/style.css" | prepend: site.baseurl }}`.
  - Meta settings:
    - UTF-8 charset, IE compatibility, responsive viewport.
    - Theme color: `#201A26`.
  - Favicon path: absolute `/favicon.png`.
- **Dependencies**:
  - Jekyll/Liquid context variables: `page.title`, `page.url`, `site.title`, `site.baseurl`, `site.url`.
  - Static assets: `/style.css`, `/favicon.png`.
- **Integration role**:
  - Centralizes SEO, rendering, and branding defaults for all docs pages using this include.
- **Risks / maintenance concerns**:
  - Canonical URL correctness depends on proper `site.url`/`site.baseurl` config.
  - Absolute favicon path may break on non-root deployments if not mirrored at root.
  - `X-UA-Compatible` is largely legacy; may be retained for compatibility but has limited modern effect.
- **Study notes**:
  - This file is a primary configuration junction: site config + page front matter directly affect output URLs and titles.

## `sources/base-system/systemd/docs/_includes/header.html`

- **Purpose**: Shared page header include containing site logo and home navigation link.
- **Important symbols/configuration**:
  - Container classes: `site-header`, `wrapper`.
  - Home link: `href="{{ site.baseurl }}/"`.
  - Logo SVG uses sprite reference: `<use href="/assets/systemd-logo.svg#systemd-logo"/>`.
- **Dependencies**:
  - Jekyll variable `site.baseurl`.
  - Asset file and symbol id: `/assets/systemd-logo.svg#systemd-logo`.
  - CSS classes for layout/branding.
- **Integration role**:
  - Provides consistent top-of-page branding and root navigation in docs layouts.
- **Risks / maintenance concerns**:
  - Absolute SVG path (`/assets/...`) can misbehave in subpath hosting if root mapping is absent.
  - If SVG symbol id changes, logo silently fails.
- **Study notes**:
  - Header is intentionally lean; functional behavior is mostly delegated to asset availability and CSS.

