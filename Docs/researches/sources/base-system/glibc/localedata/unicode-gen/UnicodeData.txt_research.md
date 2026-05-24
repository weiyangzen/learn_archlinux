# Research: sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00008-of-00009_research.md` |
| 9 | 2097152-2198209 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt/chunk-da1702f41eeb-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-da1702f41eeb-00001-of-00009`

## CHUNK: `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (bytes 0–262144)

### Purpose
This chunk is the front portion of Unicode’s core character property table, used as source input for glibc’s Unicode/localedata generation pipeline. It defines per-code-point metadata for classification, case mapping, bidi behavior, numeric values, and decomposition.

### Important symbols/configuration in this chunk
- Record format is semicolon-delimited with fixed positional fields (code point, name, general category, canonical combining class, bidi class, decomposition, numeric fields, mirrored flag, legacy names/comments, simple case mappings).
- Key property families present:
  - General categories: `Cc`, `Lu`, `Ll`, `Lt`, `Lo`, `Mn`, `Mc`, `Nd`, `No`, `Po`, `Sm`, `Sc`, etc.
  - Bidi classes: `L`, `R`, `AL`, `AN`, `EN`, `NSM`, `BN`, etc.
  - Canonical combining classes: many nonzero values in combining mark ranges (e.g., `0300+`).
  - Decomposition mappings including tagged forms like `<compat>`, `<noBreak>`, `<fraction>`, `<super>`.
  - Simple case mappings (upper/lower/title fields), including many one-to-one script mappings.
- Script/range coverage in this slice starts at control/ASCII and continues through major early blocks (Latin, Greek, Cyrillic, Armenian, Hebrew, Arabic and extensions, Indic scripts, Thai/Lao, Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, Cherokee, beginning of Canadian Syllabics).

### Dependencies
- Consumed by parsers/generators in `glibc/localedata/unicode-gen` that build libc locale/ctype-related Unicode tables.
- Semantically coupled to other UCD-derived inputs (normalization/special-casing related data) even though only `UnicodeData.txt` is shown here.

### Integration role
- Acts as foundational source-of-truth rows from which generated tables derive:
  - character class behavior,
  - case conversion baselines,
  - numeric interpretation,
  - bidi and combining-mark metadata.
- This chunk is especially impactful because it includes core Latin + many script blocks, so parser correctness here affects wide language coverage.

### Risks
- Parser fragility: empty fields are common; positional parsing must stay exact.
- Case-mapping limits: `UnicodeData.txt` simple mappings are not full contextual/special casing.
- Decomposition/combining errors can corrupt normalization-related behavior downstream.
- Bidi/control-property misreads can cause rendering/security-sensitive issues.
- Version skew risk if this file and other Unicode-derived inputs are not kept in sync.

### Study notes
- Validate parser assumptions with representative tricky rows:
  - compatibility decompositions (`<compat>`),
  - no-break mappings (`00A0`),
  - combining marks with nonzero CCC (`0300+`),
  - contextual-sensitive scripts (Greek final sigma appears as separate code point),
  - right-to-left scripts with `AL`/`R` and `AN`.
- For later analysis, cross-check generated outputs against these fields instead of names alone; names are descriptive, properties drive behavior.

### Chunk 2: `chunk-da1702f41eeb-00002-of-00009`

## CHUNK Notes — `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (bytes 262144–524288)

### Purpose
This chunk is a middle slice of the Unicode Character Database core table (`UnicodeData.txt`), used as source data for glibc’s Unicode/localedata generation pipeline. It defines per-code-point properties that downstream generators use for classification, case mapping, normalization-related decomposition metadata, numeric values, and bidi behavior.

### Important symbols / configuration observed
- **Record format**: semicolon-separated fields per code point (`Code;Name;General_Category;Canonical_Combining_Class;Bidi_Class;Decomposition;Numeric...;Bidi_Mirrored;...;Upper;Lower;Title`).
- **Major ranges in this chunk**:
  - `U+1400`+ Canadian Syllabics and extensions.
  - Ogham, Runic, Philippine scripts (Tagalog/Hanunoo/Buhid/Tagbanwa), Khmer, Mongolian, Limbu, Tai Le, New Tai Lue, Tai Tham, Balinese, Sundanese, Batak, Lepcha, Ol Chiki.
  - Extended combining marks (`U+1AB0+`, `U+1DC0+`), extended Latin/Greek case blocks (`U+1E00+`, `U+1F00+`).
  - Spaces/format controls (`U+2000+`), punctuation/symbol blocks, currency signs (`U+20A0+`), arrows/math operators (`U+2190+`, `U+2200+`), technical/box drawing/geometric/dingbat ranges (`U+2300+` onward).
