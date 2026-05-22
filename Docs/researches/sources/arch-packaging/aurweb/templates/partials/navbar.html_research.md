# Research: `sources/arch-packaging/aurweb/templates/partials/navbar.html`

## Purpose
Renders the global Arch Linux network navbar shown above AUR-specific content.

## Important Symbols And Config
- Wrapper IDs/classes: `archnavbar`, `anb-aur`, `archnavbarlogo`, `archnavbarmenu`, `archnavbarlist`.
- Fixed outbound links to Arch ecosystem properties:
- Home, Packages, Forums, Wiki, GitLab, Security, Download.
- Local AUR link at `/`.
- Uses translated labels via `{% trans %}` for most items.

## Dependencies
- Styling conventions in shared Arch web CSS (`archweb.css`).
- External Arch URLs remaining valid.

## Integration Role
Connects AUR pages to broader Arch Linux web navigation and branding standards.

## Risks
- Hardcoded external domains/paths can stale over time.
- Mostly static template; any IA changes require manual edits rather than config-driven updates.

## Study Notes
- Distinct from `archdev-navbar.html`: this one is ecosystem/global; the other is AUR app navigation and session-aware.
