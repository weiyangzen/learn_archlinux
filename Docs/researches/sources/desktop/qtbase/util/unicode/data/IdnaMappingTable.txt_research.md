# Research: sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt/chunk-ee400824d4ac-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt/chunk-ee400824d4ac-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt/chunk-ee400824d4ac-00003-of-00004_research.md` |
| 4 | 786432-787378 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt/chunk-ee400824d4ac-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ee400824d4ac-00001-of-00004`

## `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `ee400824d4ac-00001-of-00004`)

**Purpose**
- Canonical data table for Unicode IDNA preprocessing per **UTS #46** (header says Unicode **17.0.0**, dated **2025-07-25**).
- Defines per-code-point/range handling for domain-name preprocessing: what is accepted, rejected, ignored, or remapped before IDNA validation/ASCII conversion.

**Important symbols / configuration in this chunk**
- Record shape: `codepoint_or_range ; status ; mapping ; optional_flag # unicode_age name`.
- Core statuses seen: `valid`, `mapped`, `deviation`, `disallowed`, `ignored`.
- `mapped` often performs case-folding/compatibility decomposition (many uppercase→lowercase mappings, multi-code-point expansions like ligatures/fractions/symbols).
- `deviation` entries exist (e.g., final sigma / sharp s patterns), which are operationally important for UTS #46 behavior modes.
- Informative flags appear in a fourth field (`NV8`, `XV8`) on some `valid` entries, indicating IDNA2008 compatibility metadata.
- Chunk coverage is broad: starts at `U+0000` and reaches `U+2E1B`, spanning Latin, Greek, Cyrillic, Armenian, Semitic/Indic scripts, symbols, arrows/math blocks, etc.

**Dependencies**
- Normatively tied to Unicode TR46/UTS #46 data semantics and Unicode versioning.
- Functionally depends on a consumer/parser that understands:
  - hex code points and ranges,
  - semicolon-delimited fields,
  - optional mapping sequences (1..N code points),
  - comments/Unicode version annotations.

**Integration role (in repo context)**
- Located under `qtbase/util/unicode/data`, so this appears to be an input data source for Qt Unicode/IDNA preprocessing tables (likely build-time generated artifacts or runtime lookup tables).
- Acts as policy data, not algorithm code: correctness depends on faithful ingestion by generation/parsing tooling elsewhere in the tree.

**Risks / failure modes**
- Parser bugs around ranges, empty mapping field, or optional `NV8/XV8` field can silently corrupt behavior.
- Incorrect handling of `ignored` and multi-code-point `mapped` entries can cause label normalization mismatches.
- Mishandled `deviation` status can produce transitional/non-transitional inconsistencies.
- Unicode version drift (table vs consuming code assumptions) can create acceptance/rejection regressions across releases.

**Study notes**
- This file is authoritative and large; auditing should focus on **status semantics** and **consumer conformance**, not manual per-line correctness.
- For later chunks, track whether statuses like `disallowed_STD3_*` appear and how they are represented, since they impact strict STD3 behavior.
- Useful verification strategy: diff generated internal tables against this source version and run IDNA conformance tests for representative edge cases (deviation, ignored, multi-char mappings).

### Chunk 2: `chunk-ee400824d4ac-00002-of-00004`

## `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `ee400824d4ac-00002-of-00004`)

### Purpose
This chunk is a large middle slice of Qt’s IDNA mapping data table: per-code-point rules for Unicode-to-IDNA preprocessing (status + optional replacement mapping). It primarily covers East Asian compatibility blocks, Arabic presentation forms/ligatures, fullwidth/halfwidth forms, and many SMP script ranges.

### Important symbols / configuration in this chunk
- Record shape is consistently `codepoint-or-range ; status ; mapping ; optional-flag # version + name`.
- Observed statuses in this slice: `valid`, `mapped`, `disallowed`, `ignored`.
- `NV8` appears as a recurring optional flag field on many `valid` entries.
- `mapped` entries include:
  - Case folding (e.g., many capital letters -> lowercase).
  - Compatibility decomposition (e.g., circled/parenthesized/fullwidth/presentation forms -> base sequences).
  - Multi-codepoint outputs (including non-BMP targets and space-prefixed sequences).
- `disallowed` is heavily used for:
  - Reserved ranges (`<reserved-...>`).
  - Surrogates (`D800..DFFF`), private-use (`E000..F8FF`), noncharacters (`FDD0..FDEF`, `FFFE..FFFF`), replacement/object replacement, etc.
- `ignored` appears for specific formatting code points (e.g., variation selectors, BOM, some fillers).

### Dependencies
- Depends on Unicode code point assignments and version annotations embedded in comments.
- Depends on parser correctness for:
  - Ranges (`XXXX..YYYY`)
  - Variable-length mapping sequences
  - Optional 4th field (`NV8`) and comment metadata.
- This chunk alone shows no executable logic; it is data consumed by generator/runtime IDNA logic elsewhere.

### Integration role
- Acts as authoritative normalization/policy input for domain-label processing:
  - Decide accept/reject (`valid`/`disallowed`)
  - Canonicalize (`mapped`)
  - Remove ignorable code points (`ignored`)
- Critical for consistent internationalized domain handling across scripts and compatibility glyphs.

### Risks
- Parser bugs can silently corrupt behavior (especially multi-codepoint mappings and optional fields).
- Security risk if compatibility/presentation forms are mishandled (spoofing/confusable surface increases).
- Unicode table updates can shift dispositions/mappings; stale table vs runtime expectations can cause behavioral drift.
- Non-BMP mappings and huge range coverage require robust test coverage for boundary cases.

