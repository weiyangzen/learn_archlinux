### `sources/gaming/wine/nls/c_1252.nls` (Windows-1252, Western Latin)
- **Purpose**: Binary NLS lookup tables for code page 1252 (single-byte ANSI Western European charset), used for byte↔Unicode conversion and locale/text behaviors.
- **Important symbols/config**: No source symbols (data-only file). The key selector is the filename/code page ID `1252`; table payload includes visible ASCII identity regions plus extended-byte mappings.
- **Dependencies**: Loaded by Wine’s NLS/codepage runtime components that resolve `.nls` assets by code page number.
- **Integration role**: Supports Windows-compatible text APIs in Wine (notably codepage conversion paths, and likely case/collation/classification behaviors tied to NLS tables).
- **Risks**: Any table corruption or divergence from Windows reference behavior can cause mojibake, conversion mismatches, sort/case inconsistencies, and app-specific parsing bugs.
- **Study notes**: Treat as authoritative binary data, not editable text. Validation should be done via conversion tests (round-trip byte↔Unicode, edge bytes `0x80-0x9F`, punctuation/smart quotes, locale-sensitive casing).

### `sources/gaming/wine/nls/c_1253.nls` (Windows-1253, Greek)
- **Purpose**: Binary NLS tables for code page 1253 (Greek single-byte charset).
- **Important symbols/config**: No named code symbols; behavior is encoded entirely in table bytes. Filename `c_1253.nls` is the primary binding/config key.
- **Dependencies**: Same Wine NLS loader path as other codepage files; invoked when apps request CP1253 conversions/locale behavior.
- **Integration role**: Enables compatibility for Greek text in Windows APIs under Wine, including conversions and related text normalization/case handling.
- **Risks**: Incorrect Greek extended-byte mappings can silently break UI text, file/content parsing, and comparisons in localized software/games.
- **Study notes**: Prioritize tests for Greek alphabet bytes, tonos/diacritics handling, and byte values that differ sharply from CP1252/CP1254 to catch accidental table cross-contamination.

### `sources/gaming/wine/nls/c_1254.nls` (Windows-1254, Turkish Latin)
- **Purpose**: Binary NLS tables for code page 1254 (Turkish Latin single-byte charset).
- **Important symbols/config**: Data-only asset; primary configuration is codepage number `1254` from filename. Contains ASCII identity region plus Turkish-specific extended mappings.
- **Dependencies**: Consumed by Wine NLS internals when CP1254 is requested by application/API.
- **Integration role**: Critical for Turkish text compatibility, especially conversion and casing semantics expected by Windows software.
- **Risks**: Turkish-specific case behavior (`I/İ` and `ı/i`) is historically error-prone; incorrect tables can produce subtle correctness bugs in search, compare, and UI rendering.
- **Study notes**: Add focused tests around Turkish casing edge cases and CP1254-only characters; compare behavior against Windows outputs for `MultiByteToWideChar`/`WideCharToMultiByte` scenarios.
