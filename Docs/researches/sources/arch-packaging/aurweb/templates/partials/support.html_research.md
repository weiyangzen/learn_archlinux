# Research: `sources/arch-packaging/aurweb/templates/partials/support.html`

## Purpose
Provides static support/help content for AUR users: request types, submission guidance, discussion channels, and bug-report routing.

## Important Symbols And Config
- Main sections:
- `Package Requests`
- `Submitting Packages`
- `Discussion`
- `Bug Reporting`
- Uses translated long-form strings with formatted HTML insertion (`format(... ) | safe`).
- Conditional SSH key fingerprint display via `ssh_fingerprints` mapping iteration.
- External links include Arch mailing lists, ArchWiki, and aurweb GitLab issues.

## Dependencies
- Translation catalog coverage for long instructional strings.
- Optional `ssh_fingerprints` context from backend configuration/runtime.

## Integration Role
In-product policy and process documentation, reducing ambiguity for user actions and directing communication to correct channels.

## Risks
- Heavy use of `safe` with HTML-inserted translated strings depends on trusted translation content.
- Static guidance can drift from operational policy if mailing list URLs/workflows change.
- Minor HTML structure issues (e.g., unclosed/loosely nested `<p>` in places) can affect strict rendering/accessibility tools.

## Study Notes
- Clear separation between AUR web bugs and package-quality issues is explicitly emphasized.
- SSH fingerprint publication supports secure Git-over-SSH verification for submitters.
