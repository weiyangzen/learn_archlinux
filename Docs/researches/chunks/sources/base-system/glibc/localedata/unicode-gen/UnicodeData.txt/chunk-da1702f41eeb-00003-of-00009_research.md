## CHUNK Notes: `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (bytes 524288–786432)

**Purpose**
- This chunk is part of the Unicode Character Database core table (`UnicodeData.txt`), providing per-code-point metadata used to generate libc Unicode/locale behavior.
- It covers a very wide span: dingbats/arrows/math symbols, Braille patterns, many script blocks (Glagolitic, Coptic, Georgian, Tifinagh, Ethiopic extensions, Hiragana/Katakana/Bopomofo, Yi, Lisu, Vai), CJK radicals/enclosed forms, and compatibility/square symbols.

**Important symbols/configuration in this chunk**
- Records are semicolon-delimited UnicodeData fields (code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirrored flag, legacy name/comment, simple case mappings).
- Heavy use of category and bidi metadata: `So/Sm/Lo/Lu/Ll/Mn/Po/...`, bidi classes like `L`, `ON`, `NSM`.
- Many `Bidi_Mirrored=Y` bracket/delimiter symbols (`Ps/Pe` and math delimiters) that affect bidi rendering.
- Decomposition mappings include tagged compatibility forms like `<compat>`, `<wide>`, `<circle>`, `<square>`, `<super>`, `<sub>`, `<vertical>`.
- Explicit range sentinels appear (for example `<... First>` / `<... Last>` for large blocks), requiring range-aware handling.
- Script blocks include substantial case-mapping data (e.g., Glagolitic/Coptic/Cyrillic/Latin extended entries with uppercase/lowercase mappings).

**Dependencies**
- Primary dependency is Unicode UCD semantics/format compliance for `UnicodeData.txt`.
- In repo context, this chunk is an input artifact for `glibc/localedata/unicode-gen` generation logic (parsers/table builders), and must stay consistent with other Unicode-versioned inputs used by that pipeline.

**Integration role**
- Feeds generated locale/classification tables: character classes, case conversion, combining behavior, bidi-related properties, and numeric value handling.
- Compatibility decompositions here are especially important for normalization-related derivations and compatibility character folding in downstream tables.

**Risks**
- Chunk starts mid-stream (first visible line is truncated), so per-chunk analysis must not assume first/last lines are complete records.
- Parser fragility risk if it mishandles tagged decompositions or range sentinel rows.
- Behavior regressions risk if mirrored/bracket classes or case mappings are misread.
- Compatibility/enclosed/square forms can collapse under normalization; wrong handling can cause unintended equivalences.

**Study notes**
- Validate parser behavior on: range sentinels, tagged decompositions, `Mn` combining marks with nonzero combining class, and `Bidi_Mirrored=Y` symbols.
- Use representative spot checks from each major block in this chunk (Braille, enclosed CJK, Kana/Hangul compatibility, Yi/Vai, Cyrillic extended).
- Keep Unicode version alignment in mind when comparing generated outputs across updates.
