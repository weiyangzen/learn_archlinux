# Research: sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt/chunk-f5d6c0169a55-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt/chunk-f5d6c0169a55-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt/chunk-f5d6c0169a55-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt/chunk-f5d6c0169a55-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt/chunk-f5d6c0169a55-00005-of-00006_research.md` |
| 6 | 1310720-1377582 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt/chunk-f5d6c0169a55-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f5d6c0169a55-00001-of-00006`

### `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (chunk `chunk-f5d6c0169a55-00001-of-00006`)

- **Purpose**: Machine-readable Unicode 17.0.0 derived normalization/casefold property data, used to drive normalization and loose-matching behavior (not algorithm code itself).

- **Key symbols and structure**:
  - `FC_NFKC_Closure` (deprecated): closure mappings after repeated `NFKC(CaseFold(...))`.
  - `Full_Composition_Exclusion`: code points excluded from canonical composition (NFC).
  - `NFD_QC`, `NFC_QC`, `NFKD_QC`, `NFKC_QC`: quick-check properties with values `Y` (implicit via `@missing`), `N`, `M`.
  - `Expands_On_NFD/NFC/NFKD/NFKC` (deprecated): characters whose normalized form length differs from 1.
  - `NFKC_CF`: explicit compatibility+casefold mappings; supports 1:1, 1:many, and deletion (empty mapping, e.g., `00AD`).
  - File grammar is stable UCD style: `range_or_cp ; property ; value # metadata`, with totals and `@missing` defaults.

- **Dependencies indicated in-file**:
  - Unicode Character Database derivations, especially `CaseFolding.txt`, decomposition/composition data.
  - Normative references: UAX #15 (Normalization) and UAX #44/TR44 (UCD format/semantics).

- **Integration role (repo context)**:
  - Located under Qt’s Unicode data path; likely an input artifact for table/code generation in Qt text/Unicode tooling.
  - This chunk is declarative data only; behavior depends on downstream generators/parsers.

- **Risks / caveats**:
  - Deprecated properties are present; consumers should avoid building new logic on them.
  - Quick-check `M` (“Maybe”) must not be treated as normalized.
  - In-file warnings note per-character expansion is insufficient for full string normalization correctness.
  - Unicode version pinning (`17.0.0`) can cause behavior drift vs older/newer runtime expectations.
  - This is a partial chunk; `NFKC_CF` mapping is cut mid-table, so no completeness assumptions should be made yet.

- **Study notes**:
  - `Full_Composition_Exclusion` and `NFC_QC=No` sections align conceptually; both gate NFC fast/compose behavior.
  - `NFKD/NFKC_QC=No` are much larger than canonical forms due to compatibility characters (presentation forms, enclosed alnum, fullwidth/halfwidth, math alphabets, etc.).
  - `NFKC_CF` is especially security/identifier-relevant because it folds case + compatibility + default-ignorables, and can delete/expand code points.

### Chunk 2: `chunk-f5d6c0169a55-00002-of-00006`

## CHUNK Notes — `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (bytes 262144–524288)

### Purpose
This chunk is a large segment of **`NFKC_CF`** mappings (Normalization Form KC + CaseFold). It defines how many Unicode code points normalize/casefold into canonical comparison forms, often ASCII-ish or lowercase/multi-codepoint sequences.

### Important symbols / data format
- Record shape: `codepoint-or-range ; NFKC_CF; mapping ; # category/name`
- `NFKC_CF` is the key property in this chunk.
- Left side can be single code points (`1E9E`) or ranges (`2000..200A`).
- Right side can be:
  - empty (maps to nothing / removed in fold context, e.g. many `Cf`)
  - single code point
  - multi-codepoint expansions (`1E9E -> 0073 0073`, ligatures, compatibility forms).
- Comments carry Unicode general class hints (`L&`, `Lo`, `Mn`, `Cf`, `So`, etc.) and names.

### What this chunk mainly covers
- Massive script casefold blocks: Cyrillic, Armenian, Georgian, Latin extended, Greek extended, Cherokee, Coptic, Glagolitic.
- Compatibility decomposition-heavy areas:
  - enclosed/circled forms, squared units, Roman numerals, telegraph/date symbols
  - spaces/punctuation compatibility (`2000..200A -> 0020`, ellipsis/dot leaders, primes)
  - Hangul compatibility jamo mappings
  - CJK compatibility ideographs (`F900..FAxx`)
  - Arabic presentation forms and ligatures (`FBxx`, `FCxx`, `FDxx`) mapped to base letters/sequences.

