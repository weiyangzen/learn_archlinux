### CHUNK Notes — `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (`chunk-ebfd9fb5c1ef-00007-of-00009`)

- **Purpose**
  - This chunk is a **partial UCD `UnicodeData.txt` segment** used as canonical character-property input for Qt’s Unicode table generation.
  - It covers a large supplementary-plane span (roughly `U+145C8` through `U+1D2D2` in this slice), including scripts, symbols, music notation, and numeric systems.

- **Important symbols/configuration in this chunk**
  - Record format is standard semicolon-delimited UCD fields: code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirroring, case mappings.
  - Heavy use of categories: `Lo`, `Mn`, `Mc`, `Nd`, `No`, `So`, `Po`, `Cf`, `Lu`, `Ll`.
  - Strong shaping/ordering signals:
    - Combining classes like `1`, `6`, `9`, `216`, `220`, `226`, `230`.
    - Bidi classes like `L`, `NSM`, `ON`, `BN`, `EN`.
  - Canonical/decomposition examples present:
    - Script vowel-sign decompositions (e.g., Gurung Khema, Kirat Rai).
    - `<font>` compatibility decompositions for outlined Latin letters/digits.
    - Musical symbol decompositions using combining stems/flags.
  - Case mapping tables are explicit for some scripts (e.g., **Medefaidrin**, **Beria Erfe**).
  - Uses `<..., First>` / `<..., Last>` range markers (e.g., Tangut Ideograph ranges), plus long explicit enumerations (Tangut components, Khitan, Nushu).

- **What this chunk contains (major blocks)**
  - Anatolian Hieroglyph continuation.
  - Gurung Khema, Bamum (phases A–F), Mro, Tangsa, Bassa Vah, Pahawh Hmong, Kirat Rai.
  - Medefaidrin + Beria Erfe (with uppercase/lowercase mappings).
  - Tangut ideographs/components, Khitan Small Script, Tangut Supplement.
  - Kana extensions / Hentaigana / archaic kana, Nushu.
  - Duployan + shorthand formatting chars.
  - Large symbol-heavy regions (`1CCxx`, `1CDxx`) including block-octant/sextant style symbols.
  - Znamenny combining marks and neumes.
  - Byzantine musical symbols, Musical Symbols block, Greek musical notation symbols.
  - Kaktovik numerals starts near end.

- **Dependencies**
  - Depends on Qt Unicode-generation tooling correctly parsing:
    - UCD field positions,
    - decomposition syntax,
    - range markers,
    - combining classes and bidi properties,
    - uppercase/lowercase mapping fields.
  - Semantically tied to other UCD files (normalization, script/block data, derived properties) in the same pipeline.

- **Integration role**
  - Feeds generated Unicode property tables that impact Qt text behavior: classification, casing, normalization, bidi handling, regex/unicode-aware parsing, and rendering-related metadata routing.

- **Risks / caveats**
  - This is a **chunked partial view**:
    - first line is mid-record (`ATOLIAN...`),
    - last line is truncated (`KAKTOVIK NUMERAL EIGHT...`).
    - Do not treat boundaries as complete records.
  - Very long contiguous enumerations increase risk of off-by-one/range handling mistakes in generators.
  - Mixed old/new script additions and compatibility mappings make Unicode-version drift a practical risk if generator logic assumes older schema subsets.

- **Study notes**
  - Verify parser handling for:
    - `<font>` compatibility decompositions,
    - composed musical-symbol decompositions to combining parts,
    - case map round-trips for Medefaidrin/Beria Erfe,
    - `Cf` formatting controls in shorthand/music areas.
  - Cross-check this chunk with adjacent chunks to ensure no record loss at chunk boundaries.
