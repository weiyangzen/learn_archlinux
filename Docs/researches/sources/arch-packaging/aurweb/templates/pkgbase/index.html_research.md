# Research: sources/arch-packaging/aurweb/templates/pkgbase/index.html

## Purpose
Composes the main package-base detail page by stitching together reusable partials for search, actions, metadata, details, and comments.

## Important Symbols / Config
- Includes:
  - `partials/packages/search.html`
  - `partials/packages/actions.html`
  - `partials/packages/details.html`
  - `partials/packages/pkgbase_metadata.html`
  - `partials/packages/comments.html`
- Sets local context variables:
  - `result = pkgbase`
  - `pkgname = result.Name`
  - `pkgbase_id = result.ID`
- Loads front-end script: `/static/js/comment-edit.js`.

## Dependencies
- Extends `partials/layout.html`.
- Strongly depends on conventions expected by included partial templates.
- Depends on JS behavior for in-place comment editing.

## Integration Role
Central aggregation entry point for pkgbase viewing experience; most functional behavior is delegated to partials and shared scripts.

## Risks
- Tight coupling to partial context names (`result`, `pkgname`, `pkgbase_id`) can break if upstream partial contracts change.
- Script load is unconditional; failures could degrade comment interaction.

## Study Notes
Short but structurally important. It is essentially a composition template defining page architecture rather than business logic.
