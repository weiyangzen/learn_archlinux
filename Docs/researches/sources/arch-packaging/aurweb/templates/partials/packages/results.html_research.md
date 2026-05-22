# Research: `results.html`

## Purpose
Renders a simpler package list result table (name/version/votes/popularity/description/maintainer), with optional voted/notify columns for authenticated users.

## Important Symbols / Config
- Optional table id via `table_id`.
- Uses `packages` entries with nested `PackageBase` stats and maintainer.
- Auth-only indicators use membership checks in `votes` and `notified` sets keyed by `PackageBase.ID`.
- Flagging style applies to version cell when `pkg.PackageBase.OutOfDateTS` exists.

## Dependencies
- Account route `/account/<username>`, package route `/packages/<name>`.
- Helpers: `number_format`, `tr`.

## Integration Role
Reusable result renderer for package collections where sortable header links and bulk actions are not required.

## Risks
- Assumes `votes`/`notified` collections are always present for authenticated renders.
- “Yes”/blank signaling may be ambiguous for accessibility compared to explicit false values.

## Study Notes
- Distinct from `search_results.html`: this is lighter and non-interactive at header level.