- **Decomposition tags present**: `<compat>`, `<super>`, `<sub>`, `<circle>`, `<font>`, `<fraction>`, `<noBreak>`.
- **Case mapping-heavy areas**: Greek extended and Latin extended entries with explicit upper/lower/title mappings.
- **Combining class-heavy areas**: many `Mn/Me` entries with CCC values like `220`, `230`, etc.
- **Bidi/control-sensitive entries**: ZWJ/ZWNJ, bidi embedding/override/isolate controls (`U+200B..U+206F`).

### Dependencies
- Depends on the UnicodeData schema/version expected by glibc `unicode-gen` tooling.
- Practically coupled with other UCD inputs in such pipelines (for behavior not fully expressible in `UnicodeData.txt` alone), though this chunk itself is only this file’s rows.

### Integration role in glibc
- Feeds generated locale/ctype-related tables: character classes, case conversions, script-sensitive behavior, bidi/format control classification, and normalization decomposition metadata used by Unicode-aware processing in libc/locales.

### Risks / caveats
- **Chunk boundary truncation**: starts/ends mid-stream (first line appears partial; last line ends at `2761;`), so parsing this chunk alone is incomplete.
- **Field-position sensitivity**: empty fields are common; parser must preserve column positions.
- **Canonical vs compatibility decomposition confusion** can cause wrong normalization/collation behavior if misinterpreted.
- **Control/format characters** (ZWJ, bidi isolates/overrides) are easy to mishandle and can create text-security/rendering issues.

### Study notes
- Treat this as authoritative per-code-point metadata, not prose.
- For analysis, focus on:
  - `General_Category` for classification.
  - `CCC + Decomposition` for normalization logic.
  - `Upper/Lower/Title` for case conversion.
  - `Bidi_Class + format controls` for display/security-sensitive handling.
- Validate any conclusions against full-file context because this is only chunk `00002/00009`.

### Chunk 3: `chunk-da1702f41eeb-00003-of-00009`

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

### Chunk 4: `chunk-da1702f41eeb-00004-of-00009`

## `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk `00004/00009`)

### Purpose
This chunk is part of the Unicode Character Database master table that glibc’s `unicode-gen` pipeline uses to derive character properties (classification, case behavior, bidi behavior, decomposition/numeric metadata) for locale and wide-character runtime data.

### Important Symbols / Configuration in This Chunk
- **Record format** is semicolon-delimited `UnicodeData.txt` rows:  
  `CodePoint;Name;GeneralCategory;CanonicalCombiningClass;BidiClass;Decomposition;...;SimpleUpper;SimpleLower;SimpleTitle`.
- **High-value property patterns shown here**:
  - Case mappings (`Lu`/`Ll`) across many scripts (e.g., Cherokee small letters mapping to U+13xx capitals, Deseret/Osage/Vithkuqi pairs).
  - Compatibility decomposition tags like `<compat>`, `<font>`, `<wide>`, `<narrow>`, `<vertical>`, `<small>`, and Arabic shaping tags `<isolated>/<final>/<initial>/<medial>`.
  - Numeric fields for historic/compatibility numbers (Aegean, Greek acrophonic, Coptic epact, etc.).
  - Special range sentinels like `<Hangul Syllable, First/Last>`, surrogate ranges, and private-use ranges.
- **Major block coverage in this slice**:
  - Latin Extended additions, many Indic/SE Asian scripts, Hangul extensions.
  - CJK compatibility ideographs (`F900+`), Arabic Presentation Forms (`FB50–FEFC`), half/fullwidth forms (`FF00+`).
  - Start of many SMP historic scripts (`10000+`).

### Dependencies
- Primary dependency is Unicode UCD semantics: parsers must interpret all fields and decomposition tags correctly.
- In glibc generation, this data is typically cross-used with other Unicode inputs (case folding/special casing/block/script/property files) to build coherent locale/ctype tables.

