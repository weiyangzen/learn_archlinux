# Research: sources/gaming/wine/tools/make_unicode

Source group: `group-020487-0c99882b6184`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/make_unicode`

- **Purpose**
  - Monolithic Perl build generator for Wine Unicode/NLS assets.
  - Downloads pinned upstream datasets (Unicode, CLDR, ISO639, tzdata, MS codepage/sort tables, ICU, Adobe glyph/AFM) and emits C sources, `.nls` binaries, resource files, and registry script entries used by multiple Wine DLLs.

- **Important symbols/configuration**
  - Version pins: `$UNIVERSION`, `$CLDRVERSION`, `$ISO639VERSION`, `$TZVERSION`, `$ICUVERSION`.
  - Integrity gate: `%data_files` with SHA-256; `download_data_files()` hard-fails on mismatch.
  - Core classification maps: `%ctype`, `%categories`, `%directions`, `%joining_types`, `%scripts`, plus large locale/calendar/geoid tables.
  - Global working tables: `@decomp_table`, `@category_table`, `@direction_table`, case maps, codepage maps, normalization maps, registry accumulator `%registry_keys`.
  - Compression/serialization primitives: `compress_array`, `dump_two_level_mapping`, `dump_three_level_mapping`, `dump_binary_case_table`.

- **Dependencies**
  - Perl modules: `XML::LibXML`, `Digest::SHA`, `Encode`, `Time::Local`.
  - External tools: `wget`, `unzip`, `tar`, `cmp`, ICU build toolchain (`runConfigureICU`, `make`).
  - Network access to Unicode/CLDR/IANA/GitHub/Microsoft/CTAN/SIL sources.

- **Integration role**
  - Generates files consumed by `gdi32/uniscribe`, `dwrite`, `wineps.drv`, `win32u`, `kernelbase`, and `nls/*`.
  - Writes locale, sort, normalization, codepage, bidi/shaping/linebreak/script/vertical tables and timezone resources.
  - Final main routine is an end-to-end pipeline; outputs are treated as generated artifacts (`save_file` only replaces on change).

- **Risks**
  - High coupling: one script owns many subsystems; small logic changes can regress unrelated runtime behavior.
  - Supply-chain/build fragility: many remote sources and required CLI tools; failures are fatal.
  - Reproducibility drift risk if upstream formats change despite pinned hashes/versions.
  - Performance/maintainability: very large in-memory arrays over full Unicode range and dense hand-maintained locale metadata.
  - Timezone/date rule heuristics and special cases (e.g., Samoa) are subtle and regression-prone.

- **Study notes**
  - Read in this order: `download_data_files` → `load_data` → `dump_*` generators → `main`.
  - Focus on table contracts (`dump_*_mapping`, binary layout functions) before touching parsing logic.
  - When debugging output regressions, diff generated targets first (especially `nls/*.nls`, `direction.c`, `locale.nls`, `kernelbase.rgs`) to localize the responsible generator path.

