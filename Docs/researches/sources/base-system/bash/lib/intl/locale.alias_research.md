# Research: sources/base-system/bash/lib/intl/locale.alias

## Purpose
Static locale alias database mapping colloquial/legacy locale names to concrete locale identifiers.

## Important Symbols / Config
- File format: two-column alias mapping (case-insensitive interpretation).
- Example mappings: `french -> fr_FR.ISO-8859-1`, `ja_JP -> ja_JP.eucJP`.
- Contains Latin-1 encoded names (e.g., accented spellings).

## Dependencies
- Parsed by `localealias.c` (`read_alias_file`) via `LOCALE_ALIAS_PATH` search.

## Integration Role
Provides user-facing compatibility aliases when resolving locale names for gettext behavior.

## Risks
- Explicitly documented as incomplete; stale entries can misroute locales.
- Legacy encodings dominate entries; modern UTF-8 defaults are underrepresented.

## Study Notes
- This is data, not code; correctness depends on upstream curation and deployment path ordering.
