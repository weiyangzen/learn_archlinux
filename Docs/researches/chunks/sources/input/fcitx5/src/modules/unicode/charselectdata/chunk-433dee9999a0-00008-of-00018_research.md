## CHUNK Research Notes — `sources/input/fcitx5/src/modules/unicode/charselectdata` (`chunk-433dee9999a0-00008-of-00018`)

### Purpose
This chunk is clearly **data, not executable code**: a large serialized table for Unicode character/emoji selection metadata (names, aliases, usage notes, and search annotations) used by Fcitx5’s Unicode module.

### Important Symbols / Configuration Seen
- Many human-readable annotation strings, often NUL-separated, including:
  - Emoji/symbol keywords (`"public domain"`, `"video on demand"`, `"clock"`, `"wizard"`, `"mermaid"`, etc.).
  - Standards-specific notes (`"ARIB STD B24"`, `"ARIB STD B62"`).
  - Scripted glyph hints like `<square> XXXX`, `<super> XXXX`, and explicit codepoint sequences (`3014 672C 3015`, etc.).
- Region/language usage hints (`"used in Canada"`, `"used primarily in Spanish and Portuguese speaking communities"`).
- Unicode lifecycle note appears: `"This character is deprecated, and its use is strongly discouraged."`
- After string-heavy area, there is a very large **binary index/mapping region** (dense non-printable bytes and numeric-looking records), likely offset/id tables into the string pool.

### Dependencies (Inferred from Content Only)
- Depends on upstream Unicode/emoji annotation ecosystems (Unicode data + CLDR-style naming conventions, plus ARIB/broadcast symbol vocab).
- Depends on a fixed on-disk binary/text layout expected by the Unicode module parser.

### Integration Role
- Serves as a backing dataset for:
  - Character search by name/keyword/alias.
  - Displaying richer labels/usage hints in Unicode char picker.
  - Handling specialized symbol families (broadcast, zodiac, alchemical, CJK extension references, etc.).

### Risks
- **Format fragility**: if string pool and index tables get out of sync, lookup correctness breaks.
- **Encoding corruption risk**: mojibake/replacement chars already visible in places, which can degrade search/display quality.
- **Regeneration risk**: manual edits in this blob are high-risk; should be generator-driven.
- **Localization consistency risk**: mixed-language annotations and regional notes may lead to uneven UX if not normalized upstream.

### Study Notes
- Treat this as a **generated artifact**.
- To understand safely, first locate:
  1. The generator script/source data.
  2. The loader/parser in the Unicode module.
- For reverse-engineering, split into:
  - NUL-delimited UTF-8 string table.
  - Fixed-width record/index section (likely offsets + flags + codepoint references).
