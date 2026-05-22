# histsearch.c Research

## Purpose
Implements line-by-line history search primitives: anchored/unanchored, directional, optional wildcard (`fnmatch`) and case-folding behavior.

## Important Symbols / Config
- Exported delimiter control: `history_search_delimiter_chars`.
- Core engine: `history_search_internal(const char *, int listdir, int linedir, int flags)`.
- Public/private entry points:
  - `history_search`, `history_search_prefix`, `history_search_pos`
  - `_hs_history_search`, `_hs_history_patsearch`
- Flag semantics from `histlib.h`: `ANCHORED_SEARCH`, `PATTERN_SEARCH`, `CASEFOLD_SEARCH`.

## Dependencies
- Uses history state APIs (`history_list`, `history_offset`, etc.).
- Optional `fnmatch` integration when `HAVE_FNMATCH`.
- Multibyte/case-insensitive compare via `_rl_mb_strcaseeqn`.

## Integration Role
- Search backend for both direct History API calls and interactive Readline search modes.
- Provides both index-within-line and history-position outcomes.

## Risks
- Search loops are sensitive to index math for reverse scans and multibyte widths.
- Pattern-search fallback behavior differs when `fnmatch` is unavailable.

## Study Notes
- `_hs_history_patsearch` prepends/appends `*` heuristically for non-anchored matching.
- `history_search_pos` temporarily moves global history cursor, then restores it.
