# Research: sources/desktop/qtbase/util/unicode/data/UnicodeData.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00008-of-00009_research.md` |
| 9 | 2097152-2198209 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/UnicodeData.txt/chunk-ebfd9fb5c1ef-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ebfd9fb5c1ef-00001-of-00009`

## `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk `00001/00009`, bytes `0-262144`)

- **Purpose:** Canonical Unicode Character Database payload (`UnicodeData.txt`) used as raw input for Unicode property/table generation. This chunk spans early planes from C0 controls through major script blocks (Latin, Greek, Cyrillic, Armenian, Hebrew, Arabic, Indic scripts, Thai/Lao/Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, Cherokee, start of Canadian Syllabics).

- **Important symbols/configuration (record schema):**
  - Semicolon-delimited fields per code point.
  - Core fields visible here: code point, name, general category (`Lu`, `Ll`, `Mn`, `Nd`, `Lo`, etc.), canonical combining class, bidi class (`L`, `R`, `AL`, `NSM`, `ON`, `AN`, `EN`, ...), decomposition mapping (canonical or tagged compatibility like `<compat>`, `<super>`, `<fraction>`, `<noBreak>`), decimal/digit/numeric values, mirrored flag (`Y/N`), old/alias names, and simple uppercase/lowercase/titlecase mappings.
  - Examples of semantically critical data in this chunk:
    - Case pairs and simple mappings (`0041`↔`0061`, Greek/Cyrillic/Armenian pairs).
    - Combining mark ordering classes (`0300`+ with class 230, Hebrew/Arabic marks with varied classes).
    - Bidi-sensitive classes and punctuation for RTL scripts.
    - Compatibility decompositions (e.g., ligatures, spacing marks, superscripts, vulgar fractions).

- **Dependencies:** Depends on Unicode standard UCD conventions and versioned data format; downstream generators/parsers in Qt must parse exact field positions and decomposition tags correctly.

- **Integration role in repo:** Found under `qtbase/util/unicode/data`, so this file is a foundational data source for Qt Unicode tables used by text handling features (classification, casing, normalization-related mappings, bidi-related metadata, numeric parsing support).

- **Risks / gotchas:**
  - **Parsing fragility:** fixed-column semicolon parsing must handle empty fields correctly.
  - **Semantic confusion:** canonical decomposition vs compatibility decomposition must not be conflated.
  - **Case handling limits:** file provides simple case mappings; full case folding/contextual rules are elsewhere.
  - **Bidi/combining correctness:** incorrect use of bidi class or combining class can break rendering/normalization behavior.
  - **Chunk truncation:** this excerpt ends mid-line (`1410`), so no conclusions about completeness/order beyond chunk boundary.

- **Study notes for next chunks:**
  - Confirm Unicode version metadata from surrounding files/generator scripts.
  - Track how Qt transforms this file into generated headers/tables.
  - Verify whether range compression/special-casing logic is applied outside `UnicodeData.txt` (likely in companion UCD files).

### Chunk 2: `chunk-ebfd9fb5c1ef-00002-of-00009`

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

### Chunk 3: `chunk-ebfd9fb5c1ef-00003-of-00009`

## `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk 3/9)

- **Purpose**: This chunk is raw Unicode Character Database (UCD) data used to define per-codepoint properties. It is declarative input, not executable logic.
- **Chunk scope**: Covers a broad span from Dingbats/Arrows/Braille/math symbols through many script blocks and enclosed CJK symbols, into large Yi syllable ranges, then Lisu/Vai/Cyrillic/Latin Extended entries. The chunk starts and ends mid-stream (first and last lines are truncated relative to full file context).

- **Important symbols/configuration observed**
- Each record is semicolon-delimited UCD fields: code point, name, general category (`Lu/Ll/Lo/Sm/So/...`), combining class, bidi class (`L/ON/NSM/...`), decomposition mapping (including `<compat>`, `<circle>`, `<square>`, `<vertical>`, etc.), numeric values, mirrored flag (`Y/N`), legacy names/aliases, and case mappings.
- Range markers appear as synthetic first/last entries (for example CJK Extension A and unified ideographs), which parsers must treat specially.
- Case mapping-heavy blocks are present (Glagolitic, Coptic, Cyrillic extended, Latin extended), plus dense symbol blocks with bracket/mirroring semantics and compatibility decompositions.

