# Research: sources/base-system/glibc/localedata/charmaps/EUC-JP-MS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/EUC-JP-MS`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JP-MS/chunk-488250c98dd3-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JP-MS/chunk-488250c98dd3-00002-of-00003_research.md` |
| 3 | 524288-539055 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JP-MS/chunk-488250c98dd3-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-488250c98dd3-00001-of-00003`

### `sources/base-system/glibc/localedata/charmaps/EUC-JP-MS` (chunk `00001/00003`)
- **Purpose**
  - Defines a GNU `charmap` for `EUC-JP-MS`: byte-sequence ↔ Unicode mappings used by glibc locale/iconv tooling.
  - This chunk covers file header + large mapping body (ASCII, controls, kana, JIS X 0208 blocks, many vendor/extended CJK rows, and start of user-defined/private-use block).

- **Important symbols/configuration**
  - Header directives:
    - `<code_set_name> EUC-JP-MS`
    - `<comment_char> %`
    - `<escape_char> /`
    - `<mb_cur_min> 1`, `<mb_cur_max> 3` (variable-width, up to 3 bytes).
  - Mapping syntax: `<UXXXX> /xHH...` (`/` is escape prefix for hex bytes).
  - Structured regions seen:
    - ASCII/JIS X 0201 Roman (`0x00–0x7F`).
    - C1 controls mapped directly (`0x80–0x9F`), with note excluding SS2/SS3 semantics.
    - JIS X 0201 halfwidth kana via `0x8E` lead byte.
    - JIS X 0208 two-byte plane (`0xA1–0xFE` lead/trail ranges).
    - Entries marked `%IRREVERSIBLE%` (non-roundtrippable mappings).
    - User Defined Characters mapped into Unicode PUA (`U+E000...`) at EUC bytes starting `0xF5...`.
  - Data quality hints in-body:
    - Some entries are generic `<CJK>` labels (no descriptive name).
    - Duplicate semantic mappings and irreversible aliases exist (expected for MS/vendor compatibility).

- **Dependencies / integration role**
  - Consumed by glibc `localedef`/locale build pipeline as authoritative charmap input.
  - Interacts with locale source files that select this charmap; affects runtime multibyte handling and conversion behavior for EUC-JP-MS locales.
  - Also relevant to iconv round-trip guarantees and legacy JP data interoperability.

- **Risks / caveats**
  - `%IRREVERSIBLE%` lines indicate lossy reverse conversion risk.
  - Vendor-extension and private-use regions (`0xF5+`) can create interoperability issues across systems that implement different EUC-JP variants.
  - This is a **partial chunk** ending mid-entry (`<UE285>`), so final coverage/order/terminators (`END CHARMAP`) are not yet verifiable here.

- **Study notes**
  - In later chunks, verify:
    - Completion of the PUA/user-defined ranges.
    - Whether additional planes/extensions appear.
    - File terminators and any metadata/comments about source standards or compatibility constraints.
  - For behavior analysis, prioritize reverse-mapping hotspots: `%IRREVERSIBLE%` lines, duplicated Unicode targets, and MS-specific extension rows.

### Chunk 2: `chunk-488250c98dd3-00002-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-JP-MS` (chunk-488250c98dd3-00002-of-00003)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-JP-MS`
- Byte range analyzed: `262144-524288`
- Chunk size: `262144` bytes
- Approximate full-file line span: `7859-14934` (derived from newline count before/inside slice)
- Boundary notes:
  - Chunk begins mid-record. First visible line is truncated: `/xfb/xf2     <Private Use>`.
  - Chunk ends mid-record. Last visible line is truncated: `<UE60`.
  - No section terminator headers (`END CHARMAP`, `WIDTH`, etc.) are fully visible in this slice.

## High-Level Role Of This Chunk
This chunk is a middle portion of the `EUC-JP-MS` charmap mapping table. It contains dense Unicode-to-EUC byte mappings across several sub-blocks:
- trailing/continuing user-defined private-use mappings in 2-byte EUC ranges,
- a labeled `JIS X 0212` mapping region with many symbolic and CJK entries,
- a later labeled `User Defined Characters (EUC Code Set 3)` block encoded in 3-byte EUC form (`/x8f/...`).

## Visible APIs / Config / Data

### 1. Mapping record schema (dominant data contract)
Most non-comment lines follow the charmap record pattern:
- `<U....>     /x..[/x..[/x..]]     <tag-or-name>`
- Examples visible in this chunk:
  - `<UE286>     /xfb/xf3     <Private Use>`
  - `<U02D8>     /x8f/xa2/xaf     BREVE`
  - `<U9FA5>     /x8f/xed/xe3     <CJK>`
  - `<UE3AC>     /x8f/xf5/xa1     <Private Use>`

