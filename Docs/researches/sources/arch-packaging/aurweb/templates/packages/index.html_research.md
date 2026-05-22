# Research: `sources/arch-packaging/aurweb/templates/packages/index.html`

## Purpose
Main AUR package listing/search results page template. It handles three states:
- validation/search errors,
- zero results,
- non-empty result set with pagination, sort defaults, and bulk actions.

## Important Symbols And Config
- Template inheritance: `{% extends "partials/layout.html" %}` and `pageContent` block.
- Input/state variables:
  - `errors`, `success`: feedback message lists.
  - `packages_count`: controls empty vs results branch.
  - `PP`, `O`: page size and offset, used for `pages` and `page`.
  - Query/sort params: `SeB`, `SB`, `SO` with in-template defaults (`nd`, `p`, `d`).
  - `q`: query string persisted into form action via `urlencode`.
  - `packages_voted`, `packages_notified`: passed into results partial.
  - `request.user.is_authenticated()`: gates package action controls.
- Reused pager config:
  - `total = packages_count`
  - `singular = "%d package found."`
  - `plural = "%d packages found."`
  - `prefix = "/packages"`

## Dependencies
- Includes:
  - `partials/packages/search.html`
  - `partials/pager.html` (twice: above and below results)
  - `partials/packages/search_results.html`
  - `partials/packages/search_actions.html`
- Global filters/helpers expected:
  - `tr` translation filter
  - `urlencode` filter
  - `ceil` filter/math support

## Integration Role
Acts as the orchestration template for `/packages` listing UX. It delegates rendering of search form, table rows, pagination controls, and authenticated action controls to partials, while keeping request-state normalization (default sort/search parameters) in one place.

## Risks
- Business logic in template: sort/search default fallback logic (`SeB/SB/SO`) is easy to drift from backend defaults.
- Potential edge mismatch: `page = O / PP` assumes numeric and consistent offset/page-size semantics.
- Pager duplication (top and bottom) increases maintenance if pager arguments change.
- Action form posts to `/packages?{{ q | urlencode }}`; malformed query state can affect action routing if upstream validation is weak.

## Study Notes
- The in-template comment explicitly documents backend default behavior and why defaults are re-applied here for sort flipping.
- Auth-only actions are cleanly isolated, reducing accidental exposure in anonymous sessions.
- Good candidate for regression checks around query persistence and sort toggling across page transitions.