### Integration Role
- Feeds generated libc data used by:
  - character class decisions (`isw*` family),
  - case conversion (`towupper`/`towlower`),
  - bidi/category-sensitive behavior in text processing,
  - normalization-related compatibility/canonical decomposition metadata in generator outputs.

### Risks / Pitfalls
- **Chunk boundary truncation**: first and last lines are partial (`...ETTER CON...`, `...IMPERIA...`), so this slice alone is not parse-safe.
- **Range semantics** (`First/Last`) must be expanded correctly; treating them as ordinary single code points is wrong.
- **Compatibility vs canonical decomposition** must be distinguished to avoid normalization/collation bugs.
- **Presentation forms** (Arabic shaping, fullwidth/halfwidth) can be mishandled if consumers assume modern preferred forms only.
- **Surrogate/private-use entries** should not be treated as assignable abstract characters in normal text classification logic.

### Study Notes
- This chunk is a dense “property stress test”: it includes casing, bidi, numeric values, decomposition tags, script diversity, and compatibility/presentation-heavy zones.
- For parser validation, good checkpoints in this slice are:
  - Hangul `First/Last` range markers,
  - Arabic presentation blocks with positional tags,
  - FFxx fullwidth/halfwidth mappings,
  - case-paired SMP scripts (Deseret/Osage/Vithkuqi).

### Chunk 5: `chunk-da1702f41eeb-00005-of-00009`

## CHUNK Notes: `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk-da1702f41eeb-00005-of-00009)

**Purpose**
- This chunk is a raw slice of Unicode Character Database `UnicodeData.txt` records, used as authoritative per-code-point metadata.
- It spans mostly supplementary-plane scripts/symbols (roughly `U+1084E` through `U+13141` in this slice), including many historic scripts and numerics.

**Important symbols/configuration in this chunk**
- Record format is semicolon-delimited UnicodeData fields: code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirroring flag, case mappings.
- High-frequency categories in this slice: `Lo` (letters), `Mn`/`Mc` (combining marks), `Nd`/`No`/`Nl` (numeric classes), `Po`/`So` (punctuation/symbols), plus `Lu`/`Ll` for scripts with case.
- Strong bidi coverage appears: `R`, `AL`, `AN`, `L`, `NSM`, `ON`, relevant for shaping/order behavior in RTL and mixed scripts.
- Case-mapping-bearing scripts are present (for example Old Hungarian, Garay, Warang Citi), with explicit uppercase/lowercase mapping fields.
- Numeric semantics are rich: decimal digits, additive numbers, and fractions (for example Rumi, Meroitic, Cuneiform numerics, Tamil fractions).

**Dependencies**
- Depends on Unicode UCD schema and exact field ordering for parser correctness.
- Consumed by glibc `localedata/unicode-gen` tooling (outside this chunk) to derive generated locale/ctype/unicode property artifacts.
- Implicit dependency on the specific Unicode version shipped with this file.

**Integration role in glibc**
- Feeds generation of character-property tables used by libc classification/case/numeric behavior in wide-char and locale-sensitive paths.
- Supplies script-specific combining and bidi properties that influence text processing outcomes even when scripts are rare.
- Supports compatibility with newly encoded scripts and symbols without hardcoding per-script logic in libc sources.

**Risks / gotchas**
- Chunk starts mid-record (`...ARAMAIC LETTER NUN`), so chunk-level consumers must not assume line 1 is complete.
- Parser bugs around empty fields, decomposition sequences, or optional case mappings can silently corrupt generated tables.
- Numeric field handling is nontrivial due to mixed forms (integers, fractions, large additive values).
- RTL/AL/AN property misinterpretation can cause regressions in classification and downstream locale behavior.
- Unicode-version drift across related data files can produce inconsistent generated outputs.

**Study notes**
- Use this slice to validate parser handling of:
  - case mappings (`Lu`/`Ll` pairs),
  - combining classes (`0`, `7`, `9`, `220`, `230`),
  - bidi diversity (`R`/`AL`/`AN`/`NSM`/`ON`),
  - numeric variants (`Nd` vs `No` vs `Nl`, fractional numeric values).
- This chunk is property-dense and good for regression tests because it mixes many edge-case scripts in one span.

### Chunk 6: `chunk-da1702f41eeb-00006-of-00009`