- **Dependencies**
- Downstream Unicode table generators in `qtbase/util/unicode` depend on this schema being parsed exactly (field order, empty-field handling, decomposition tags, range semantics).
- Runtime text behavior elsewhere in Qt likely depends on generated outputs: casing, normalization, bidi/mirroring, numeric classification, and script/category lookups.

- **Integration role**
- Serves as canonical source for building internal Unicode property tables used by text rendering, parsing, collation-related helpers, identifier checks, and character APIs.
- This chunk specifically contributes symbol handling (math/arrows/braille), CJK compatibility/radicals/enclosed forms, and many non-Latin script classifications.

- **Risks**
- **Boundary truncation risk**: chunk starts/ends mid-file; standalone processing without neighboring chunks can corrupt first/last records.
- **Range handling risk**: `<... First>/<... Last>` records require expansion logic; naive per-line ingestion misclassifies large blocks.
- **Normalization risk**: compatibility decompositions (not canonical) can be misapplied if parser conflates decomposition types.
- **Bidi/bracket risk**: mirrored and bracket-like entries (`Ps/Pe`, `Y`) are numerous; parsing mistakes affect pairing and bidi rendering.
- **Case-mapping risk**: multiple scripts with explicit upper/lower mappings; off-by-one or field-index bugs break casing behavior.

- **Study notes**
- Verify parser robustness for many empty fields and variable-use fields.
- Validate decomposition parser with tagged mappings and multi-codepoint sequences.
- Confirm numeric parsing for decimals, integers, and fractions (e.g., `1/2`).
- Cross-check case mapping extraction on mixed-script blocks (Glagolitic/Coptic/Cyrillic/Latin).
- Ensure chunked processing reassembles records safely across byte boundaries before semantic parsing.

### Chunk 4: `chunk-ebfd9fb5c1ef-00004-of-00009`

### `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk `ebfd9fb5c1ef-00004-of-00009`)

**Purpose**
- This chunk is raw Unicode Character Database (UCD) row data used to define per-codepoint core properties.
- It covers late BMP and early supplementary-plane ranges (roughly `A770` through `1084D` in this slice).

**Important symbols / configuration in this chunk**
- Semicolon-delimited UnicodeData schema is present throughout: code point, name, general category, combining class, bidi class, decomposition, numeric fields, case mappings.
- Includes explicit range sentinels:
  - `<Hangul Syllable, First/Last>` (`AC00..D7A3`)
  - Surrogates (`D800..DFFF`)
  - Private Use Area (`E000..F8FF`)
- Heavy use of decomposition tags (`<compat>`, `<font>`, `<isolated>`, `<final>`, `<initial>`, `<medial>`, `<wide>`, `<narrow>`, `<vertical>`, `<small>`).
- Rich case-mapping pairs and cross-script mappings (Latin extensions, Cherokee small letters, Deseret, Osage, Vithkuqi).
- Strong presence of presentation/compatibility blocks:
  - Arabic Presentation Forms (`FB50..FEFC`)
  - Vertical/small/fullwidth/halfwidth forms (`FE10..FFEE`)
  - Variation Selectors (`FE00..FE0F`).

**Dependencies**
- Depends on strict UnicodeData.txt field semantics expected by Unicode parsers/generators.
- In Qt context, this data is typically consumed with other UCD files (case-folding/special-casing/normalization-related inputs) to build runtime Unicode tables.

**Integration role**
- Feeds generated tables for character classification and transforms: category checks, bidi behavior, case conversion, decomposition/normalization behavior, numeric interpretation.
- Supports Qt text stack correctness for complex scripts, legacy presentation forms, and compatibility mappings.

**Risks**
- Manual edits can silently break parser assumptions (field count/order, hex formatting, sentinel ranges).
- Updating only this file without synchronized UCD companion data can create inconsistent normalization/casing behavior.
- Presentation-form and compatibility mappings (especially Arabic forms and fullwidth/halfwidth forms) are sensitive; incorrect mappings can regress rendering/search/comparison logic.
- Chunk starts mid-record (`...ETTER CON...`), so partial-view analysis must avoid assuming full-line context at boundary.

