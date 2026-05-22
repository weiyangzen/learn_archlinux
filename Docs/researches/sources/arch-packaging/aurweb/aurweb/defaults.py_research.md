# Research: `sources/arch-packaging/aurweb/aurweb/defaults.py`

## Purpose
Defines centralized default constants for pagination and RPC search behavior.

## Important Symbols / Config
- `O = 0`: default offset.
- `PP = 50`: default per-page.
- `COMMENTS_PER_PAGE = 10`.
- `PP_WHITELIST = {50, 100, 250}`.
- `RPC_SEARCH_BY = "name-desc"`.
- `fallback_pp(per_page)`: enforces `PP_WHITELIST` with fallback to `PP`.

## Dependencies
None.

## Integration Role
Shared baseline values used by utilities/filters/routes that process list paging and RPC defaults.

## Risks
- Constant changes can silently alter UX and API behavior globally.
- Whitelist may reject legitimate high-volume admin use cases unless explicitly expanded.

## Study Notes
Cross-check with frontend paginator and API docs to keep behavior and documentation aligned.