## `UnicodeData.txt` (chunk-da1702f41eeb-00006-of-00009)

### Purpose
This chunk is part of the Unicode Character Database table used by glibc’s `localedata/unicode-gen` pipeline.  
It maps code points to core properties (name, general category, combining class, bidi class, etc.) for script-aware locale/ctype generation.

### Important symbols and configuration in this chunk
- Mostly **Egyptian Hieroglyphs** and start of **Anatolian Hieroglyphs**.
- Dominant records are `Lo` (Letter, other), combining class `0`, bidi class `L`.
- Special Egyptian format/control entries appear:
  - `Cf` controls like `EGYPTIAN HIEROGLYPH VERTICAL JOINER`, `BEGIN/END SEGMENT`, enclosure controls (`13430`–`1343F` area in this chunk).
  - `Mn` nonspacing marks like `MIRROR HORIZONTALLY` and multiple `MODIFIER DAMAGED ...` entries.
- Large contiguous region of patterned names like `EGYPTIAN HIEROGLYPH-13XXXX` indicates bulk encoded signs with algorithmic-style naming rather than Gardiner-style labels.
- Chunk ends mid-record (`145C7;AN...`), so this is an incomplete view.

### Dependencies
- Depends on UnicodeData format semantics (semicolon-delimited UCD schema).
- Consumed with other UCD files in unicode-gen workflows (e.g., script/block/break/normalization-related data in adjacent sources).
- Rendering/behavior for `Cf`/`Mn` characters also relies on downstream text engines beyond this file.

### Integration role
- Feeds glibc generation of Unicode-aware locale metadata (character classes and related tables).
- These entries ensure rare historic scripts still get consistent categorization (letter vs format vs combining mark), which affects parsing, classification, and some text operations.

### Risks
- **Chunk boundary risk:** first/last lines are partial; don’t infer completeness from this slice.
- **Semantic risk:** mishandling `Cf` joiners/enclosure controls or `Mn` damage modifiers can break grapheme behavior and script rendering assumptions.
- **Version drift risk:** if UnicodeData version here differs from other UCD inputs, generated locale tables can become inconsistent.

### Study notes
- For deeper analysis, cross-check these code points with `Scripts.txt`, `Blocks.txt`, and segmentation-related UCD files to see where behavior comes from beyond `General_Category`/`Bidi_Class`.
- Track the transition in this chunk:
  1. Named Gardiner-style Egyptian entries (`G...`, `A...`, etc.)
  2. Egyptian format/combining controls
  3. Large numbered Egyptian extension region
  4. Start of Anatolian hieroglyph inventory (`A001...`).

### Chunk 7: `chunk-da1702f41eeb-00007-of-00009`

### `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk `00007/00009`)

**Purpose**
- This chunk is raw Unicode Character Database payload used by glibc’s `unicode-gen` pipeline to derive locale/ctype-related Unicode tables.
- It is data-only: one record per code point (or range marker), semicolon-delimited UCD fields.

**Important symbols/configuration observed**
- Broad coverage of SMP blocks: Anatolian Hieroglyphs, Gurung Khema, Bamum (phases A–F), Mro, Tangsa, Bassa Vah, Pahawh Hmong, Kirat Rai, Medefaidrin, Beria Erfe, Miao, Tangut/Tangut Components, Khitan Small Script, Nushu, Duployan, Znamenny/Byzantine/Musical notation, Kaktovik numerals.
- Category and behavior fields heavily used:
  - `General_Category`: `Lo`, `Mn`, `Mc`, `Nd`, `No`, `So`, `Po`, `Lm`, `Cf`, etc.
  - `Canonical_Combining_Class`: e.g., `Mn` entries with classes `1`, `6`, `9`, `216`, `220`, `226`, `230`.
  - `Bidi_Class`: mostly `L`, also `ON`, `NSM`, `BN`, `EN`.
- Case mappings appear explicitly for cased scripts (e.g., Medefaidrin/Beria Erfe `Lu`/`Ll` pairs with uppercase/lowercase mapping fields).
- Range markers are present (`<... First>`, `<... Last>`) for large contiguous blocks (e.g., Tangut ideographs).
- Canonical decompositions appear for some signs (e.g., Gurung Khema/Kirat Rai composites), and many numeric fields are populated for `Nd`/`No`.