### 2. Byte-length and prefix structure in this slice
- Parsed mapping lines in chunk: `7051`
- 2-byte mappings: `294`
- 3-byte mappings: `6757`
- First-byte prefix transitions observed:
  - `/xfb` -> `/xfc` -> `/xfd` -> `/xfe` -> `/x8f`
- Prefix counts (parsed lines):
  - `/x8f`: `6757`
  - `/xfc`: `94`
  - `/xfd`: `94`
  - `/xfe`: `94`
  - `/xfb`: `12`

### 3. Semantic tags / names visible
- `<CJK>` entries: `5848`
- `<Private Use>` entries: `893`
- Named character descriptions are also present (singletons/small sets), including:
  - Greek diacritic/tonos-related names
  - Roman numerals (small Roman numerals plus irreversible uppercase Roman numeral mappings)
  - CJK compatibility ideographs (e.g., `CJK COMPATIBILITY IDEOGRAPH-FA0E`)

### 4. Inline flags and comments
- `%IRREVERSIBLE%`-prefixed mappings: `15` visible entries.
  - First visible example: `%IRREVERSIBLE%<UFF5E>     /x8f/xa2/xb7     FULLWIDTH TILDE`
  - Later block includes `%IRREVERSIBLE%<U2160> ...` through `%IRREVERSIBLE%<U2169> ...`
- Comment headers mark sub-blocks:
  - `% JIS X 0212`
  - `% User Defined Characters (EUC Code Set 3)`

## Control Flow (Declarative File Progression)
This file is declarative mapping data (not executable code). Parser progression in this slice is section-like and linear:
1. Continue parsing 2-byte private-use records (slice starts mid-record).
2. Enter comment-delimited `JIS X 0212` content block.
3. Parse large 3-byte `/x8f/...` mapping region including symbols/CJK/compatibility ideographs and irreversible mappings.
4. Enter comment-delimited `User Defined Characters (EUC Code Set 3)` block.
5. Continue dense private-use records until slice ends mid-record.

## Dependencies
- Depends on glibc localedata charmap grammar and tooling that consumes:
  - `<U...>` code point tokens
  - `/x..` byte-sequence tokens
  - `%...` directives/comments such as `%IRREVERSIBLE%`
- Depends on adjacent chunks for syntactic completeness at both boundaries (both start and end are split lines).
- Depends on earlier/later portions of the same file for global guarantees (uniqueness, full coverage, section boundaries, and eventual `END CHARMAP`/`WIDTH` handling).

## Risks / Fragility
- Chunk-boundary parse risk:
  - First and last lines are incomplete; naive per-chunk line parsers can misparse or drop records.
- Reversibility risk:
  - `%IRREVERSIBLE%` entries imply one-way mapping constraints; tooling that assumes strict bijection can regress.
- Data-integrity risk in dense tables:
  - Single-byte transcription errors in `/x..` sequences silently alter codepoint conversion behavior.
- Mixed block semantics risk:
  - This slice interleaves private-use, standards-based (`JIS X 0212`) mappings, compatibility ideographs, and flagged irreversible entries; assumptions of homogeneous semantics per range can be wrong.

## Unresolved Cross-Chunk References
- Leading truncated record:
  - Visible as `/xfb/xf2     <Private Use>` without code-point token.
  - Based on local sequence (`<UE286>` follows), the missing token is likely from the immediately preceding chunk (likely `<UE285>`), but exact value must be confirmed from chunk `...00001-of-00003`.
- Trailing truncated record:
  - Last line is `<UE60`, indicating the next mapping starts in chunk `...00003-of-00003`.
  - Full code point, byte sequence, and tag must be resolved there.
- Global section markers:
  - `CHARMAP` start, `END CHARMAP`, and any `WIDTH` section are not visible in this slice and must be resolved via other chunks.

## Chunk-Only Conclusion
This chunk is a mapping-dense mid-section of `EUC-JP-MS` with 2-byte and predominantly 3-byte EUC mapping rows, comment-delimited subdomains (`JIS X 0212`, user-defined code set 3), and explicit `%IRREVERSIBLE%` flags. The primary operational caveat is boundary truncation on both ends, requiring chunk stitching for syntactic and semantic completeness.

### Chunk 3: `chunk-488250c98dd3-00003-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-JP-MS` (chunk-488250c98dd3-00003-of-00003)

## Scope
- File: `sources/base-system/glibc/localedata/charmaps/EUC-JP-MS`
- Byte range inspected: `524288-539055`
- This is the terminal chunk of the file (file size is 539055 bytes).
- Analysis is strictly limited to content visible in this byte window.

