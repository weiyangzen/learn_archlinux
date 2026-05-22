# Research: `search.html`

## Purpose
Provides the full advanced package search criteria form, including search domain, query text, out-of-date filter, sorting, sort direction, and page size.

## Important Symbols / Config
- Form submits `GET /packages` and resets offset with hidden `O=0`.
- Key query params: `SeB`, `K`, `outdated`, `SB`, `SO`, `PP`.
- Defaulting logic inside template:
  - `SB` defaults to `'p'` (popularity)
  - `SO` defaults to `'d'` (descending)
- Secondary submit button sets `submit=Orphans` for orphan-focused search mode.

## Dependencies
- Translation filters and `trans` block.
- Backend must interpret option codes (`nd`, `n`, `b`, `N`, `B`, `k`, `m`, `c`, `M`, `s`) consistently.

## Integration Role
Primary search control panel for package listing pages; drives query and sort state used by results/pagination templates.

## Risks
- Presentation-level defaults in template can diverge from backend default query behavior.
- Option labels are translated, but numeric/text constraints (`maxlength=35`) are hard-coded.

## Study Notes
- Supports both maintainer and co-maintainer-centric discovery, reflecting AUR governance model.
- Simple GET form keeps URLs shareable/bookmarkable.
