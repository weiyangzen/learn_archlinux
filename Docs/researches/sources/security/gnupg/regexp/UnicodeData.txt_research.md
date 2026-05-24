# Research: sources/security/gnupg/regexp/UnicodeData.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/regexp/UnicodeData.txt`
Chunk count: 8

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00001-of-00008_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00002-of-00008_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00003-of-00008_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00004-of-00008_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00005-of-00008_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00006-of-00008_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00007-of-00008_research.md` |
| 8 | 1835008-1913704 | `Docs/researches/chunks/sources/security/gnupg/regexp/UnicodeData.txt/chunk-522dde846095-00008-of-00008_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-522dde846095-00001-of-00008`

## `sources/security/gnupg/regexp/UnicodeData.txt` (chunk 1/8)

### Purpose
This is a Unicode Character Database data file snapshot used as structured input for Unicode-aware processing (likely regex/character-class generation in GnuPG’s `regexp` area).

### Important symbols / configuration in this chunk
- **Record format:** semicolon-separated UnicodeData fields per code point.
- **Core fields visible:** code point, character name, general category (`Lu`, `Ll`, `Mn`, `Lo`, etc.), canonical combining class, bidi class, decomposition mapping (`<compat>`, `<noBreak>`, etc.), numeric fields, mirroring flag, legacy name/comment, and case mappings (upper/lower/title).
- **Examples in chunk:**
  - ASCII/control block (`0000`–`007F`) with bidi/classification metadata.
  - Case mappings (e.g., Latin uppercase/lowercase pairs).
  - Combining marks (`0300+`) with nonzero combining classes.
  - Large script coverage starts: Greek, Cyrillic, Armenian, Hebrew, Arabic, Indic scripts, Thai/Lao, Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, Cherokee, Canadian Syllabics.

### Dependencies
- Depends on a parser that preserves **empty semicolon fields** and interprets decomposition tags and case-mapping columns correctly.
- Depends on a specific Unicode version snapshot (not stated in this chunk), which affects behavior of generated tables.

### Integration role
- Acts as a **source-of-truth dataset** for Unicode properties used by regex/text classification logic:
  - character categories,
  - case transformations,
  - combining behavior,
  - bidi class handling,
  - numeric classification.

### Risks
- **Version staleness:** outdated Unicode data can miss newer characters/properties.
- **Parser fragility:** mis-parsing empty fields or tagged decompositions can corrupt generated tables.
- **Security-relevant edge cases:** combining marks, bidi classes, and compatibility decompositions can affect spoofing/confusables handling.
- **Chunk truncation risk:** this chunk ends mid-stream (at `1414;...`), so analysis is partial and must be merged with later chunks before conclusions about completeness.

### Study notes
- The file is data-heavy and deterministic; most value comes from tracing where it is consumed.
- Next step for repository research: locate generator/consumer code under `sources/security/gnupg/regexp/` that parses this file and verify:
  - expected field indices,
  - Unicode version assumptions,
  - handling of decomposition and case-mapping columns,
  - fallback behavior on unknown/new code points.

### Chunk 2: `chunk-522dde846095-00002-of-00008`

## CHUNK Notes — `sources/security/gnupg/regexp/UnicodeData.txt` (bytes 262144–524288)

**Purpose**
- This is a raw Unicode Character Database table (`UnicodeData.txt`) used as canonical character metadata for Unicode-aware text/regex handling.
- The chunk covers many scripts/symbol blocks (for example: Canadian Syllabics, Ogham, Runic, Khmer, Mongolian, Greek Extended, General Punctuation, Arrows, Math Operators, Box Drawing, Geometric Shapes, Dingbats).

**Important symbols / configuration visible in this chunk**
- Records are semicolon-delimited UnicodeData entries, with fields like code point, character name, general category (`Lo`, `Mn`, `Po`, `Sm`, etc.), combining class, bidi class, decomposition mapping (`<compat>`, `<circle>`, etc.), numeric fields, mirrored flag, and simple case mappings.
- Case mapping fields are actively populated in this range (for example many Latin Extended/Greek entries include uppercase/lowercase links).
- Decomposition and compatibility mappings are common here, including composed Latin/Greek forms and compatibility symbols.
- Bidi/control-sensitive entries are present (`Cf` directionality controls, zero-width characters, joiners/non-joiners), which are security-relevant.
- Combining mark-heavy sections exist (`Mn`, `Me`, nonzero combining classes like 220/230), indicating normalization/ordering importance.

**Dependencies**
- Depends on Unicode standard data format stability; any parser must follow UnicodeData field ordering and semantics exactly.
- Likely consumed by GnuPG regex/text classification logic together with other Unicode property tables (not shown in this chunk).

**Integration role**
- Provides ground-truth character properties used to build internal lookup tables for categories, case behavior, decomposition/normalization-adjacent behavior, and regex character classes.
- Enables matching/classification beyond ASCII and across many scripts and symbol planes represented in this segment.

**Risks**
- Parsing risk: chunk starts/ends mid-line (`Lo;0;L...` at start, truncated entry at end), so chunk-only parsing would corrupt records.
- Version drift risk: if this file is stale relative to runtime expectations, category/case behavior can diverge from current Unicode.
- Security risk: bidi controls, zero-width characters, and confusable symbol sets can affect regex matching, filtering, or display assumptions.
- Normalization/casefold mismatch risk: composed/decomposed mappings and combining classes require consistent downstream normalization strategy.

**Study notes**
- Treat this file as generated authoritative data, not hand-edited logic.
- For research follow-up, inspect where GnuPG’s regexp code ingests this table and whether it applies normalization/casefolding before matching.
- Verify Unicode version pinning in repo docs/build scripts to assess reproducibility and upgrade impact.

### Chunk 3: `chunk-522dde846095-00003-of-00008`

## Chunk `chunk-522dde846095-00003-of-00008` (`sources/security/gnupg/regexp/UnicodeData.txt`)

- **Purpose**
  - This chunk is raw Unicode Character Database (UCD) data used as an authoritative mapping of code points to character properties.
  - It is data, not logic: semicolon-delimited records describing category, bidi class, decomposition, numeric values, case mappings, etc.

- **Important symbols / configuration in this chunk**
  - **Record format** matches `UnicodeData.txt`’s multi-field schema (e.g., code point, name, general category like `Lu/Ll/Lo/Sm/So`, combining class, bidi class, decomposition tags such as `<compat>`, numeric fields, mirroring flag, case mappings).
  - **Range markers** appear (e.g., `<... First>` / `<... Last>`) for large blocks, requiring range expansion by consumers.
  - **Coverage in this slice** is broad and heterogeneous: dingbats/arrows/math operators, braille, many script blocks (Glagolitic, Coptic, Georgian, Tifinagh, Ethiopic additions, CJK radicals/Kangxi/ideographic symbols, Hiragana/Katakana/Bopomofo/Hangul compatibility, Yi, Lisu, Vai, Cyrillic extended, Latin extended).
  - **Compatibility decompositions** (`<compat>`, `<circle>`, `<square>`, `<vertical>`, etc.) are frequent and important for normalization/canonicalization-aware processing.

- **Dependencies**
  - Depends on a parser that correctly handles:
    - semicolon field positions,
    - empty fields,
    - range records,
    - decomposition tags and sequences,
    - numeric/case mapping fields.
  - Usually consumed together with other Unicode-derived tables (not shown here) for complete regex/property behavior.

- **Integration role (in `gnupg/regexp`)**
  - Likely feeds generation/runtime lookup tables for Unicode-aware regex behavior (character classes, case-related matching, and property tests) in GnuPG’s regexp subsystem.

- **Risks**
  - **Chunk boundary risk:** this slice starts mid-record (`...SANS-SERIF DIGIT ONE`), so standalone parsing of this chunk would be invalid.
  - **Range handling errors:** misinterpreting `<First>/<Last>` records can create massive property gaps/overlaps.
  - **Normalization/case pitfalls:** ignoring compatibility decompositions or case mappings can break matching consistency.
  - **Unicode version drift:** behavior can change when this file is updated; generated tables must be version-locked.

- **Study notes**
  - Verify parser behavior on:
    - first/last range expansion,
    - combining marks (`Mn`) and combining class values,
    - mirrored/bracket-like symbols (`Ps/Pe`, bidi-sensitive chars),
    - compatibility forms (circled/squared/fullwidth-style entries).
  - For audits, sample-check transitions between major blocks and around range sentinels to catch off-by-one bugs.

### Chunk 4: `chunk-522dde846095-00004-of-00008`

### `sources/security/gnupg/regexp/UnicodeData.txt` (chunk `786432-1048576`, partial file)

- **Purpose**
  - This is Unicode Character Database (UCD) core data in `UnicodeData.txt` semicolon format, used to define per-code-point properties (general category, bidi class, combining class, decomposition, numeric values, case mappings).
  - In this chunk, coverage spans major ranges from extended Latin and many script blocks through Arabic presentation forms, half/fullwidth forms, and into SMP historic scripts.

- **Important symbols/configuration in this chunk**
  - **Case mappings**: many `Lu`/`Ll` pairs (e.g., Latin extended, Cherokee small letters, Deseret, Osage, Vithkuqi).
  - **Range sentinels**: `<..., First>` / `<..., Last>` entries (e.g., Hangul syllables, surrogate ranges, private-use ranges) requiring range expansion logic.
  - **Normalization-relevant data**:
    - Canonical/compatibility decompositions (`<compat>`, `<wide>`, `<narrow>`, `<vertical>`, etc.).
    - Combining marks (`Mn`) with nonzero canonical combining classes (e.g., 220/230).
  - **Bidi-sensitive data**:
    - Strong RTL classes (`R`, `AL`) across Hebrew/Arabic blocks and presentation forms.
    - Neutrals and separators affecting tokenization/rendering behavior.
  - **Special code points**:
    - `FEFF` (BOM / zero-width no-break space legacy meaning).
    - Variation selectors `FE00–FE0F`.
    - Surrogates `D800–DFFF` and private-use `E000–F8FF`.

- **Dependencies**
  - Depends on strict UCD field semantics and version consistency across Unicode data files.
  - Any consumer must parse semicolon fields exactly and distinguish canonical vs compatibility decomposition tags.
  - For complete casing behavior, this file alone may be insufficient (context-sensitive casing typically uses companion UCD files).

- **Integration role (repo context)**
  - In `security/gnupg/regexp`, this file is likely source data for generating Unicode-aware regex tables (character classes, case-insensitive matching, normalization-adjacent handling).
  - The chunk is data-only; integration risk is in downstream generators/parsers, not in executable logic here.

- **Risks**
  - Mis-handling `First/Last` ranges can drop or duplicate large intervals.
  - Treating compatibility decompositions as canonical can break matching/normalization assumptions.
  - Incorrect handling of Arabic/Hebrew presentation forms and bidi classes can cause regex/classification bugs.
  - Failing to exclude surrogates or private-use points where required can produce invalid matching behavior.
  - Parsing numeric fields/decomposition tags incorrectly can silently corrupt generated tables.

- **Study notes**
  - Useful mental model of columns:  
    `Code;Name;General_Category;Canonical_Combining_Class;Bidi_Class;Decomposition;Decimal;Digit;Numeric;Bidi_Mirrored;Unicode1Name;ISO_Comment;Upper;Lower;Title`
  - This chunk is rich in edge-case-heavy blocks: presentation forms, width variants, historic scripts, and combining marks; ideal for parser conformance tests.

### Chunk 5: `chunk-522dde846095-00005-of-00008`

### CHUNK Notes — `sources/security/gnupg/regexp/UnicodeData.txt` (`chunk-522dde846095-00005-of-00008`)

- **Purpose**: This chunk is a mid-file slice of Unicode character metadata used to classify code points for Unicode-aware processing (likely regex/property handling in GnuPG’s `regexp` component).
- **What it contains**: Code points roughly from `U+1092A` through `U+1331B`, covering many historic/complex scripts (for example Meroitic, Kharoshthi, Old Hungarian, Brahmi-derived scripts, Cuneiform, Egyptian Hieroglyphs, Cypro-Minoan).
- **Record format**: Semicolon-delimited `UnicodeData` rows with core fields: code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirrored flag, and simple case mappings.
- **Important symbols/properties seen**:
  - Categories: `Lo`, `Mn`, `Mc`, `No`, `Nd`, `Nl`, `Po`, `Cf`, `Sc`, `So`.
  - Bidi classes: `R`, `AL`, `L`, `AN`, `NSM`, `ON`, `ET`.
  - Combining classes frequently include `0`, `1`, `7`, `9`, `220`, `230`.
- **Notable semantics in this chunk**:
  - Extensive numeric semantics (`No`/`Nd`/`Nl`) including fractions (`1/2`, `1/3`, `11/12`) and large values.
  - Case mappings present for scripts with uppercase/lowercase pairs (for example Old Hungarian, Warang Citi).
  - Decomposition/composition hints appear on select entries (multi-code-point mappings).
- **Dependencies**: Any parser/generator that builds Unicode tables from `UnicodeData.txt`; downstream regex/property logic depends on these fields being parsed exactly by column position.
- **Integration role**: Supplies authoritative per-code-point properties for character classes, case handling, numeric properties, and script-sensitive behavior in Unicode regex matching.
- **Risks**:
  - **Version skew**: behavior changes if this file’s Unicode version differs from other Unicode-derived tables in the repo.
  - **Parser fragility**: incorrect handling of empty fields, fractions, or decomposition columns can silently corrupt tables.
  - **Supplementary-plane handling**: all these code points are non-BMP; UTF-16/surrogate bugs are a common failure mode.
  - **Chunk-boundary caution**: first visible line (`0;R;;;;;N;;;;;`) looks truncated/out-of-context, so line-level conclusions at boundaries should be treated carefully.
- **Study notes**:
  - Validate parser assumptions against the 15-field `UnicodeData` schema.
  - Cross-check this chunk with related Unicode property files (`Scripts`, `DerivedCoreProperties`, etc.) if regex behavior depends on more than general category/bidi/case.
  - Good test targets: combining marks (`Mn` with class `220/230`), RTL scripts (`R`/`AL`), and numeric fractions/large numerics.

### Chunk 6: `chunk-522dde846095-00006-of-00008`

### CHUNK Notes: `sources/security/gnupg/regexp/UnicodeData.txt` (`chunk-522dde846095-00006-of-00008`)

- **Purpose**: This chunk is part of the Unicode Character Database master table (`UnicodeData.txt`), providing per-code-point metadata used to derive regex-relevant Unicode properties (general categories, combining behavior, bidi class, numeric values, case mappings, and compatibility decompositions).
- **What this chunk covers**: Mostly supplementary-plane data, including large script/symbol blocks such as Egyptian/Anatolian hieroglyphs, Bamum, Mro, Tangsa, Bassa Vah, Pahawh Hmong, Medefaidrin, Miao, Tangut/Tangut components, Khitan Small Script, Nushu, Duployan, Znamenny/Byzantine/musical notation, counting/tally numerals, and start of Mathematical Alphanumeric Symbols.
- **Important symbols/configuration patterns**:  
  - `Lo`, `Mn`, `Mc`, `Cf`, `No`, `Nd`, `So`, `Po`, `Lu`, `Ll` categories appear heavily and are likely key to `\p{...}` class construction.  
  - Explicit range markers like `<Tangut Ideograph, First/Last>` and `<Tangut Ideograph Supplement, First/Last>` require expansion logic.  
  - Medefaidrin uppercase/lowercase pairs include explicit case mappings.  
  - Mathematical styled letters include `<font>` decomposition mappings to ASCII letters.
- **Dependencies**: Depends on UnicodeData field semantics (semicolon-delimited UCD format) and any local parser/generator that consumes this file for GnuPG regexp Unicode tables.
- **Integration role**: Feeds canonical Unicode property extraction for the regexp subsystem; this data chunk is especially important for non-BMP handling, script completeness, numeric-class behavior, combining marks, and case-aware matching.
- **Risks / gotchas**:  
  - Chunk boundaries split lines (`start` begins mid-record; `end` truncates mid-record), so chunk-wise parsing is unsafe without reassembly.  
  - Non-BMP code points require correct wide-code-point handling throughout parser/runtime.  
  - `Cf` format controls and many combining marks can cause subtle matching/normalization edge cases.  
  - `<font>` compatibility mappings can unintentionally collapse styled math letters if normalization/decomposition is applied.
- **Study notes**: Validate how the local regexp pipeline treats (1) range records, (2) combining classes (`ccc`) and bidi classes, (3) case mappings in supplementary planes, and (4) whether compatibility decompositions are used or ignored for property/class generation.

### Chunk 7: `chunk-522dde846095-00007-of-00008`

## `chunk-522dde846095-00007-of-00008` — `sources/security/gnupg/regexp/UnicodeData.txt`

- **Purpose**
  - This chunk is a semicolon-delimited slice of Unicode Character Database core data (`UnicodeData.txt`), likely vendored for regex/character-property handling in GnuPG’s regexp subsystem.
  - It defines per-codepoint metadata: name, general category, combining class, bidi class, decomposition mappings, numeric values, and case mappings.

- **Important symbols/configuration in this slice**
  - Large coverage of **Supplementary Multilingual Plane** and nearby ranges:
    - Mathematical alphanumeric symbols (`1D4xx`..`1D7xx`) with many `<font>` compatibility decompositions (e.g., styled letters/digits mapping to ASCII/Greek bases).
    - **SignWriting** blocks (`1D800+`, `1DA00+`) including many `So` symbols plus `Mn` combining marks (`NSM` bidi).
    - Newer script blocks and marks (Nyakeng Puachue Hmong, Toto, Wancho, Nag Mundari, Adlam, etc.).
    - Symbol-heavy ranges: Mahjong, domino, playing cards, enclosed alphanumerics/CJK, emoji/symbol ranges (`1F3xx`..`1F97x` in this excerpt).
  - Case mapping examples are visible (e.g., Adlam `Lu`/`Ll` paired mappings).
  - Numeric fields appear for many `Nd/No` entries (digits, historic number systems).

- **Dependencies**
  - Relies on strict Unicode UCD line format and semantics.
  - Any parser must correctly handle:
    - Hex codepoints beyond BMP.
    - Empty fields and optional mappings.
    - Compatibility tags (`<font>`, `<compat>`, `<square>`, `<circle>`, etc.).
    - Bidi classes (`L`, `R`, `AL`, `ON`, `NSM`, `EN`, ...).

- **Integration role**
  - Serves as authoritative raw data for building/validating regex Unicode classes, case behavior, and potentially normalization-related mappings used by security-sensitive text handling.

- **Risks**
  - **Version drift**: stale Unicode data can misclassify newer scripts/symbols.
  - **Security/confusable concerns**: compatibility/decomposition mappings and stylistic math letters can affect identifier/text matching expectations.
  - **Parser fragility**: this chunk starts/ends mid-stream (first line appears truncated; final line is cut), so line-boundary-safe ingestion is required.
  - **Bidi/combining complexity**: mishandling `NSM`, `AL/R`, and combining classes can produce incorrect matching or display-related edge cases.

- **Study notes**
  - Focus on how `<font>` and other compatibility decompositions are treated in regexp logic (used vs ignored).
  - Verify treatment of `Mn` combining marks in SignWriting and newer scripts.
  - Check whether emoji/symbol ranges are intentionally included/excluded in target regex character classes.
  - Confirm Unicode version alignment across all related tables/files in the repository.

### Chunk 8: `chunk-522dde846095-00008-of-00008`

## CHUNK Notes — `sources/security/gnupg/regexp/UnicodeData.txt` (chunk `chunk-522dde846095-00008-of-00008`)

### Purpose
This tail chunk is the high-plane end of `UnicodeData.txt` (Unicode Character Database core table).  
It provides canonical per-codepoint metadata used by Unicode-aware parsing/classification (e.g., regex char classes, category checks, normalization-related mapping inputs).

### Important symbols / configuration in this chunk
- **UCD row schema**: `CodePoint;Name;General_Category;Canonical_Combining_Class;Bidi_Class;Decomposition;Decimal;Digit;Numeric;Bidi_Mirrored;...`
- **Dense `So` symbol coverage**:
  - Emoji additions (`1F97B` onward), including people/objects/gestures.
  - Extended game/graphics symbols (large chess and xiangqi sets, block/box drawing variants, segmented digits `1FBF0..1FBF9` as `Nd`).
- **CJK range markers**:
  - `<CJK Ideograph Extension X, First/Last>` ranges (B..H in this chunk).
  - Large run of **CJK Compatibility Ideographs** (`2F800..2FA1D`) with decomposition mappings to unified ideographs.
- **Invisible/format controls**:
  - Tag characters `E0001`, `E0020..E007F` as `Cf` with bidi `BN`.
- **Variation Selectors Supplement**:
  - `E0100..E01EF` (`Mn`, `NSM`) variation selectors 17..256.
- **Private Use Area high planes**:
  - Plane 15: `F0000..FFFFD` (`Co`)
  - Plane 16: `100000..10FFFD` (`Co`)

### Dependencies
- Depends on consumers correctly implementing **UCD field semantics** and **range semantics** (`First/Last` pseudo-rows).
- Likely paired with other Unicode data files in the same subsystem (inference): category/property expansions, case mapping, and regex class generation steps.

### Integration role
- This chunk supplies critical classifications for supplementary planes, especially:
  - Symbol-heavy classes (`So`, `Nd`)
  - Format/control handling (`Cf`, `Mn`)
  - CJK compatibility and extension coverage
  - Private-use handling boundaries  
These directly affect regex behavior for `\w`/digit/symbol/custom class logic in Unicode mode.

### Risks
- **Range misinterpretation**: treating `<..., First/Last>` as literal entries instead of expanded intervals.
- **Invisible controls mishandling**: tag/variation selectors can cause spoofing or matching surprises if not explicitly filtered/normalized.
- **PUA assumptions**: private-use characters are undefined semantically; treating them as stable text classes can create portability/security issues.
- **Version drift**: emoji/symbol inventories evolve; stale tables can change matching outcomes across environments.

### Study notes
- Verify parser behavior for:
  - `First/Last` interval expansion.
  - Decomposition mappings in compatibility ideographs.
  - `Cf`/`Mn` treatment in regex tokenization and boundary logic.
- If auditing security-sensitive matching, prioritize tests around:
  - Variation selectors (`E0100+`)
  - Tag characters (`E0020+`)
  - Mixed visible+invisible symbol sequences.