### Study notes
- High-signal regions in this chunk:
  - `2F00..2FD5` (Kangxi radicals mapped to unified ideographs)
  - `F900..FAFF` (CJK compatibility ideographs)
  - `FB00..FEFF` (ligatures, Arabic presentation forms, variation selectors/BOM)
  - `FF01..FFEE` (fullwidth/halfwidth normalization)
- For follow-up validation, focus on representative paths:
  - one-to-one map, one-to-many map, ignored removal, disallowed rejection, and reserved-range boundaries.

### Chunk 3: `chunk-ee400824d4ac-00003-of-00004`

## `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `00003/00004`)

- **Purpose (from this chunk):** Defines IDNA disposition/mapping rules for a large span of supplementary-plane code points (roughly `10B60` through `E0001` in this excerpt), including script letters, symbols, emoji, CJK extensions, compatibility ideographs, and noncharacters.

- **Important symbols/configuration in the data format:**
  - `range/status` form: `XXXX..YYYY ; <status> [; mapping] [; ; NV8]`.
  - **Statuses seen:** `valid`, `mapped`, `disallowed`, `ignored`.
  - **`mapped` entries** normalize characters to canonical targets (often lowercase/base forms or compatibility decompositions), including multi-code-point outputs.
  - **`NV8` marker** appears on many symbol/emoji/punctuation blocks.
  - Comments carry Unicode version provenance (`# 5.2`, `# 17.0`, etc.) and block names.

- **Notable content patterns in this chunk:**
  - Many newly encoded or historic scripts are explicitly partitioned into `valid` vs reserved `disallowed` ranges.
  - Strong case-folding style mappings for non-Latin scripts (examples include Old Hungarian, Garay, Warang Citi, Medefaidrin, Beria Erfe, Adlam).
  - Very large compatibility mappings for:
    - Mathematical alphanumeric symbols to ASCII/Greek base letters and digits.
    - Arabic mathematical alphabetic symbols to base Arabic letters.
    - Enclosed/ornamental letters/digits and squared/circled forms to plain text equivalents.
    - CJK compatibility ideographs (`2F800+`) to unified ideographs.
  - Emoji/symbol blocks (`1F300+`, `1FA00+`, etc.) are predominantly `valid` (many tagged `NV8`), with reserved gaps `disallowed`.
  - Plane-edge noncharacters (`...FFFE`, `...FFFF`) are consistently `disallowed`.

- **Dependencies and integration role:**
  - This file is a **data source** for Unicode/IDNA processing in Qt’s unicode tooling (`qtbase/util/unicode` path context).
  - Downstream parsers/generators must consume range rules, statuses, and mappings exactly; outputs likely feed runtime IDNA acceptance/normalization behavior.

- **Risks / things to watch:**
  - **Parser correctness risk:** mixed record shapes (`mapped` with 1+ target code points, `ignored`, optional `NV8` field).
  - **Security/behavior risk:** broad compatibility mappings (math/enclosed forms → plain letters/digits) can affect spoof/confusable handling if upstream logic assumes visual distinctness.
  - **Version-skew risk:** entries span old to very new Unicode versions (up to `17.0` in this chunk); generator/runtime mismatch can cause inconsistent IDNA results.
  - **Chunk boundary risk:** excerpt ends mid-stream (`E0001 ; disallowed ...`), so final file-level conclusions need remaining chunk context.

- **Study notes for follow-up:**
  - Confirm how Qt’s parser interprets `NV8` and `ignored` versus `valid/disallowed/mapped`.
  - Trace where generated tables are consumed in IDNA/URL code paths.
  - Validate handling of multi-code-point mappings and reserved-range defaults at boundaries.

### Chunk 4: `chunk-ee400824d4ac-00004-of-00004`

### `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `...00004-of-00004`)

**Purpose**
- This tail chunk defines IDNA handling classes for high-plane Unicode ranges near the end of scalar space, then closes with a full-count sanity line (`# Total code points: 1114112`).

**Important symbols / configuration in this chunk**
- Mapping status values used here:
  - `disallowed`: most ranges in this excerpt.
  - `ignored`: only `E0100..E01EF` (Variation Selector-17..256).
- Notable ranges:
  - Tag-related code points (`E0020..E007F`) are `disallowed`.
  - Supplementary variation selectors (`E0100..E01EF`) are `ignored`.
  - Private-use planes and noncharacters (`F0000..10FFFF` subsets) are `disallowed`.
- Comment metadata encodes Unicode version/origin hints (`# 2.0`, `# 3.1`, `# 4.0`, `# NA`) and descriptive names.

**Dependencies**
- Depends on consumers that parse this table format (`range ; status # metadata`).
- Semantics depend on Unicode code point taxonomy (private-use, noncharacters, tag chars, variation selectors).

**Integration role**
- Acts as authoritative policy data for IDNA normalization/validation logic in the Unicode tooling path of Qt (`util/unicode/data`), specifically for rejecting or dropping non-domain-safe code points in supplementary planes.

**Risks**
- Misinterpreting `ignored` vs `disallowed` can change label processing behavior.
- Unicode/version drift: if upstream IDNA/Unicode data changes, stale table data can cause interoperability or security inconsistencies.
- Off-by-one/range parse bugs are high-impact here because ranges are very large and boundary-heavy (`...FFFE`, `...FFFF`).

**Study notes**
- This chunk appears to be the file terminus and provides a coverage checksum (`1114112` = full Unicode scalar range size including surrogates/code space accounting used by this dataset).
- Useful verification point: parser should ensure contiguous policy coverage across the entire code space and preserve exact range boundaries/comments.
