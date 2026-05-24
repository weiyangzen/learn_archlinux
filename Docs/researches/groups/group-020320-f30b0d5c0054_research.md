## FILE: `sources/gaming/wine/nls/c_500.nls`

- **Purpose:** Binary NLS table for Windows code page `500` (inferred from filename), used by Wine’s charset conversion layer rather than executable code.
- **Important symbols/configuration:**
  - Fixed binary payload (`66082` bytes).
  - Header starts with little-endian fields (`0d 00 f4 01 01 00 ...`) followed by dense 16-bit mapping tables.
  - Visible table regions include ASCII-like punctuation/latin mappings and long repeated filler runs, consistent with packed lookup sections.
- **Dependencies:** Consumed by Wine NLS runtime (codepage lookup + multibyte/wide-char conversion paths); shipped via `sources/gaming/wine/nls/Makefile.in`.
- **Integration role:**
  - Listed in `nls/Makefile.in` `SOURCES`.
  - Installed as runtime data via `loader/wine.inf.in` NLS file list.
  - Indirectly supports APIs such as ACP/OEMCP conversion workflows (`MultiByteToWideChar` / `WideCharToMultiByte`) when CP 500 is selected.
- **Risks:**
  - Binary format is opaque; casual edits can silently corrupt offsets/tables.
  - Fallback/replacement characters in header imply behavior sensitivity for unmappable bytes.
  - No line-oriented diff ergonomics; regressions are hard to review without specialized validators.
- **Study notes:**
  - Treat as generated/source-of-truth data asset; modify only with format-aware tooling.
  - Validate by conversion round-trip tests for CP 500 edge bytes and undefined slots.

## FILE: `sources/gaming/wine/nls/c_708.nls`

- **Purpose:** Binary NLS table for code page `708` (inferred from filename), providing byte↔Unicode conversion data for Wine.
- **Important symbols/configuration:**
  - Size `66082` bytes.
  - Header signature differs from `c_500.nls` (`0d 00 c4 02 01 00 ...`), suggesting variant metadata/table layout.
  - Early table includes sequential `0x00..0x7f` mappings, then extended mapping blocks and large undefined/replacement zones (`?`-heavy dump).
- **Dependencies:** Same Wine NLS conversion subsystem; included in `nls/Makefile.in` and installed via `wine.inf.in`.
- **Integration role:**
  - Runtime-selected by code page ID 708.
  - Participates in locale/codepage behavior for apps using Windows text APIs under Wine.
- **Risks:**
  - Extended-range mappings and undefined slots can affect legacy app text fidelity.
  - Binary-only maintenance increases risk of accidental semantic drift between related Arabic/legacy codepages.
- **Study notes:**
  - Compare against neighboring CP files (`c_720.nls`, other regional pages) with byte-level and functional diff tests.
  - Prioritize verification on punctuation/diacritics and unmappable-byte fallback behavior.

## FILE: `sources/gaming/wine/nls/c_720.nls`

- **Purpose:** Binary NLS table for code page `720` (inferred), used by Wine for codepage conversions.
- **Important symbols/configuration:**
  - Size `66594` bytes (larger than many single-byte pages), indicating additional tables/metadata.
  - Header begins `0d 00 d0 02 01 00 ...` with an internal variant marker (`03 02` vs `03 01` seen elsewhere), suggesting a different table profile.
  - Contains duplicated-looking mapping segments and substantial extended blocks beyond simple 256-entry maps.
- **Dependencies:** Wine NLS loader/conversion logic; distribution hooks in `nls/Makefile.in` + `loader/wine.inf.in`.
- **Integration role:**
  - Installed as part of Wine’s NLS payload and loaded on demand for CP 720 conversion paths.
  - Influences behavior of ANSI/OEM text handling in applications requiring this codepage.
- **Risks:**
  - More complex internal structure raises corruption risk if edited manually.
  - Duplicate/paired table regions imply multiple direction maps (byte→wide and wide→byte-like); inconsistency between them can cause non-roundtripping conversions.
- **Study notes:**
  - Use format-aware parsers and API-level tests (`MultiByteToWideChar`/`WideCharToMultiByte`) to verify both directions.
  - When updating, validate install packaging plus runtime selection by forcing CP 720 in targeted test cases.