### Dependencies
- Depends on Unicode normalization/casefold semantics (UAX #15 + Unicode data model).
- Intended to be consumed by a Unicode data parser/generator in Qt’s unicode tooling pipeline, not hand-maintained logic.

### Integration role
- Serves as authoritative input data for normalization/casefold tables used at runtime for text comparison, search/indexing, identifier handling, and canonicalization behavior across scripts.

### Risks / gotchas
- **Many-to-many mappings**: assuming 1:1 character transform will break.
- **Length-changing folds**: can alter string length/order-sensitive logic.
- **Removals/ignorable chars** (`Cf` empty mappings) can affect security, tokenization, and cursor/index math.
- **Compatibility flattening** (enclosed/squared/ligature forms) can collapse visually distinct text.
- **Version drift**: Unicode updates can change mappings; stale generated tables cause inconsistent behavior.

### Study notes
- Treat this as generated reference data; verify parser handles:
  - ranges,
  - empty mappings,
  - multi-codepoint outputs,
  - supplementary-plane code points.
- For downstream audits, high-value test cases are in this chunk: Greek extended folds, `1E9E`, compatibility spaces, Arabic presentation ligatures, and CJK compatibility ideographs.

### Chunk 3: `chunk-f5d6c0169a55-00003-of-00006`

## CHUNK: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (bytes 524288–786432)

**Purpose**
- This chunk is a data table for derived Unicode normalization mappings, primarily `NFKC_CF` (NFKC casefold-style compatibility mapping), then the beginning of `NFKC_SCF` (NFKC Simple Casefold).
- It encodes how code points are reduced to canonical comparison forms for loose matching, identifiers, and normalization pipelines.

**Important symbols/configuration in this chunk**
- Record format: `CODEPOINT_OR_RANGE ; PROPERTY ; MAPPING # category name`.
- `NFKC_CF` dominates most of this chunk:
  - Arabic presentation forms and ligatures map to base Arabic sequences.
  - Vertical/small/fullwidth/halfwidth compatibility forms map to standard ASCII/CJK equivalents.
  - Mathematical alphanumeric symbols map to plain Latin/Greek letters/digits.
  - Many enclosed/squared/circled forms map to plain text sequences.
  - CJK compatibility ideographs map to unified ideographs.
  - Default-ignorable/control-like entries often map to empty (e.g., soft hyphen, tags, reserved-format ranges).
- Section switch appears near the end:
  - `# Derived Property: NFKC_Simple_Casefold (NFKC_SCF)`.
  - Includes explicit construction note: iterative NFKC + simple casefold + removal of default ignorables, with warning to apply NFC on resulting strings.
  - Starts with uppercase-to-lowercase mappings (Latin, Greek, Cyrillic, etc.) plus compatibility decompositions.

**Dependencies**
- Depends on Unicode Character Database semantics and derived-property generation rules.
- Tied to Unicode normalization/casefold definitions referenced in the file comments (TR44/UCD process assumptions).
- Downstream tooling must parse ranges, empty mappings, multi-code-point expansions, and property section boundaries.

**Integration role**
- Serves as authoritative input data for Qt’s Unicode tables/code generation under `qtbase/util/unicode`.
- Feeds runtime behavior for case-insensitive/compatibility-insensitive comparisons, identifier normalization, search-like matching, and text canonicalization logic.

**Risks**
- Over-normalization risk: stylistic distinctions (fullwidth, math alphabets, enclosed forms) collapse, which can be undesirable for rendering-preserving workflows.
- Security/spoofing complexity: compatibility folding reduces variance but can also create many-to-one collisions.
- Data-version sensitivity: any Unicode version bump can change mappings and behavior across the stack.
- String-level correctness risk if consumers ignore the note about post-mapping NFC and iterative stabilization.

**Study notes**
- Treat `NFKC_CF` and `NFKC_SCF` as different but related transforms; do not substitute one for the other without checking call-site intent.
- Pay attention to empty mappings and multi-code-point outputs; both are common here and materially affect token length/indexing.
- This chunk is mid-file and partial: it captures large compatibility blocks plus the start of `NFKC_SCF`, not the full property table.

### Chunk 4: `chunk-f5d6c0169a55-00004-of-00006`

### CHUNK: `DerivedNormalizationProps.txt` (chunk-f5d6c0169a55-00004-of-00006)

**Purpose**
- This chunk is a large segment of `NFKC_SCF` mappings in Unicode derived normalization data.
- It defines how many compatibility/presentation/case variants normalize into canonicalized sequences (often lowercase/base forms, sometimes multi-codepoint expansions).

**Important symbols / data format**
- Record shape: `source ; NFKC_SCF; target # category name`.
- `source` can be a single code point or range (`XXXX..YYYY`).
- `target` can be empty, one code point, or multi-codepoint sequence.
- Comments embed general category tags (`L&`, `Lo`, `Cf`, `So`, etc.) and Unicode character names.

**What this chunk covers**
- Extensive script case/compat mappings: Cyrillic, Armenian, Georgian (incl. Mtavruli), Greek, Latin extended, Glagolitic, Coptic, Cherokee.
- Compatibility symbols and enclosed forms: superscripts/subscripts, circled/parenthesized numbers/letters, Roman numerals, unit squares, telegraph/date/time symbols.
- East Asian compatibility blocks: Kangxi radicals, CJK compatibility ideographs (`F900+`), Hangul compatibility jamo and enclosed Hangul/ideographic forms.
- Arabic presentation forms (`FB50` onward): isolated/final/initial/medial forms and ligatures mapped to base Arabic sequences.
- Punctuation/space compatibility normalizations (e.g., variant spaces -> `0020`, ellipsis -> repeated `002E`).

**Dependencies / integration role**
- Depends on Unicode normalization + casefold semantics and strict UCD text parsing.
- In Qt context, this file is typically consumed by Unicode table-generation tooling under `qtbase/util/unicode`, then used by runtime text normalization/case-insensitive processing paths.

**Risks and edge cases**
- Multi-codepoint expansions change string length and indexing assumptions.
- Empty targets and control/format characters (`Cf`) can be mishandled if parser treats missing target incorrectly.
- Some mappings prepend space + combining marks (e.g., certain Greek marks), easy to lose in naive trimming.
- Non-BMP targets exist (`242EE`, `2284A`, etc.); parser/storage must handle full Unicode range.
- This is a partial chunk: first/last entries are boundary-cut, and the tail is truncated (`FDB7 ... WITH Y`), so no completeness assumptions for this segment alone.

**Study notes**
- Validate parser behavior for: ranges, empty targets, multi-codepoint targets, and comments.
- Compare this chunk with adjacent chunks before deriving any per-block completeness metrics.
- If generating tables, add tests for Arabic presentation ligatures, CJK compatibility ideographs, and enclosed/squared symbol decompositions.

### Chunk 5: `chunk-f5d6c0169a55-00005-of-00006`

## CHUNK: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (chunk-f5d6c0169a55-00005-of-00006)

- **Purpose:** This chunk is Unicode derived-property data used for normalization/casefold behavior, primarily the tail of `NFKC_SCF` mappings and the start of `Changes_When_NFKC_Casefolded (CWKCF)`.
- **What this part contains:**  
  - Large explicit `NFKC_SCF` mappings from compatibility/presentation characters to normalized lowercase-compatible sequences.  
  - A transition marker (`# Total code points: 10545`) ending that derived set.  
  - Beginning of CWKCF listing characters where `cp != NFKC_Casefold(cp)`.

- **Important symbols/config structure:**  
  - Record shape: `codepoint_or_range ; Property ; mapping # category name`.  
  - **`NFKC_SCF`**: normalized compatibility + simple casefold target sequence (can be empty or multi-codepoint).  
  - **`Changes_When_NFKC_Casefolded`**: boolean-like derived membership list.  
  - Range notation (`A..B`) and category tags (`L&`, `Lo`, `Cf`, `Mn`, etc.) are key for parsers/generators.

- **Notable data themes in this chunk:**  
  - Arabic presentation forms/ligatures (`FE70..FEFC`, `FDF*`, `1EE**`) map to base Arabic sequences.  
  - Fullwidth/halfwidth compatibility forms (`FF**`) map to ASCII/Katakana/Hangul base forms.  
  - Mathematical alphanumeric symbols (`1D400+`) collapse to plain Latin/Greek/digits.  
  - CJK compatibility ideographs (`2F800..2FA1D`) map to unified ideographs.  
  - Variation selectors/tags/reserved blocks appear with empty mappings, relevant for stability checks.
  - CWKCF starts with major uppercase/case-sensitive and compatibility-sensitive ranges (Latin/Greek/Cyrillic/Armenian/etc.).

- **Dependencies:**  
  - Depends on Unicode Character Database derivation conventions and versioned Unicode property definitions.  
  - Consumed by Qt Unicode tooling/runtime normalization/casefold logic (via generated tables).

- **Integration role:**  
  - Provides canonical source data that drives generated normalization/casefold tables, ensuring text equivalence, search/matching behavior, and identifier/string comparison consistency across scripts.

- **Risks:**  
  - Version drift with Unicode upstream can silently change normalization outcomes.  
  - Compatibility folding can collapse visually distinct symbols (security/spoofing and semantic-loss risk).  
  - Multi-codepoint expansions increase complexity for indexing, cursoring, and length assumptions.  
  - Mishandling `Cf/Mn` and selector/tag code points can break round-tripping or filtering.

- **Study notes:**  
  - Treat this as **data authority**, not hand-edited logic.  
  - Verify parser handles empty mappings, long expansions, and large ranges correctly.  
  - When auditing behavior changes, diff by Unicode version and focus on high-impact blocks here (`FF**`, `1D***`, `2F8**`, `1EE**`, CWKCF capitals).

### Chunk 6: `chunk-f5d6c0169a55-00006-of-00006`

## CHUNK: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (`chunk-f5d6c0169a55-00006-of-00006`)

### Purpose
This chunk is the tail of the Unicode derived-property dataset for `Changes_When_NFKC_Casefolded`: code points that change under NFKC + casefold. It is data (not executable logic) used to drive normalization/casefold behavior.

### Important symbols / configuration
- Property key: `Changes_When_NFKC_Casefolded`.
- Record format:  
  `CODEPOINT_OR_RANGE ; PROPERTY # General_Category  NAME/RANGE_NAME`
- Mixed singletons and ranges (e.g., `1E00`, `FF21..FF3A`).
- Ends with summary metadata:
  - `# Total code points: 10583`
  - `# EOF`
- Chunk starts mid-stream (`LETTER SMALL THETA`), indicating boundary continuation from prior chunk.

### What this chunk covers (notable content)
- Large uppercase/compatibility-heavy ranges across many scripts:
  - Latin extended/case variants, Greek polytonic, Cyrillic, Cherokee, Adlam, Deseret, Old Hungarian, etc.
- Compatibility and presentation forms:
  - Fullwidth/halfwidth forms (`FF00` block), Arabic presentation forms (`FB..FE` ranges), CJK compatibility ideographs (`F900..`, `2F800..`).
- Math/styled alphabets and digits (`1D400..1D7FF`).
- Spacing/format/control-like entries (e.g., zero-width chars, isolates, tags, variation selectors).
- Includes some reserved code points marked `Cn` where property membership is still listed.

### Dependencies
- Depends on Unicode Character Database conventions and versioned property definitions.
- Consumed by Qt Unicode tooling/tables in `qtbase/util/unicode` (generation/parsing pipeline), then by runtime text processing that relies on normalization/casefold correctness.

### Integration role
This file is an authoritative input table: downstream generators likely compile it into compact lookup tables/tries/bitsets used by normalization and case-insensitive matching logic. Incorrect parsing here propagates to all text handling that uses NFKC casefold semantics.

### Risks
- Parser fragility:
  - Must handle ranges, singletons, comments, and category/name tails correctly.
  - Must tolerate chunk/file boundaries (start line here is partial context).
- Unicode-version drift:
  - Regeneration mismatches can cause silent behavior changes.
- Security/canonicalization risk:
  - NFKC-casefold differences affect identifier comparison, filtering, and spoof-resistance.
- Reserved code point handling:
  - `Cn` entries require intentional behavior in generators (not accidental rejection).

### Study notes
- Verify generator logic against:
  - Range expansion correctness.
  - Stable handling of `Cf/Mn/Cn` entries in this property.
  - Final count consistency (`10583`) as a regression check.
- Focus review/tests on high-impact blocks in this chunk:
  - Fullwidth/halfwidth mappings.
  - Arabic presentation/ligature ranges.
  - Mathematical alphanumeric symbols.
  - Tag/variation selector ranges.
