# Research: sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt/chunk-0e183883476d-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt/chunk-0e183883476d-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt/chunk-0e183883476d-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt/chunk-0e183883476d-00004-of-00005_research.md` |
| 5 | 1048576-1134783 | `Docs/researches/chunks/sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt/chunk-0e183883476d-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0e183883476d-00001-of-00005`

### `DerivedCoreProperties.txt` (chunk `0e183883476d-00001-of-00005`)

- **Purpose**
  - Machine-readable Unicode derived property table (Unicode 17.0.0, dated 2025-07-30) used to classify code points by semantic properties (notably `Math`, `Alphabetic`, `Lowercase`, `Uppercase`, `Cased`, `Case_Ignorable` in this chunk).
  - Format is optimized for generators/parsers: code point or range, property name, source general category, count, and human-readable names.

- **Important symbols/configuration in this chunk**
  - Header metadata: file/version/date/license + UAX #44 reference.
  - Property derivation rules are explicit, e.g.:
    - `Math` from `Sm + Other_Math`
    - `Alphabetic` from `Uppercase + Lowercase + Lt + Lm + Lo + Nl + Other_Alphabetic`
    - `Lowercase` from `Ll + Other_Lowercase`
    - `Uppercase` from `Lu + Other_Uppercase`
    - `Cased` and `Case_Ignorable` follow Unicode definitions D135/D136.
  - Per-property totals appear in-file (seen here): `Math` 2322, `Alphabetic` 147421, `Lowercase` 2595, `Uppercase` 2006, `Cased` 4632.

