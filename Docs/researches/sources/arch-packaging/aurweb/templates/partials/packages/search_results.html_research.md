# Research: `search_results.html`

## Purpose
Renders the main searchable/sortable package results table with optional selection checkboxes and authenticated-only voted/notify columns.

## Important Symbols / Config
- Computes `reverse_order` from `SO` for clickable sort toggling.
- Header links rebuild query using `q | extend_query(('O',0),('SB',...),('SO',...)) | urlencode`.
- Sort keys supported in headers: `n`, `v`, `p`, `w`, `o`, `m`, `l`.
- Row fields use flat package result objects (`pkg.*`) including `Voted`, `Notify`, `Maintainer`, `OutOfDateTS`.

## Dependencies
- Requires consistent query-state object `q` and variables `SB`, `SO`, `packages`.
- Routes: `/packages/<name>`, `/account/<maintainer>`.
- Uses helpers: `datetime_display`, `number_format`, `tr`.

## Integration Role
Central listing renderer for `/packages` search UX; pairs with `search.html` and `search_actions.html` for discover + bulk-manage flows.

## Risks
- Complex header logic duplicates sort-order branch patterns; easy to introduce inconsistencies during updates.
- Checkbox column appears only for authenticated users, so surrounding form handlers must tolerate shape changes.

## Study Notes
- Popularity column includes an inline explanatory tooltip with weighting factor `0.98`.
- Out-of-date state is visually surfaced in both version and last-updated cells.
