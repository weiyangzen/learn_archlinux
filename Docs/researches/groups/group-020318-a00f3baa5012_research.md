## FILE: `sources/gaming/wine/nls/c_28597.nls`
- **Purpose:** Binary NLS table for Windows code page **28597** (ISO-8859-7, Greek). Used for single-byte ↔ Unicode conversion and locale-sensitive character behavior.
- **Important symbols/configuration:** Filename-encoded code page ID (`28597`) is the key identifier. The blob visibly contains ASCII ranges, extended-byte mapping regions, and case/character-class style tables (seen as repeated Latin fold patterns like `Aa`, `Cc`, etc.).
- **Dependencies:** Consumed by Wine’s NLS/codepage conversion layer (the runtime path behind Win32 charset APIs). Not standalone executable logic.
- **Integration role:** Provides data backing for conversion APIs and text handling when apps request CP 28597; helps emulate Windows behavior for Greek legacy encodings.
- **Risks:** Any byte-level corruption shifts mappings silently, causing mojibake, wrong case folding, or inconsistent behavior across apps. Binary format is opaque in plain-text diff/review.
- **Study notes:** Verify against authoritative CP28597 mappings and round-trip tests (`byte -> Unicode -> byte`). Inspect with hex tooling and compare with sibling `c_*.nls` files to confirm structural offsets before edits.

## FILE: `sources/gaming/wine/nls/c_28598.nls`
- **Purpose:** Binary NLS table for code page **28598** (ISO-8859-8, Hebrew).
- **Important symbols/configuration:** Primary configuration is the code page ID in filename. Content pattern matches NLS data layout: header-like prefix, direct byte mapping blocks, and fold/classification-style segments.
- **Dependencies:** Same Wine NLS infrastructure as other `c_*.nls` assets; used by charset conversion and related text APIs.
- **Integration role:** Enables Windows-compatible handling of Hebrew single-byte text in Wine, including conversion and character semantics expected by legacy applications.
- **Risks:** Hebrew directional/text edge cases are sensitive; incorrect mapping bytes can break rendering/search/case operations and produce hard-to-debug cross-app inconsistencies.
- **Study notes:** Prioritize validation of non-ASCII byte range and fallback/replacement behavior. Compare with known CP28598 mapping tables and run conversion regression samples containing Hebrew punctuation/letters.

## FILE: `sources/gaming/wine/nls/c_28599.nls`
- **Purpose:** Binary NLS table for code page **28599** (ISO-8859-9, Turkish).
- **Important symbols/configuration:** Code page identifier (`28599`) plus embedded mapping/folding tables; visible fold patterns suggest precomputed upper/lower behavior data alongside byte-to-Unicode mappings.
- **Dependencies:** Loaded by Wine’s locale/codepage conversion path shared with other NLS files.
- **Integration role:** Supplies legacy Turkish encoding behavior for Win32 compatibility, especially for apps not using Unicode natively.
- **Risks:** Turkish case rules (`I/ı/İ/i`) are historically error-prone; incorrect table bytes can cause search/sort/case bugs and data round-trip loss.
- **Study notes:** Add targeted tests for Turkish-specific characters and case transforms, not just generic ASCII/Latin checks. Treat edits as binary-data changes requiring fixture-based verification rather than visual review.
