# Chunk Research: `sources/base-system/glibc/localedata/charmaps/CP949` (`chunk-c72e96b435df-00002-of-00003`)

## Scope
- Analyzed byte range: `262144-524288` only.
- Source file size observed locally: `733536` bytes.
- Chunk size observed: `262144` bytes.
- Chunk SHA-256: `682b3406665ea5eb20c6bde825030315624cc9cf2fe1a8f868ee363d9b515453`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This chunk is entirely inside the `CHARMAP` table of the glibc `CP949` charmap.
- Content is declarative mapping rows from Unicode code points (`<UXXXX>`) to 2-byte CP949 byte sequences (`/xNN/xNN`) with descriptive names.
- No file header directives or section terminator are visible in this chunk.

## Visible APIs / config surface
The effective "API" remains the charmap row grammar consumed by glibc locale tooling.

1. Visible row grammar
- Canonical form in this chunk: `<UXXXX>     /xNN/xNN     DESCRIPTION`
- No 1-byte mappings appear in this slice.

2. Visible section context
- The chunk is mid-`CHARMAP`; `CHARMAP` start and `END CHARMAP` are outside this chunk.
- The first and last lines are partial due to byte slicing.

3. Encoding contract visible in data
- All complete rows are double-byte mappings (`mb_cur_max=2` context established by prior chunk).
- Trail-byte usage in complete rows matches CP949-style printable extension set:
  - `0x41-0x5A`, `0x61-0x7A`, `0x81-0xFE`
  - Globally missing from `0x41..0xFE`: `0x5B-0x60`, `0x7B-0x80`

## Data inventory (chunk-local)

### Structural counts
- Decoded lines in chunk: `5601`.
- Complete mapping rows matching canonical grammar: `5599`.
- Non-matching lines: `2` (both are chunk-edge truncations).

### Boundary truncation
- First line is a suffix fragment from previous chunk: `YLLABLE YILM`.
- Last line is an incomplete mapping prefix: `<UC82F>     /xc1/`.

### Mapping uniqueness (within this chunk)
- Complete rows: `5599`.
- Unique encoded byte pairs: `5599` (no duplicates in-range).
- Unique Unicode code points: `5599` (no duplicates in-range).

### Byte-range coverage in this chunk
- Lead bytes present: `0x9F` through `0xC1` (`35` lead-byte segments in this slice).
- First complete mapping row: `<UC763> /x9f/xcb HANGUL SYLLABLE YILB` (line 2).
- Last complete mapping row: `<UC82D> /xc1/xab HANGUL SYLLABLE JEB` (line 5600).

### Semantic composition
- `HANGUL SYLLABLE ...`: `4611` rows.
- Non-Hangul rows: `988` rows, including:
  - Punctuation/symbols and fullwidth forms (e.g., ideographic punctuation, fullwidth currency/signs)
  - Greek, Cyrillic, Hiragana, Katakana blocks
  - Box-drawing symbols, enclosed/circled forms, parenthesized forms, squared unit symbols

### Notable in-chunk rows tied to earlier file comment
- `/xa2/xe6` is present: `<U20AC> ... EURO SIGN`.
- `/xa2/xe7` is present: `<U00AE> ... REGISTERED SIGN`.
- This directly matches the addendum comment noted in chunk `00001`.

## Control flow / processing semantics
- No executable control flow exists in this source data.
- Consumer behavior remains ordered-table parsing:
1. Parser remains in `CHARMAP` state.
2. Reads each mapping row sequentially.
3. Builds byte-sequence to Unicode mapping table from row data.
4. Stops at `END CHARMAP` (not visible here).

Implication for this chunk: parser correctness depends on neighboring chunks for the two truncated boundary lines, but all interior complete rows are syntactically regular.

## Dependencies

### Tooling dependency
- Depends on glibc locale/charmap parser (`localedef` path) interpreting:
  - `<U....>` symbolic Unicode tokens
  - `/xNN` escaped byte syntax
  - `CHARMAP` section semantics

### Cross-data dependency
- This chunk depends on chunk `00001` for leading-fragment completion and top-level directives.
- This chunk depends on chunk `00003` for completion of the truncated trailing row and eventual `END CHARMAP` closure.

## Risks and fragility (from visible chunk)
1. Boundary artifact risk
- Two edge lines are incomplete due to byte slicing; any standalone parsing of this chunk would fail or misinterpret these lines.

2. Declarative mapping integrity risk
- Large dense mapping tables are typo-sensitive; a single byte or codepoint edit can silently alter conversion outcomes.

3. Ordering/expectation risk
- Visible Unicode progression is non-monotonic in places (normal for vendor charmap layout), so tools that assume sorted Unicode order would be brittle.

4. Partial-validation risk
- No duplicates are present in this chunk, but global uniqueness/conflict checks still require chunk `00003` (and full-file reconciliation).

## Unresolved cross-chunk references
Must inspect `chunk-c72e96b435df-00003-of-00003` (and combine with `00001`) to fully resolve:
1. Completion of trailing partial line `<UC82F> /xc1/...`.
2. Remaining lead-byte ranges beyond `0xC1`.
3. `END CHARMAP` marker presence and any post-table directives/comments.
4. Whole-file duplicate/conflict validation across all mapping rows.

## Evidence notes
- Chunk starts with tail text from prior mapping description, confirming mid-line entry at byte `262144`.
- Chunk ends in the middle of a row after `/xc1/`, confirming another mid-line boundary at byte `524288`.
- Interior rows are consistent fixed-format charmap entries with 2-byte CP949 sequences.
