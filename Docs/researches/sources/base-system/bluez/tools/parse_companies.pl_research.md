# Research: `sources/base-system/bluez/tools/parse_companies.pl`

## Purpose
Perl helper script that extracts Bluetooth company identifiers from HTML and emits C `switch` case lines mapping numeric IDs to company names.

## Important Symbols / Config
- `%known_entities`: small HTML entity conversion table.
- `uri_decode`: custom entity resolver; dies on unknown entities except `amp`.
- Parsing logic:
  - Matches ID from `<td ... 0xNNNN`.
  - Uses next `<td>` as company name.
  - Trims whitespace, escapes quotes, skips ID `65535`.
  - Prints generated C snippet.

## Dependencies
- Perl runtime (`strict` enabled).
- Input expected from Bluetooth assigned numbers HTML export.

## Integration Role
- Code-generation helper for maintaining company ID lookup tables in C sources.

## Risks / Caveats
- Regex-based HTML parsing is fragile to markup format changes.
- Entity coverage is partial; unknown entities cause hard failure.
- Script assumes ordered `<td>` pattern and may misparse modernized page structures.

## Study Notes
- If source HTML format changes, move to a structured HTML parser instead of extending regex heuristics.
- Keep entity mapping synchronized with observed data artifacts.