- **Dependencies**
  - Depends on Unicode Character Database source data and Unicode’s derivation rules (UAX #44).
  - Depends on consumer tooling that parses this exact line grammar (`range ; Property # GC [count] comment`).

- **Integration role (from path/context)**
  - Under `glibc/localedata/unicode-gen`, this is an input dataset for locale/character-property generation in glibc-related Unicode processing.
  - Likely feeds generated tables used by classification/case behavior in libc/locale tooling (inference from location and file type).

- **Risks / gotchas**
  - **Version skew risk**: moving to Unicode 17 can change classification behavior vs earlier tables.
  - **Parser fragility**: consumers must handle singletons/ranges, comments, and very large ranges correctly.
  - **Semantic overlap**: properties are not mutually exclusive (e.g., many math alphanumerics are also alphabetic/cased); downstream logic must not assume exclusivity.
  - **Chunk limitation**: this is a partial view; `Case_Ignorable` is truncated mid-property, so no end-of-file conclusions should be drawn yet.

- **Study notes**
  - Treat this as authoritative property truth, not hand-edited config.
  - For debugging behavior changes, compare property totals/ranges across Unicode versions first.
  - Focus on high-impact properties here:
    - `Alphabetic` for identifier/token classes.
    - `Lowercase`/`Uppercase`/`Cased` for case mapping logic.
    - `Case_Ignorable` for casing edge cases (marks/modifiers/format chars).
    - `Math` for symbol classification and lexical filtering.

### Chunk 2: `chunk-0e183883476d-00002-of-00005`

## CHUNK Notes: `sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt` (bytes 262144–524288)

### Scope in this chunk
Partial middle section of `DerivedCoreProperties.txt`, covering:
- Tail of `Case_Ignorable` (ending with `# Total code points: 2794`)
- Full/near-full large sections for:
  - `Changes_When_Lowercased` (CWL, total 1488)
  - `Changes_When_Uppercased` (CWU, total 1580)
  - `Changes_When_Titlecased` (CWT, total 1507)
  - `Changes_When_Casefolded` (CWCF, total 1561)
  - Start of `Changes_When_Casemapped` (CWCM), truncated at chunk end

### Purpose
This file is a generated Unicode derived-property table used to mark code points whose normalized forms change under case operations (lower/upper/title/casefold) and which are case-ignorable. It is data for text classification/mapping, not executable logic.

### Important symbols/configuration
- Line schema: `CODEPOINT_OR_RANGE ; PROPERTY # GC [count] NAME...`
- Property blocks visible here:
  - `Case_Ignorable`
  - `Changes_When_Lowercased` (CWL)
  - `Changes_When_Uppercased` (CWU)
  - `Changes_When_Titlecased` (CWT)
  - `Changes_When_Casefolded` (CWCF)
  - `Changes_When_Casemapped` (CWCM; defined as CWL or CWT or CWU)
- Each block includes an explicit `# Total code points:` summary.
- Notable high-impact ranges in this chunk:
  - Variation selectors (`FE00..FE0F`, `E0100..E01EF`)
  - Tag characters (`E0020..E007F`)
  - Emoji skin-tone modifiers (`1F3FB..1F3FF`)
  - Extensive cross-script case data (Latin, Greek, Cyrillic, Armenian, Georgian, Cherokee, etc.)

### Dependencies and integration role
- Depends on Unicode Character Database derivations and default case algorithms (`toNFD`, `toLowercase`, `toUppercase`, `toTitlecase`, `toCasefold`) as described in comments.
- In glibc’s localedata/unicode generation flow, this acts as authoritative input for Unicode-aware classification and case behavior used by libc text/locale facilities.

### Risks
- Chunk is partial; CWCM block is cut off, so totals/ranges there are incomplete in this view.
- Any parser relying on contiguous ranges or complete property sections must handle chunk boundaries safely.
- Unicode version drift/regeneration mismatch can cause behavior changes in case-insensitive matching and normalization-sensitive logic.
- Special symbols (e.g., Kelvin sign, Ohm sign, final sigma behavior, ligatures) can surprise simplistic ASCII-centric case logic.

### Study notes
- Treat this as declarative truth data; correctness comes from Unicode version and generator pipeline, not manual edits.
- For audits, compare CWL/CWU/CWT/CWCF overlap to find where lowercase/uppercase/titlecase/fold diverge.
- Pay special attention to compatibility-like symbols and script-specific edge cases when validating casefolded comparisons.

### Chunk 3: `chunk-0e183883476d-00003-of-00005`

## `DerivedCoreProperties.txt` (chunk `00003/00005`)

### Purpose
- This chunk is Unicode derived-property data, not executable code.
- It defines large portions of identifier-related properties used by Unicode-aware tooling:
  - `ID_Start`
  - `ID_Continue`
  - `XID_Start`
  - `XID_Continue` (begins here but chunk ends mid-section)
- It also includes the tail of `Changes_When_Casemapped`.

### Important symbols / configuration
- Record format is range/property metadata, e.g. `XXXX..YYYY ; PROPERTY # General_Category [count] name..name`.
- In-file normative references:
  - UAX #31 (identifier syntax)
  - UAX #15 (NFKx closure rules for `XID_*`)
- Notable totals present in this chunk:
  - `ID_Start`: **145,916**
  - `ID_Continue`: **149,240**
  - `XID_Start`: **145,893**
- `XID_Start` is slightly smaller than `ID_Start` (NFKx-closure adjustment effect).

### Dependencies
- Depends on Unicode Character Database derivations and Unicode normalization/case-mapping rules.
- Depends conceptually on `Pattern_Syntax` / `Pattern_White_Space` exclusions and `Other_ID_*` inclusions (as documented in headers).

### Integration role (repo context)
- Located under `glibc/localedata/unicode-gen`, so this acts as source input for Unicode table generation in glibc’s locale/unicode pipeline.
- Identifier and case-mapping properties here are likely consumed by generator scripts/tables rather than edited manually.

### Risks / gotchas
- Chunk boundaries cut lines:
  - Starts mid-token (`...UNDRED..LATIN...`).
  - Ends mid-entry in `XID_Continue` at `0904`.
  - Any parser/reviewer must treat this as partial, not standalone-valid.
- Small property deltas (`ID_*` vs `XID_*`) are easy to miss but important for normalization-stable identifier policy.
- Very broad script coverage (including many recent scripts) increases risk of silent regressions if Unicode version changes are not propagated consistently.

### Study notes
- For identifier-policy analysis, compare:
  - `ID_Start` vs `XID_Start`
  - `ID_Continue` vs `XID_Continue`
- Track categories admitted into continuation (`Mn`, `Mc`, `Nd`, `Pc`, plus exceptions), since these drive real parser behavior.
- When auditing updates, focus on:
  - Newly added script blocks
  - Property count changes
  - Any changes around joiners/variation selectors and combining marks.

### Chunk 4: `chunk-0e183883476d-00004-of-00005`

## `sources/base-system/glibc/localedata/unicode-gen/DerivedCoreProperties.txt` (chunk `00004/00005`)

**Purpose**
- This chunk is a generated Unicode property table segment used by glibc’s `unicode-gen` data pipeline.
- It enumerates code point ranges for derived properties that affect identifier rules and text segmentation behavior.

**Important symbols / configuration**
- Property entry format: `range ; Property # General_Category ...`.
- Large continuation of `XID_Continue` ranges across many scripts (Indic, SE Asian, CJK, historic scripts, math alphanumerics, etc.), including totals (`149221` code points in this property block).
- Full `Default_Ignorable_Code_Point` block with derivation notes and stability caveat:
  - Explicit interaction called out between DICP, `XID_Continue`, and `NFKC_CF`.
  - Warning that DICP changes on existing `XID_Continue` chars require exception handling to keep NFKC_CF stable.
- Full `Grapheme_Extend` block (`2232` code points) from `Me + Mn + Other_Grapheme_Extend`.
- Start of `Grapheme_Base` block (complement-style derivation), continuing through many scripts before truncating in this chunk.

**Dependencies**
- Depends on Unicode Character Database-derived inputs and Unicode derivation rules (as documented inline).
- Downstream tools must parse:
  - Scalar values and ranges
  - Property names
  - Comment metadata and totals
  - Section delimiters/comments

**Integration role**
- Serves as authoritative raw property input for locale/Unicode generation in glibc.
- Likely feeds generated tables for:
  - Identifier continuation validity (`XID_Continue`)
  - Ignorable character handling
  - Grapheme cluster logic (`Grapheme_Extend`/`Grapheme_Base`)

**Risks**
- Parser fragility risk: very large range lists, mixed single/range lines, and category diversity.
- Semantic regression risk when Unicode versions change, especially around DICP/XID/NFKC_CF interaction noted in comments.
- Security/compat risk if ignorable/identifier properties are misapplied (confusable or hidden-character handling issues).
- This chunk is partial and ends mid-entry (`111DA ; Grapheme_B...`), so validation requires adjacent chunks.

**Study notes**
- Verify which local generator in `unicode-gen` consumes this file and whether it enforces the documented DICP stability caveat.
- Cross-check handling of:
  - `Cf` joiners/format chars
  - variation selectors (`FE00..FE0F`, `E0100..E01EF`)
  - script-specific combining marks used in grapheme segmentation.
- When reviewing diffs, prioritize section totals and boundary ranges; off-by-one range edits are high-impact.

### Chunk 5: `chunk-0e183883476d-00005-of-00005`

## `DerivedCoreProperties.txt` (chunk `0e183883476d-00005-of-00005`)

### Purpose
This chunk is the tail of Unicode Derived Core Properties data, defining code point ranges for segmentation-related properties used by downstream Unicode consumers (here, glibc localedata unicode generation). It includes final `Grapheme_Base` ranges and complete sections for `Grapheme_Link` (deprecated) and `Indic_Conjunct_Break`.

### Important symbols / configuration in this chunk
- `Grapheme_Base`: Large range tables marking characters that can serve as grapheme cluster bases.  
- `Grapheme_Link` (deprecated): Explicitly marked as generated from `Canonical_Combining_Class=Virama`; note says to use CCC=Virama directly.  
- `Indic_Conjunct_Break (InCB)`: Declared with `@missing ... InCB; None`, then explicit overrides for:
- `InCB; Linker` (virama/subjoiner-like linkers),
- `InCB; Consonant` (Indic and related script consonant inventories),
- `InCB; Extend` (combining marks, ZWJ, variation selectors, script-specific combining signs).
- Section metadata includes per-property total code point counts and generation notes.

### Dependencies
- Upstream Unicode property model and UAX #44 derivation rules (called out in comments).
- Cross-property derivation inputs listed in-file: `Grapheme_Cluster_Break`, `Indic_Syllabic_Category`, `Canonical_Combining_Class`, `Script`.
- Any consumer/parser must understand range syntax (`XXXX..YYYY`), singleton code points, property tags, and `@missing` semantics.

### Integration role
- Acts as authoritative, generated input for Unicode-aware behavior in the repo’s `glibc/localedata/unicode-gen` pipeline.
- Drives grapheme and Indic conjunct boundary logic by supplying normalized property assignments.
- The `InCB` data is especially relevant for correct segmentation behavior in complex scripts and for ZWJ/combining mark handling.

### Risks
- High regression sensitivity: a single range error changes segmentation behavior across many scripts.
- Deprecated-property trap: code still keyed to `Grapheme_Link` may diverge from modern expectations if not aligned to CCC=Virama path.
- Parser robustness risk: this file has huge contiguous ranges and mixed general categories (`Mn`, `Mc`, `Cf`, `Sk`, etc.); brittle parsers can mis-handle edge classes.
- Version skew risk: if other Unicode data files are from a different Unicode release, derived behavior can become inconsistent.

### Study notes
- Treat this as generated data, not hand-maintained logic.
- For reading/verification, focus on:
- property headers and generation comments,
- `@missing` defaults,
- boundary-sensitive classes (`Linker`, `Extend`, ZWJ/variation selectors),
- totals (`# Total code points`) as quick sanity checks.
- This chunk ends at `# EOF`, so it likely contains the terminal sections of the source file.
