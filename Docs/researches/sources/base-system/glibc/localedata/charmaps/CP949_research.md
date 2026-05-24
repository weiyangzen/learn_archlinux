# Research: sources/base-system/glibc/localedata/charmaps/CP949

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/CP949`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/CP949/chunk-c72e96b435df-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/CP949/chunk-c72e96b435df-00002-of-00003_research.md` |
| 3 | 524288-733536 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/CP949/chunk-c72e96b435df-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c72e96b435df-00001-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/CP949` (`chunk-c72e96b435df-00001-of-00003`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `733536` bytes.
- Chunk size observed: `262144` bytes.
- Chunk SHA-256: `dc0a023d1a37f1a492b4850de85298fe58d6588f5bb501973ac972ef31e19247`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This file is a GNU libc `charmap` definition for code set `CP949`.
- The visible content is declarative locale/charmap data: metadata directives plus a large `CHARMAP` mapping table.
- This chunk covers the beginning of the file, including ASCII mappings and an extended run of 2-byte Hangul mappings.

## Visible APIs / config surface
The "API" here is the glibc `localedef`/locale-data file format and its directives.

1. Header directives (lines 1-5)
- `<code_set_name> CP949`
- `<comment_char> %`
- `<escape_char> /`
- `<mb_cur_max> 2`
- `<mb_cur_min> 1`

2. Provenance/comments (lines 6-9)
- Version comments identify upstream mapping source and local glibc adjustment note.
- Comment claims added mappings for `/xa2/xe6` and `/xa2/xe7`.

3. Section marker
- `CHARMAP` begins at line 11.
- `END CHARMAP` is not present in this chunk.

4. Mapping entry grammar (repeated)
- Pattern: `<UXXXX>` or `<UXXXXX>` Unicode symbolic name, byte sequence (`/xNN` or `/xNN/xNN`), and human-readable comment.
- Example forms visible:
  - `<U0041> /x41 LATIN CAPITAL LETTER A`
  - `<UAC02> /x81/x41 HANGUL SYLLABLE GAGG`

## Data inventory (chunk-local)

### Structural counts
- Decoded lines in chunk: `5605`.
- Mapping-like lines (`<...>` with `/x` bytes): `5594`.
- Unique mapping symbolic names in chunk: no duplicates detected.

### Single-byte region in this chunk
- `128` single-byte mappings.
- Visible single-byte range is exactly `0x00` through `0x7F` (ASCII/control set).
- No single-byte mappings above `0x7F` appear in this chunk.
- Last visible single-byte line: `<U007F> /x7f DELETE (DEL)` (line 139).

### Double-byte region in this chunk
- `5466` double-byte mappings.
- First visible double-byte mapping: `<UAC02> /x81/x41 ...` (line 140).
- Double-byte lead bytes visible: `0x81` to `0x9F` (`31` unique lead values).
- Double-byte trail bytes visible follow CP949-style set:
  - `0x41-0x5A`, `0x61-0x7A`, `0x81-0xFE` (`178` unique trails).

### Chunk boundary condition
- Chunk ends mid-line at line 5605: `<UC762>     /x9f/xca     HANGUL S`
- Boundary slice from the underlying file shows the full text continues in next chunk (`... HANGUL SYLLABLE YILM` then next mapping `<UC763> ...`).

## Control flow / processing semantics
- No executable control flow exists in the file itself (no functions, branches, loops).
- Effective processing order for consumers (`localedef`/glibc tooling) is still important:
1. Parse header directives (`code_set_name`, escape/comment chars, multibyte min/max).
2. Enter `CHARMAP` block.
3. Consume mapping rows sequentially until `END CHARMAP` (not yet visible in this chunk).

## Dependencies

### Format/tooling dependencies
- Depends on GNU libc locale tooling that understands charmap syntax (`localedef`-style parser).
- Depends on symbolic Unicode notation (`<UXXXX>`) being interpreted per charmap conventions.

### Data/provenance dependency (commented)
- Header comment references upstream vendor mapping file (`CP949.TXT` from unicode.org FTP path) and glibc-local mapping adjustment note.
- Within this chunk, the referenced added byte pairs `/xa2/xe6` and `/xa2/xe7` are mentioned only in comments; corresponding mapping rows are not visible here.

## Risks and fragility (from visible chunk)
- Truncation risk for analysis: chunk ends in the middle of an entry, so correctness/completeness of the mapping table cannot be validated from this chunk alone.
- Declarative-data fragility: a one-byte typo in mapping lines can silently alter encoding behavior.
- Comment-vs-data drift risk: comments claim extra mappings, but their concrete rows are outside this chunk; verification deferred.
- Parser strictness risk: malformed or partial lines (as seen at chunk edge) would break parser behavior if present in full file; here it is only a chunk artifact.

## Unresolved cross-chunk references
Must inspect later chunks (`00002-of-00003`, `00003-of-00003`) to resolve:
1. Completion of the truncated `<UC762> /x9f/xca ...` line.
2. Remaining `CHARMAP` mappings beyond lead byte `0x9F`.
3. Presence/location of the `/xa2/xe6` and `/xa2/xe7` mapping rows referenced in comments.
4. `END CHARMAP` marker and any trailing sections/directives.
5. Any duplicate/conflicting byte-to-Unicode mappings outside this chunk.

## Evidence notes
- First lines confirm config directives and `CHARMAP` start.
- Last bytes in this chunk end with ASCII text fragment `HANGUL S`, confirming mid-line cutoff at byte `262144`.
- The file as a whole is substantially larger (`733536` bytes), consistent with multi-chunk continuation.

### Chunk 2: `chunk-c72e96b435df-00002-of-00003`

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

### Chunk 3: `chunk-c72e96b435df-00003-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/CP949` (`chunk-c72e96b435df-00003-of-00003`)

## Scope
- Analyzed byte range: `524288-733536` only.
- Source file size observed locally: `733536` bytes.
- Chunk size observed: `209248` bytes.
- Chunk SHA-256: `0fb2730cdc78ccd2a4832d07624f9600480fe0fb31f68b010d5bbe04ff7127b2`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This chunk completes the tail of the glibc `CP949` `CHARMAP` table and includes section terminators.
- It then contains a trailing `WIDTH` block that declares display width for a contiguous Unicode range.
- Content is declarative mapping/configuration data, not executable code.

## Visible APIs / config surface
The effective "API" here is glibc charmap syntax consumed by `localedef`-style tooling.

1. Mapping row grammar (dominant content)
- Form: `<UXXXX>     /xNN/xNN     DESCRIPTION`
- All complete mapping rows in this chunk are double-byte CP949 entries.

2. Section terminators/directives visible in this chunk
- `END CHARMAP`
- `WIDTH`
- `<UAC02>...<U8A70> 2`
- `END WIDTH`

3. Chunk-boundary artifact at start
- First visible line is a truncated suffix: `xac     HANGUL SYLLABLE JES`.
- Full line (from adjacent bytes/chunk context) is `<UC82F>     /xc1/xac     HANGUL SYLLABLE JES`.

## Data inventory (chunk-local)

### Structural counts
- Decoded lines in chunk: `5988`.
- Complete mapping rows matching canonical grammar: `5982`.
- Nonblank non-mapping lines: `5`.
  - 1 truncated row suffix at chunk start.
  - 4 section/directive lines near file end (`END CHARMAP`, `WIDTH`, width range, `END WIDTH`).

### Mapping uniqueness (within this chunk)
- Complete rows: `5982`.
- Unique encoded byte pairs: `5982` (no in-chunk duplicates).
- Unique Unicode code points: `5982` (no in-chunk duplicates).

### Byte-range coverage in this chunk
- Lead bytes present: `0xC1..0xFD`, excluding `0xC9` (`60` unique leads).
- Trail-byte span observed: `0x41..0xFE`.
- By lead-byte shape:
  - `0xC1` is partial (`82` rows, `0xAD..0xFE`) because chunk begins mid-run.
  - `0xC2..0xC5` are dense CP949-style blocks (`178` rows each).
  - `0xC6` has `112` rows (transition block).
  - `0xC7..0xFD` mostly regular `94`-row pages with trails `0xA1..0xFE`.

### Semantic composition in descriptions
- `HANGUL SYLLABLE ...`: `1094` rows.
- `<CJK>`: `4620` rows.
- `CJK COMPATIBILITY IDEOGRAPH-...`: `268` rows.

### Ordering behavior
- Byte-pair ordering is monotonic through this chunk (`0` byte-pair regressions).
- Unicode scalar ordering is not monotonic (`601` regressions), which is normal for vendor-codepage layout rather than Unicode-sorted tables.

## Control flow / processing semantics
- No executable control flow exists in this file segment.
- Consumer behavior is stateful parsing:
1. Continue reading `CHARMAP` rows until `END CHARMAP`.
2. Enter `WIDTH` section.
3. Apply width assignment `<UAC02>...<U8A70> 2`.
4. Terminate on `END WIDTH`.

- In this chunk, those terminators are present and close the file’s major sections.

## Dependencies

### Tooling/format dependencies
- Depends on glibc charmap parser semantics for:
  - `<U...>` symbolic Unicode codepoints.
  - `/xNN` escape-byte notation.
  - `CHARMAP` and `WIDTH` section handling.

### Cross-chunk/file dependencies
- Semantic interpretation of the `WIDTH` range start (`<UAC02>`) depends on earlier file context where this mapping range begins (visible in earlier chunks).
- The first physical line in this chunk is incomplete due byte slicing and depends on prior chunk bytes for exact reconstruction.

## Risks and fragility (from visible chunk)
1. Boundary truncation risk
- The first line is a chunk artifact and cannot be parsed standalone; any chunk-only parser must stitch boundaries.

2. Declarative data integrity risk
- Large dense tables are typo-sensitive; a one-byte edit alters encoding behavior without structural warnings.

3. Unicode-order assumption risk
- Unicode values are intentionally non-monotonic here; downstream tools that assume sorted Unicode would be brittle.

4. Width-range coupling risk
- `WIDTH` uses a broad range expression; accidental endpoint edits (`UAC02` or `U8A70`) would affect many characters at once.

## Unresolved cross-chunk references
Even though this is the last byte chunk, these items remain cross-chunk by nature:
1. Reconstructing the chunk-start truncated mapping line requires chunk `00002` context.
2. Interpreting the `WIDTH` range as whole-file intent requires chunk `00001` context where `<UAC02>` appears.
3. Whole-file duplicate/conflict validation should be done during final per-file reconciliation, not within a single chunk report.

## Evidence notes
- Global line span for this byte slice: approximately source lines `11205-17192`.
- `END CHARMAP` is visible at line `17188` (global), followed by `WIDTH` block lines `17190-17192`.
- Final mapping row before terminator is `<U8A70>     /xfd/xfe     <CJK>`.
