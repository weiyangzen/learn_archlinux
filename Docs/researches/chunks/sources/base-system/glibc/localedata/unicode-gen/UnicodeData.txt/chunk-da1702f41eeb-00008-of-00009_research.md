### `UnicodeData.txt` (chunk `da1702f41eeb-00008-of-00009`)

**Purpose**
- This chunk is a high-plane slice of the Unicode Character Database core table (`UnicodeData.txt`), providing per-codepoint metadata used by glibc’s `unicode-gen` pipeline.
- It encodes canonical character properties that feed classification, case behavior, numeric parsing, bidi behavior, and normalization-related processing inputs.

**Important symbols / configuration observed**
- Strong concentration of supplementary-plane blocks, including:
  - Historic/special numerics: Kaktovik, Mayan, counting rods, tally marks, Siyaq systems, Mende Kikakui numbers.
  - Mathematical alphanumeric symbols (`<font>` decompositions), Arabic mathematical letters, and mathematical Greek variants.
  - SignWriting (very large contiguous area with many `So` and `Mn` entries).
  - Newer script blocks (Adlam, Nyiakeng Puachue Hmong, Toto, Wancho, Nag Mundari, Ol Onal, Tai Yo, etc.).
  - Symbol-heavy blocks: Mahjong/domino/playing cards, enclosed alphanumerics/CJK squares, regional indicators, emoji, alchemical symbols.
- Repeatedly used fields in this chunk:
  - General category (`Lu`, `Ll`, `Lo`, `Mn`, `So`, `Nd`, `No`, etc.).
  - Bidi class (`L`, `R`, `AL`, `ON`, `NSM`, `EN`).
  - Canonical combining class (notably `230`, `220`, `232`, `7` in combining marks).
  - Numeric value columns (decimal/digit/numeric for `Nd` and `No`).
  - Decomposition mappings (`<font>`, `<compat>`, `<circle>`, `<square>`, `<super>`, `<sub>`).
  - Case mappings (clear in Adlam uppercase/lowercase pairs).

**Dependencies**
- Parsed by tooling that understands strict semicolon-separated UCD field order.
- Downstream consumers typically include:
  - Locale/charmap generation.
  - `ctype`/`wctype`-style character class derivation.
  - Case conversion tables.
  - Numeric classification and bidi-sensitive behavior.
- This file is foundational but usually complemented by other UCD files for full normalization/collation behavior.

**Integration role in repository**
- Acts as source-of-truth character property input for glibc localedata Unicode generation.
- This chunk specifically contributes modern supplementary-plane coverage critical for correctness with emojis, newer scripts, and specialized symbol systems.

**Risks / sharp edges**
- This is a partial chunk and ends mid-entry (`1F7B5 ...`), so any parser must tolerate chunk boundaries only at external splitting level, not logical record level.
- Sparse codepoint sequences and intentional gaps can be mistaken for missing data.
- Compatibility decompositions (`<compat>`, `<font>`, etc.) are semantically important and can cause incorrect folding if treated as canonical equivalents.
- Combining marks (`Mn` + nonzero combining class + `NSM`) and right-to-left scripts (`R`/`AL`) are easy sources of rendering/classification bugs if mishandled.

**Study notes**
- For review/debugging, focus on field positions, not names in the codepoint label.
- Validate representative cases: one `Nd`, one `No`, one `Mn` with combining class, one `AL` script entry, one with decomposition mapping, and one with case mapping.
- Treat this chunk as “property data,” not glyph inventory; names are descriptive, but behavior is determined by the property columns.
