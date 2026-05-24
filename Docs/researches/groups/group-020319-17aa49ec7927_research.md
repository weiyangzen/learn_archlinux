## `sources/gaming/wine/nls/c_28603.nls`
- **Purpose:** Binary NLS codepage table for code page **28603** (Windows mapping name commonly `iso-8859-13`, Baltic/Estonian-focused Latin set). Used for byte↔Unicode conversion and locale-sensitive text ops in non-Unicode code paths.
- **Important symbols/configuration:** Data-only file (no source symbols). Filename is the key config (`c_<codepage>.nls`). The dump shows classic NLS table patterns: ASCII passthrough region, extended-byte mapping region, case-fold/case-map pairs (`Aa`, `Ee`, etc.), and large fallback/unmapped areas (`?` placeholders in extracted view).
- **Dependencies:** Consumed by Wine’s NLS/locale runtime (code page conversion, casing, comparison). Indirectly exercised by Win32 APIs like `MultiByteToWideChar`, `WideCharToMultiByte`, and `LCMapString*` behavior on that codepage.
- **Integration role:** Compatibility asset for legacy apps/games that store or render text in CP28603 instead of Unicode.
- **Risks:** Silent mojibake if table is wrong/corrupt; replacement-character fallback can hide data loss; behavior differences vs native Windows tables can break save-file names, config parsing, chat/UI text.
- **Study notes:** Treat as generated canonical data; best verification is round-trip conversion and case-mapping tests against Windows for representative Baltic characters.

## `sources/gaming/wine/nls/c_28605.nls`
- **Purpose:** Binary NLS codepage table for code page **28605** (commonly `iso-8859-15`, Latin-9).
- **Important symbols/configuration:** Data-only `.nls` payload keyed entirely by filename/codepage ID. Structure appears analogous to other single-byte NLS tables: direct mapping blocks, case tables, and fallback regions.
- **Dependencies:** Same Wine locale/NLS conversion stack as other `c_*.nls` tables; used when process/thread/system ANSI/OEM codepage logic selects 28605.
- **Integration role:** Enables accurate handling of legacy Western European byte text (including Latin-9-specific characters) in old game binaries, launchers, installers, and config tooling.
- **Risks:** Mismatch against Windows codepage behavior can cause subtle regressions (sorting/casing differences, failed string compares, mis-decoded filenames).
- **Study notes:** Validate with targeted fixtures for Latin-9-only characters and API-level parity checks (decode, encode, upper/lower, compare).

## `sources/gaming/wine/nls/c_437.nls`
- **Purpose:** Binary NLS table for **CP437** (OEM US / DOS Latin US), a high-impact legacy game codepage.
- **Important symbols/configuration:** No functions; pure lookup data. Dump shows strong CP437 signatures: ASCII core plus extended glyph mappings, including line-drawing/pseudographics and legacy symbol ranges, alongside case/transform tables.
- **Dependencies:** Used by Wine’s ANSI/OEM text conversion paths and locale functions; particularly relevant to console-era game assets and DOS/Win9x-era text formats.
- **Integration role:** Critical for preserving original rendering/semantics of old game text UIs, boxed layouts, and data files authored in OEM 437 bytes.
- **Risks:** Wrong mappings can visibly break UI art (box drawing), damage parser expectations, or alter byte-level protocol/file interoperability.
- **Study notes:** Prioritize regression tests that include CP437 pseudographics, accented letters, and round-trip byte stability; compare behavior with native Windows OEM conversion outputs.
