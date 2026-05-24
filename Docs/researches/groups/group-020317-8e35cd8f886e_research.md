## `sources/gaming/wine/nls/c_28594.nls`
- **Purpose:** Binary NLS code-page table for code page `28594` (ISO-8859-4 / Latin-4, inferred from filename and mapping shape), used to convert single-byte text to/from Unicode.
- **Important symbols/configuration:** File starts with a compact binary header, then 256-byte-class mapping data and wide-char tables; visible ASCII identity mapping (`0x20-0x7E`) plus extended Latin entries and many fallback/undefined slots shown as `?`.
- **Dependencies:** Consumed by Wine’s NLS/locale conversion path (e.g., code-page lookup, multibyte<->wide APIs); depends on loader expecting exact `.nls` binary layout.
- **Integration role:** Enables legacy apps/games that use CP28594 text (Baltic/Nordic Latin) to render and parse characters correctly under Wine.
- **Risks:** Any byte-level corruption shifts table offsets and causes widespread mojibake; undefined-byte handling (`?`) can cause lossy round-trips; case/collation behavior is tightly coupled to embedded tables.
- **Study notes:** Treat as data, not editable text. Validate by round-trip tests for key Baltic characters and by comparing conversions against `iconv` CP28594 expectations.

## `sources/gaming/wine/nls/c_28595.nls`
- **Purpose:** Binary NLS table for code page `28595` (ISO-8859-5 Cyrillic, strongly indicated by `U+04xx` block entries visible in dump).
- **Important symbols/configuration:** Same structured `.nls` layout pattern: header + byte->Unicode map + reverse/case-related tables; ASCII passthrough present, extended range maps into Cyrillic code points.
- **Dependencies:** Loaded by Wine’s internationalization layer when a process requests CP28595; interoperates with APIs performing case transforms and text comparison.
- **Integration role:** Critical for Cyrillic text correctness in legacy software using ISO-8859-5 rather than Unicode.
- **Risks:** Wrong Cyrillic mappings break UI/dialog text and file/name parsing; fallback `?` entries can silently destroy non-representable characters during reverse conversion.
- **Study notes:** Verify specific Cyrillic letters (including edge characters beyond basic А-Я/а-я) and ensure round-trip consistency for all defined byte values.

## `sources/gaming/wine/nls/c_28596.nls`
- **Purpose:** Binary NLS table for code page `28596` (ISO-8859-6 Arabic, inferred from filename and visible `U+06xx` Arabic-range mappings).
- **Important symbols/configuration:** Standard Wine `.nls` binary pattern with ASCII identity plus Arabic-script mappings in upper byte range; numerous undefined/reserved positions remain mapped to fallback markers.
- **Dependencies:** Used by Wine code-page conversion routines; correctness depends on exact table offsets and expected header metadata.
- **Integration role:** Supports non-Unicode Arabic text paths in older applications, especially import/export and UI strings encoded in ISO-8859-6.
- **Risks:** Arabic in ISO-8859-6 is limited (no shaping in code page itself), so rendering correctness also depends on higher text stack; undefined-byte and fallback behavior can cause irreversible data loss.
- **Study notes:** Separate concerns when debugging: encoding map correctness vs. Arabic shaping/rendering. Test byte<->Unicode conversions first, then UI rendering behavior.