**Study notes**
- This slice is a high-density “behavioral” region: compatibility, shaping-oriented forms, width variants, and many historical scripts.
- Good checkpoints when validating generators:
  - Range expansion (`AC00..D7A3`, surrogate/PUA ranges)
  - Combining class handling (`220/230`, virama-like marks)
  - Case pairs across non-Latin scripts
  - Decomposition tag-specific logic (compat/font/presentation/width).

### Chunk 5: `chunk-ebfd9fb5c1ef-00005-of-00009`

## `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk `ebfd9fb5c1ef-00005-of-00009`)

- **Purpose**: This chunk is part of the canonical Unicode character property table (semicolon-delimited records). It defines per-code-point metadata used to build Unicode behavior in Qt (classification, case mapping, bidi, numeric parsing, normalization/canonical composition logic inputs).
- **What this chunk covers**: Mostly SMP scripts from roughly `U+1084E` through `U+13141`, including many historic scripts (Imperial Aramaic, Palmyrene, Kharoshthi, Old Turkic, Old Hungarian, Sogdian, Brahmi-family scripts, Cuneiform, Egyptian Hieroglyphs, etc.), plus digits/numbers, punctuation, combining marks, and some newer script blocks (e.g., Garay, Sunuwar, Kawi, Cypro-Minoan).
- **Important fields/symbols visible here**:
  - `General_Category` (`Lo`, `Mn`, `Mc`, `Nd`, `No`, `Po`, `Lu`, `Ll`, etc.).
  - `Canonical_Combining_Class` (notably `0`, `7`, `9`, `220`, `230` for combining behavior).
  - `Bidi_Class` (`R`, `AL`, `L`, `AN`, `ON`, `NSM`) showing RTL/LTR and Arabic-number behavior.
  - Numeric columns (decimal/digit/numeric values) for many script-specific digits/fractions.
  - Decomposition mappings for some composites (multi-code-point sequences present in the decomposition field).
  - Case mappings in later columns (clear in Old Hungarian / Garay / Warang Citi uppercase-lowercase pairs).
- **Dependencies / consumers**:
  - Unicode data generators/parsers in Qt tooling (`qtbase/util/unicode/...`).
  - Downstream Qt runtime tables for `QChar` properties, case conversion, numeric value lookup, bidi classification, and normalization.
- **Integration role**:
  - Acts as source-of-truth input, not hand-authored business logic.
  - This specific chunk is high-impact for non-Latin and historic-script correctness, especially RTL handling, combining mark ordering, and script-native digits/fractions.
- **Risks**:
  - Chunk boundary truncation: first/last lines can be partial (this chunk starts mid-entry), so parsing must occur on full file, not isolated chunk text.
  - Misinterpreting empty fields in semicolon format can shift columns and corrupt properties.
  - Decomposition and numeric fields include multi-token values/fractions; parsers must preserve exact tokenization.
  - RTL/AL/AN misclassification would cause rendering/input issues for affected scripts.
- **Study notes**:
  - Useful checkpoints when auditing parser correctness:  
    - case-paired scripts (`Lu`/`Ll`) with explicit mappings,  
    - combining marks with nonzero CCC (`220/230/9`),  
    - script-specific digit sets (`Nd`) vs numeral symbols (`No`/`Nl`),  
    - bidi transitions across `R/AL/L/AN/ON/NSM` in adjacent blocks.

### Chunk 6: `chunk-ebfd9fb5c1ef-00006-of-00009`

## CHUNK: `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (bytes `1310720-1572864`)

### Purpose
This chunk is a Unicode Character Database slice (semicolon-delimited records) defining code point properties for large hieroglyphic ranges, mainly Egyptian Hieroglyphs and the start of Anatolian Hieroglyphs. It is data, not executable logic.

### Important Symbols / Configuration
- Record shape matches `UnicodeData.txt` entries: `codepoint;name;general_category;combining_class;bidi_class;...`.
- Dominant properties in this chunk:
  - `Lo` (Letter, other) for most hieroglyph signs.
  - `Cf` (Format) for Egyptian layout/control signs (e.g., joiners, segment/enclosure controls around `U+13430`+).
  - `Mn` (Nonspacing Mark) for modifiers (e.g., mirror/damaged markers like `U+13440`, `U+13447`+), with bidi `NSM`.
