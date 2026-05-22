# Research: `sources/arch-packaging/aurweb/templates/partials/body.html`

## Purpose
Provides the core body container and composition slots: language switcher, app navbar, page content block, and footer.

## Important Symbols And Config
- Includes:
- `partials/set_lang.html`
- `partials/archdev-navbar.html`
- `partials/footer.html`
- Defines `{% block pageContent %}` for page-specific content injection.

## Dependencies
- Used by templates that extend/inherit this body skeleton.
- Requires include targets to remain available and context-compatible.

## Integration Role
Acts as the shared layout spine for content pages, ensuring consistent global controls and footer placement.

## Risks
- Any include breakage affects all pages extending this body.
- Placement of language selector before content may affect UX expectations for pages that need alternate ordering.

## Study Notes
- Minimal wrapper means most structural semantics are delegated to parent `layout.html` and child templates.