**Dependencies and integration role**
- Downstream generators depend on this file’s exact field order/semantics to build:
  - character classification tables (letters, marks, digits, punctuation, symbols),
  - case conversion mappings,
  - combining/normalization-related metadata,
  - numeric value handling.
- It likely integrates with other UCD inputs in the same pipeline (e.g., specialized casing/normalization/property files), while this file is the core per-code-point base.

**Risks**
- Chunk boundaries cut records: first visible line is truncated (`ATOLIAN...`), and the tail is cut mid-entry (`KAKTOVIK NUMERAL EIGHT...`), so this view is not safe for exact counts or final-line validation.
- Very large scripted/symbol ranges increase parser fragility risk if code assumes BMP-only ranges, fixed block sizes, or no `<First>/<Last>` records.
- Nonspacing/spacing marks and `Cf` controls in this chunk can cause subtle bugs if consumers collapse categories too aggressively.

**Study notes**
- For tooling review, prioritize parser correctness on:
  - semicolon field indexing,
  - `<First>/<Last>` range expansion,
  - decomposition field parsing,
  - case mapping field parsing,
  - numeric value extraction for both `Nd` and `No`.
- This segment is a stress-test slice for “modern Unicode breadth” rather than a simple alphabetic subset.

### Chunk 8: `chunk-da1702f41eeb-00008-of-00009`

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

### Chunk 9: `chunk-da1702f41eeb-00009-of-00009`

## CHUNK Research Notes — `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk `da1702f41eeb-00009-of-00009`)

### Purpose
This chunk is the tail of `UnicodeData.txt`, defining Unicode scalar properties for high code points (mostly supplementary planes). It provides canonical per-code-point metadata that `unicode-gen`-style tooling uses to build libc locale/character tables.

### Important symbols and configuration in this chunk
- **General category + bidi-heavy symbol blocks**:
  - Large sets of `So`/`Sm` symbols and emoji-like entries (`1F7xx`..`1FAxx`, `1FBxx`).
  - Many entries are `Bidi_Class=ON`; segmented digits are `Nd` with `EN`.
- **Range encoding via sentinel rows**:
  - Uses `<..., First>` / `<..., Last>` pairs for CJK extensions (B..J), private-use planes, etc.
  - Parser must expand ranges, not treat only endpoints as defined characters.
- **Compatibility mappings**:
  - `2F800..2FA1D` CJK compatibility ideographs include decomposition mappings to base ideographs (field 6), critical for normalization/mapping logic.
- **Invisible/control-like code points**:
  - Tag characters `E0001`, `E0020..E007F` as `Cf` with `BN`.
  - Variation selectors `E0100..E01EF` as `Mn` with `NSM`.
- **Private-use blocks**:
  - Plane 15/16 private use ranges (`F0000..FFFFD`, `100000..10FFFD`) marked `Co`.

### Dependencies
- Depends on UnicodeData row schema (semicolon-separated fields with fixed positions).
- Downstream generators typically combine this with other UCD files (for full behavior such as width, grapheme, line-break, emoji properties), but this chunk alone supplies core category/bidi/decomposition data.

### Integration role
- Feeds generated libc/localedata artifacts for:
  - character classification (`isw*`, wide-char classes),
  - case/normalization-related metadata inputs (where applicable),
  - bidi/category-aware behavior in Unicode-capable components.
- This final chunk is especially important for supplementary-plane coverage and modern emoji/symbol completeness.

### Risks
- **Range handling bugs**: missing expansion of `<First>/<Last>` causes massive data loss.
- **Invisible characters**: `Cf` tags and variation selectors can introduce security/logging/display edge cases if mishandled.
- **Compatibility ideograph mapping errors**: wrong decomposition parsing impacts normalization/search equivalence.
- **Version skew**: this chunk includes very recent blocks; mismatched tooling assumptions may silently drop new code points.

### Study notes
- Treat this as a high-value conformance segment for parser tests:
  - range expansion,
  - decomposition field parsing,
  - supplementary-plane code point handling (`> U+FFFF`),
  - `Cf`/`Mn` invisibles and `Co` private-use behavior.
- Good smoke tests: sample one code point from each major block type in this chunk (emoji/symbol, CJK range, compatibility ideograph, tag, variation selector, private-use).