- Major ranges visible:
  - Egyptian Hieroglyph named signs (`U+13142` onward, Gardiner-style names).
  - Egyptian controls/modifiers (`U+13430`+).
  - Large extended Egyptian runs named as `EGYPTIAN HIEROGLYPH-XXXXX` (algorithmic-style naming).
  - Anatolian Hieroglyph block begins at `U+14400` with `ANATOLIAN HIEROGLYPH A001...`.
- The leading `;;;;;` appears to be chunk-boundary artifact or partial line context, not meaningful data by itself.

### Dependencies
- Depends on Unicode data format conventions and parser correctness for fixed-field semicolon records.
- Downstream tools in Qt’s `util/unicode` pipeline likely consume this file to generate runtime Unicode property tables.

### Integration Role
This chunk supplies authoritative per-codepoint metadata used by generated Unicode tables (character class, combining behavior, bidi behavior). Those generated tables are then used by text processing layers (classification, normalization-related logic, bidi-sensitive handling, regex/property checks).

### Risks
- Misparsing `Cf`/`Mn` hieroglyph controls can break rendering/layout behavior for specialized scripts.
- Treating algorithmic-looking names (`...-13XXX`) as unassigned/placeholder is risky; they are explicit database entries here.
- Unicode version drift can cause behavior mismatches if generator code and data file versions are not kept aligned.
- Chunk-only review cannot validate cross-file invariants (version tags, range completeness, generator assumptions).

### Study Notes
- Verify how the local Qt unicode generator maps `Lo/Cf/Mn` + bidi classes into internal tables.
- Check adjacent chunks for range boundaries and any `<..., First>/<..., Last>` style range records.
- Confirm the Unicode version used by this repository’s `UnicodeData.txt` against generated artifacts to avoid stale-table regressions.

### Chunk 7: `chunk-ebfd9fb5c1ef-00007-of-00009`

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

### Chunk 8: `chunk-ebfd9fb5c1ef-00008-of-00009`

## CHUNK Notes — `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (`chunk-ebfd9fb5c1ef-00008-of-00009`)

- **Purpose**
  - This chunk is a high-plane slice of Unicode Character Database core records (`UnicodeData.txt`), defining per-code-point metadata used for classification, casing, numeric handling, bidi behavior, and decomposition.
  - It appears to start and end mid-record (first line starts at `...EEN;No...`, last line truncates at `1F7B5`), so it must be interpreted as a partial view, not a standalone valid file.

- **Important symbols/configuration in this chunk**
  - Record schema is the standard semicolon-separated UCD layout: code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirrored flag, and simple case mappings.
  - Heavy use of decomposition tags such as `<font>`, `<compat>`, `<square>`, `<circle>`, `<super>`, `<sub>`, which are important for normalization/compatibility behavior.
  - Strong coverage of categories/classes:
    - Categories: `Lu`, `Ll`, `Lo`, `Lm`, `Mn`, `Nd`, `No`, `So`, `Sm`, `Po`, `Sc`.
    - Bidi classes: `L`, `R`, `AL`, `ON`, `NSM`, `EN`, `ET`.
    - Combining classes include nonzero values (`7`, `220`, `230`, `232`) for mark ordering.
  - Notable blocks represented:
    - Mathematical Alphanumeric Symbols (`1D400+`) with many `<font>` mappings.
    - Sutton SignWriting (`1D800+`, many `So` and `Mn` symbols/modifiers).
    - Multiple newer script blocks (e.g., Adlam with explicit upper/lower mappings).
    - Historic/special numerics (Kaktovik, Mayan, counting rods, Siyaq numbers).
    - Emoji/symbol-heavy ranges (`1F000+`) including Mahjong, Domino, cards, enclosed alphanumerics, regional indicators, and early emoji sets.

- **Dependencies**
  - This file is raw UCD input and depends on Unicode’s canonical data definitions/version.
  - In Qt’s unicode tooling flow, it is typically combined with other UCD files (scripts, properties, breaks, normalization data) when generating runtime unicode tables.

