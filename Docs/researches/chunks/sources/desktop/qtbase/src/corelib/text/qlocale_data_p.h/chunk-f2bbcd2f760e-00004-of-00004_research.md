## `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h` (CHUNK `f2bbcd2f760e-00004-of-00004`)

### Purpose
This chunk is the tail of a generated locale data header, defining compact lookup tables for script and territory metadata used by Qt locale/text internals.

### Important symbols and configuration
- `script_name_list`: NUL-separated script display names (e.g., `Cyrillic`, `Traditional Han`, `Hanifi Rohingya`).
- `script_name_index[]`: `quint16` offsets into `script_name_list`, keyed by script enum order (`// AnyScript`, `// Arabic`, etc.).
- `script_code_list`: concatenated 4-letter ISO 15924 script codes (`Arab`, `Cyrl`, `Hant`, `Rohg`, ...), aligned to the same script ordering.
- `territory_name_list`: NUL-separated territory names (countries, macro-regions, special regions like `European Union`, `world`).
- `territory_name_index[]`: `quint16` offsets into `territory_name_list`, keyed by territory enum order.
- `territory_code_list`: concatenated territory codes, mostly ISO 3166-1 alpha-2 plus numeric/macro codes (`150` Europe, `419` Latin America, `001` world).
- Boundary marker: `// GENERATED PART ENDS HERE`, then `QT_END_NAMESPACE`.

### Dependencies
- Relies on Qt core types/macros visible in this header context (`quint16`, `QT_END_NAMESPACE`).
- Implicitly coupled to enum ordering for scripts/territories used elsewhere in `QLocale` internals; comments show exact expected key names.
- Generated-data pipeline dependency: this file section is not intended for manual maintenance.

### Integration role
- Provides constant-time index-based mapping from internal script/territory IDs to:
  - user-facing names,
  - standardized short codes.
- Used by locale formatting/parsing and likely by APIs exposing script/territory names/codes.

### Risks
- High fragility if enum order and table order diverge (wrong names/codes returned silently).
- Offset corruption risk: each index must match exact byte position in NUL-separated blobs.
- Mixed legacy/alias naming (`Sourashtra` string with `// Saurashtra`, `Hanifi` comment vs `Rohg` Hanifi Rohingya) can cause confusion in audits.
- Manual edits are risky because this is generated data; regeneration should be authoritative.

### Study notes
- Treat this as a data-encoding layer, not business logic.
- When debugging locale mismatches, verify three-way alignment: enum value -> index table -> string/code blob.
- For changes, locate and modify the generator/input source rather than editing this generated block directly.
