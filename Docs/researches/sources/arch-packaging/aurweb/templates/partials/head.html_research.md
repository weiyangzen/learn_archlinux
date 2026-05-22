# Research: `sources/arch-packaging/aurweb/templates/partials/head.html`

## Purpose
Defines shared `<head>` section for aurweb pages: metadata include, CSS, favicon, RSS/opensearch links, JS, and dynamic title.

## Important Symbols And Config
- Includes `partials/meta.html`.
- CSS assets:
- `/static/css/archweb.css`
- `/static/css/aurweb.css`
- Resource links:
- `/static/images/favicon.ico`
- `/rss` (RSS feed)
- `/static/opensearch.xml`
- Script asset: `/static/js/typeahead.js`.
- Title template: `AUR ({{ language }}) - {{ title | tr }}`.

## Dependencies
- Context variables: `language`, `title`.
- Static asset pipeline must serve referenced files.

## Integration Role
Centralized document head policy, ensuring consistent branding, search integration, and core client behavior across pages.

## Risks
- Hardcoded asset paths assume static URL layout; CDN/path changes require coordinated edits.
- Global inclusion of `typeahead.js` on all pages may add unnecessary payload where unused.

## Study Notes
- Uses explicit language marker in `<title>`, aligning with multilingual UI behavior.