- **Integration role**
  - Feeds generated tables for text engine behavior: `QChar`/Unicode properties, case conversion, numeric value lookup, bidi processing, and normalization-sensitive logic.
  - Also affects regex character classes and any rendering/selection logic that relies on category or combining behavior.

- **Risks**
  - Parsing risks: chunk boundaries split records; semicolon field positions must be preserved exactly.
  - Behavioral risks: compatibility decompositions (`<font>`, `<square>`, etc.) can collapse stylistic distinctions under NFKC/NFKD.
  - Bidi/mark complexity: mixed `R/AL/NSM/EN` data and many combining marks can expose ordering and shaping bugs.
  - Rendering risks: large symbol/script coverage requires font fallback; missing glyph support can look like data bugs.
  - Confusables/security: mathematical styled letters and enclosed forms are visually confusable with base Latin/Greek.

- **Study notes**
  - For quick auditing, verify three pipelines against this chunk: numeric extraction, simple case mapping (especially Adlam), and decomposition handling.
  - Treat this chunk as evidence of broad Unicode-version coverage in the Qt snapshot, especially for supplementary-plane scripts/symbols.

### Chunk 9: `chunk-ebfd9fb5c1ef-00009-of-00009`

## CHUNK Notes: `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk-ebfd9fb5c1ef-00009-of-00009)

### Purpose
This final chunk contains late-plane Unicode Character Database (UCD) entries used as canonical source data for Qt Unicode tables. It covers many Supplemental Symbols, Emoji-era additions, CJK extensions/compatibility ideographs, tag characters, variation selectors, and private-use ranges.

### Important symbols and configuration signals
- Record format is standard `UnicodeData.txt` semicolon fields: code point, name, general category, combining class, bidi class, decomposition, numeric values, etc.
- Heavily represented categories/classes here:
  - `So`, `Sm` (symbols)
  - `Lo` (letter/ideograph)
  - `Cf` (format controls, e.g., tag chars)
  - `Mn` (nonspacing marks, variation selectors)
  - `Nd` (digits: segmented digits `1FBF0..1FBF9`)
  - `Co` (private use)
- Uses explicit block range markers with `<..., First>` / `<..., Last>` for large ideograph/private-use spans.

### Notable content in this chunk
- Large sets of modern symbol/emoji-like code points (arrows, geometric symbols, hearts, hands, objects, animals, etc.) in `1F7xx`–`1FAxx`.
- Block Elements / Symbols for Legacy Computing additions (`1FB00+`), including sextants, shaded blocks, line/box composites.
- CJK ranges and compatibility mappings:
  - Extensions `B/C/D/E/F/I/G/H/J` range markers.
  - `2F800..2FA1D` compatibility ideographs with decomposition mappings to base ideographs.
- Special-purpose controls:
  - Tag characters `E0001`, `E0020..E007F` (`Cf`, `BN`).
  - Variation Selectors-17..256 `E0100..E01EF` (`Mn`, `NSM`).
- Private-use planes:
  - Plane 15 `F0000..FFFFD`
  - Plane 16 `100000..10FFFD`

### Dependencies and integration role
- Depends on Unicode UCD semantics (field order, category meanings, range marker conventions).
- Feeds Qt unicode-data generation/parsing utilities that build runtime lookup tables for:
  - character classification,
  - bidi behavior,
  - decomposition/normalization-related metadata,
  - coverage for supplementary planes and emoji-era code points.

### Risks / gotchas
- Chunk begins with an apparently truncated line (`ASTERISK;So;...`) lacking a code point; as chunked input, first line may be boundary-damaged and must not be treated as standalone truth without neighboring bytes.
- Range markers (`First/Last`) require parser expansion logic; treating them as normal singleton code points causes coverage holes.
- `Cf` tag characters and `Mn` variation selectors are invisible/control-like and easy to mishandle in rendering, normalization, or tokenization.
- Compatibility ideograph decomposition mappings are numerous; incorrect handling can affect canonicalization and search/equality behavior.

### Study notes
- Verify parser behavior for:
  - supplementary planes (`> U+FFFF`),
  - range expansion,
  - decomposition field parsing,
  - bidi class preservation (`ON/L/BN/NSM/EN`).
- For debugging Unicode regressions, this chunk is the critical tail containing many modern additions and special control ranges that often trigger edge cases.