## Visible Structure in This Chunk
The chunk contains:
1. The tail end of the `CHARMAP` section, composed of `<UExxxx>` entries mapped to 3-byte EUC-JP-MS byte sequences and marked `<Private Use>`.
2. `END CHARMAP` marker.
3. Entire `WIDTH` section.
4. `END WIDTH` marker.

No executable code appears; this is declarative character-set mapping data.

## Visible APIs / Data Contracts
This file segment follows glibc charmap syntax contracts:
- `CHARMAP` entries in the form:
  - `<UXXXX> /xHH/xHH/xHH <annotation>`
- Section delimiters:
  - `END CHARMAP`
  - `WIDTH`
  - `END WIDTH`
- Width declarations in the form:
  - `<Uxxxx>...<Uyyyy> N`

These contracts are consumed by locale/charmap tooling (e.g., glibc localedef pipeline) that parses symbolic Unicode code points, encoded byte sequences, and character display widths.

## Data Content Observed
### 1. Private Use Mapping Tail (End of CHARMAP)
- The chunk starts mid-line with a truncated fragment:
  - `3>     /x8f/xfb/xc4     <Private Use>`
- Immediately after, complete entries continue from `<UE604>` onward.
- The sequence runs contiguously through `<UE757>`.
- All visible mappings in this tail are labeled `<Private Use>`.
- Byte patterns are systematic and monotonic:
  - `/x8f/xfb/xc5` through `/x8f/xfb/xfe`
  - then `/x8f/xfc/xa1` through `/x8f/xfc/xfe`
  - then `/x8f/xfd/xa1` through `/x8f/xfd/xfe`
  - then `/x8f/xfe/xa1` through `/x8f/xfe/xfe`
- This indicates dense assignment of PUA code points across a contiguous block of vendor-extension EUC-JP-MS byte space.

### 2. WIDTH Section (Fully Visible)
The section is:
- `<U3000>...<U7199> 2`
- `<UE000>...<UE3AB> 2`
- `<U02D8>...<U9ED1> 2`
- `<UE3AC>...<UE757> 2`

All declared ranges are width `2` (full-width rendering intent).

Notable properties from this chunk alone:
- PUA width coverage is split into two adjacent ranges:
  - `<UE000>...<UE3AB>` and `<UE3AC>...<UE757>`
  - Together they form continuous `UE000..UE757` coverage.
- The non-PUA ranges are not listed in strictly ascending start-point order (`U3000...` appears before `U02D8...`).
  - Parser behavior for ordering is defined outside this chunk.

## Control Flow / Processing Semantics (Inferred from Format)
There is no imperative control flow in this data file. Logical processing flow for consumers is:
1. Parse `CHARMAP` mappings until `END CHARMAP`.
2. Parse width overrides in `WIDTH` block until `END WIDTH`.
3. Apply mapping and width tables in locale generation/runtime lookup.

Within this chunk, control transitions are explicit via section terminators and section header lines.

## Dependencies
Visible dependencies implied by this chunk:
- Upstream parser/consumer that understands glibc charmap grammar.
- Unicode symbolic names (`<UXXXX>`) and EUC-JP-MS byte notation (`/xHH`).
- Global file context for section start tokens and any header metadata (not in this chunk).

No external file imports or includes are visible in this byte range.

## Risks / Quality Concerns
1. Chunk boundary truncation at start
- First line is cut (`3> ...`), so one mapping key is partially missing in this isolated chunk view.
- Risk for chunk-only tooling: a naive per-chunk parser would fail or misread the first record.

2. Heavy Private Use Area reliance
- The visible `CHARMAP` tail is entirely `<Private Use>` mappings.
- Interoperability risk: semantics for these code points depend on ecosystem agreement and may not round-trip across systems lacking EUC-JP-MS extension support.

3. Width table breadth and ordering sensitivity
- Very broad 2-column ranges (including `U02D8...U9ED1`) are present.
- If downstream tools assume sorted/non-overlapping declarations, ordering could matter.
- Correctness depends on parser’s documented precedence/merge behavior (not shown in this chunk).

## Unresolved Cross-Chunk References
Because this is `00003-of-00003`, unresolved context is primarily backward-looking:
1. Missing beginning of `CHARMAP` section
- Not visible here: section header, baseline mappings, and potential comments/metadata.

2. Truncated first mapping line in this chunk
- The line likely completes in prior chunk; exact symbolic code point label is not fully visible here.

3. Global validation rules
- Any constraints enforced elsewhere in file (or by generator scripts) for duplicate mappings, ordering, or width conflict resolution are not visible in this slice.

## Summary for This Chunk
This terminal chunk closes the EUC-JP-MS charmap by finishing a contiguous block of Private Use mappings (`UE604..UE757`, with the first visible line truncated at boundary), then defines and closes the complete `WIDTH` section with all listed ranges set to width `2`, including continuous PUA coverage `UE000..UE757` split across two lines.
