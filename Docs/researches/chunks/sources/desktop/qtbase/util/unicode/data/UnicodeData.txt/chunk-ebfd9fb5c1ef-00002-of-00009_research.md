## CHUNK Notes — `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (`chunk-ebfd9fb5c1ef-00002-of-00009`)

**Purpose**
- This chunk is raw Unicode Character Database content used as authoritative input for codepoint properties.
- It encodes per-codepoint metadata in semicolon-delimited records (e.g., general category, combining class, bidi class, decomposition, numeric values, case mappings).

**Important Symbols / Configuration Observed**
- Large script coverage block in this slice: Canadian Aboriginal Syllabics, Ogham, Runic, Tagalog/Hanunoo/Buhid/Tagbanwa, Khmer, Mongolian, Limbu, Tai Le/New Tai Lue, Tai Tham, Balinese, Sundanese, Batak, Lepcha, Ol Chiki.
- High-impact control/format chars present: `U+200B..U+200F`, `U+202A..U+202E`, `U+2066..U+2069` (ZWSP, bidi embeddings/overrides/isolates, etc.).
- Normalization-relevant data appears heavily: many decomposition mappings and combining classes (`Mn/Mc/Me`, CCC values like 220/230/234).
- Case-mapping-rich zones included: Latin Extended Additional and Greek Extended (`1E00+`, `1F00+`) with upper/lower/title mappings.
- Symbol-heavy ranges included: General Punctuation (`2000+`), Currency Symbols (`20A0+` incl. Bitcoin sign), Arrows/Math Operators (`2190+`, `2200+`), Misc Technical (`2300+`), Geometric Shapes (`25A0+`), Misc Symbols/Dingbats (`2600+`, `2700+`).

**Dependencies**
- Depends on Unicode UCD field semantics and parser correctness in Qt unicode tooling.
- Downstream consumers likely include generated Unicode tables for classification, casing, normalization, bidi handling, and text layout behavior.

**Integration Role**
- Acts as a source-of-truth dataset, not executable logic.
- This chunk specifically feeds multilingual/script handling and symbol behavior across rendering, text segmentation/classification, and Unicode-aware APIs in Qt.

**Risks**
- Parser fragility: any incorrect field indexing or delimiter handling corrupts generated tables.
- Security/UX risk if format controls (bidi/zero-width/invisible operators) are mishandled.
- Normalization/casing regressions are possible due to dense decomposition + combining-class + case-map interactions in this range.
- Unicode-version drift risk: stale `UnicodeData.txt` can silently mismatch expected behavior in newer standards.

**Study Notes**
- Validate parser assumptions against this chunk’s variety: plain letters, combining marks, controls, numerics, symbols, and compatibility decompositions.
- Good stress-test regions in this slice: `200B–206F` (invisibles/bidi), `1E00–1FFF` (casing + decomposition), `2200–22FF` (math operators), `2300–27xx` (technical/dingbat symbol semantics).
- Since this is only chunk `2/9`, avoid conclusions about full-file versioning or completeness beyond observed ranges.
