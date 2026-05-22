# Research: sources/arch-packaging/aurweb/templates/dashboard.html

## Purpose
Builds the authenticated user dashboard shown on the main page. It aggregates package-centric views: flagged packages, package requests, maintained packages, and co-maintained packages.

## Important Symbols / Config
- Context collections: `flagged_packages`, `package_requests`, `packages`, `comaintained`.
- Per-table auxiliary context: `*_voted`, `*_notified`, and `table_id` identifiers.
- Uses `request.user.Username` to build search links (`SeB=m` and `SeB=c`).
- Includes `typeahead-home.js` for homepage search behavior.

## Dependencies
- Partial includes:
- `partials/packages/results.html`
- `partials/packages/requests.html`
- `partials/support.html`
- JavaScript asset: `/static/js/typeahead-home.js`.

## Integration Role
Acts as a composition template: it does little direct rendering logic, instead wiring page sections to reusable package/request partials. This keeps listing presentation centralized while allowing dashboard-specific sectioning.

## Risks
- Repeated `id="intro"` on multiple `<div>` blocks creates duplicate IDs, which is invalid HTML and may break CSS/JS selectors.
- Assumes all paired datasets (`packages` with `packages_voted`, etc.) are synchronized; mismatches could render inconsistent row metadata.

## Study Notes
- Empty-state messages are consistent across sections (“No packages matched your search criteria.”), indicating shared UX language.
- Data-shaping is done via `{% with %}` blocks before includes, signaling that included partials depend on specific variable names.
