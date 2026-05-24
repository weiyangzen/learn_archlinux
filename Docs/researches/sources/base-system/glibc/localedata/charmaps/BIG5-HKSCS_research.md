# Research: sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS/chunk-c791d16f32ea-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS/chunk-c791d16f32ea-00002-of-00003_research.md` |
| 3 | 524288-593429 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS/chunk-c791d16f32ea-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c791d16f32ea-00001-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS` (chunk `chunk-c791d16f32ea-00001-of-00003`)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
- Byte range analyzed: `0-262144`
- This report only covers content visible in this chunk and does not infer unseen mappings beyond this byte range.

## High-level role of this file segment
- This is the beginning of a GNU libc charmap definition for the `BIG5-HKSCS` codeset.
- The chunk contains:
  - Chormap metadata/header declarations.
  - Start of `CHARMAP` table.
  - ASCII/control mappings (single-byte).
  - Large volume of two-byte BIG5-HKSCS mappings to Unicode code points.
- The chunk ends mid-table on a truncated line, so parsing/semantic closure is not present in this segment.

## Visible APIs / format surface
This file is data-driven but exposes a strict schema consumed by glibc localedata tooling.

### Header directives visible
- `<code_set_name> BIG5-HKSCS`
- `<mb_cur_max>  2`
- `<mb_cur_min>  1`
- `<comment_char> %`
- `<escape_char> /`
- Alias comment: `% alias BIG5HKSCS`
- Provenance comment mentions HKSCS-2008 update source.

### Table section marker
- `CHARMAP` appears and begins mapping declarations.
- `END CHARMAP` is not visible in this chunk.

### Mapping entry shapes observed
- Single-byte mapping form:
  - Example: `<U0000>     /x00         NULL`
- Two-byte mapping form:
  - Example: `<U43F0>     /x87/x40     <CJK>`
- Extended Unicode notation is present for non-BMP characters:
  - Example shape: `<U0002A3A9> /x89/x40     <CJK>`
- Inline commented-out composition candidates are present (disabled mappings):
  - `%<U00CA><U0304>     /x88/x62`
  - `%<U00CA><U030C>     /x88/x64`
  - `%<U00EA><U0304>     /x88/xa3`
  - `%<U00EA><U030C>     /x88/xa5`

## Data content observed in this chunk
- Early section maps C0 controls and ASCII range (`/x00`..`/x7f`) to named Unicode/control entries.
- A large contiguous CJK-heavy mapping body follows, mostly annotated `<CJK>`.
- Mixed-script and symbol additions are present in this chunk, including:
  - Latin letters with diacritics used in transliteration contexts.
  - IPA-like entries (for example `U0251`, `U0261`).
  - Technical symbols (`U23DA`, `U23DB`).
- The visible two-byte lead-byte region begins at `/x87` and advances through at least `/xbb` before chunk truncation.
- The final visible lines show mappings around `/xbb/xe2` onward, then a truncated terminal line:
  - Last complete lines include entries such as:
    - `<U9818>     /xbb/xe2     <CJK>`
    - `<U98AF>     /xbb/xe3     <CJK>`
    - `<U98B1>     /xbb/xe4     <CJK>`
    - `<U9903>     /xbb/xe5     <CJK>`
    - `<U9905>     /xbb/xe6     <CJK>`
    - `<U990C>     /xbb/xe7     <CJK>`
    - `<U9909>     /xbb/xe8     <CJK>`
  - Truncated tail token: `<U99C1>` (line incomplete in this chunk)

## Control flow / parser behavior implications
Although this is a declarative mapping file, there is parser-relevant flow:
- Header directives define decoding/encoding constraints (`mb_cur_min/max`, comment and escape syntax).
- `CHARMAP` starts the actionable mapping section.
- Each subsequent mapping line contributes one codeset-byte-sequence to Unicode mapping.
- Commented lines (starting with `%`) are ignored by parsers and function as disabled alternatives/documentation.
- Because this chunk ends mid-line and before `END CHARMAP`, this slice alone is not parse-complete.

## Dependencies
- Primary consumer dependency: glibc localedata/charmap build and runtime conversion machinery (iconv/charmap compilation path).
- Structural dependency on glibc charmap grammar:
  - angle-bracketed UCS notation (`<U...>`),
  - escaped byte tokens with `/xNN`,
  - section sentinels like `CHARMAP`/`END CHARMAP`,
  - comment semantics controlled by `<comment_char>`.
- Semantic dependency on external standard provenance noted in comments (HKSCS-2008), but this chunk itself is self-contained data.

## Risks and quality concerns visible in this chunk
- Chunk-local truncation risk:
  - The final line is cut (`<U99C1>` without byte mapping), so any parser run on this chunk alone would fail or be incomplete.
- Data-maintenance risk:
  - Very large hand-maintained mapping tables are prone to subtle duplication/omission errors; review requires full-file validation, not chunk-only inspection.
- Compatibility risk:
  - Presence of both BMP and non-BMP code points plus legacy byte sequences means converter behavior depends on strict parser conformance and complete table continuity across later chunks.
- Ambiguity-management risk:
  - Commented-out composed forms indicate normalization/representation decisions were made; consumers expecting decomposed forms may observe differences.

## Unresolved cross-chunk references
Because this is chunk `00001-of-00003`, several items are unresolved and must be confirmed in later chunks:
- Completion of the truncated terminal entry starting with `<U99C1>`.
- Continuation of mapping ranges beyond visible `/xbb/...` entries.
- Presence and location of `END CHARMAP`.
- Any additional metadata/trailer sections after mapping table termination.
- Full-table consistency checks (duplicate byte sequences, duplicate Unicode assignments where not intended, reserved gaps).

## Concrete evidence notes
- The inspected 0-262144 byte slice prints as 8,136 newline-terminated lines before truncation point.
- The file total size in repository is larger (`593429` bytes), confirming this chunk is partial by design.

### Chunk 2: `chunk-c791d16f32ea-00002-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS` (chunk `chunk-c791d16f32ea-00002-of-00003`)

## Scope
- Source path: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
- Byte range analyzed: `262144-524288`
- Chunk size: `262,144` bytes
- Analysis constraint: only content visible inside this byte slice is considered.

## High-Level Role of This Chunk
This chunk is a mid-section of the BIG5-HKSCS charmap `CHARMAP` table, containing mostly Unicode-to-double-byte mapping rows. It is data-only (no procedural code), and appears to be a sequential mapping region across lead bytes roughly from `0xbb` through `0xf0`.

## Visible APIs / Config / Data Structures

### 1) Row format contract used throughout
The dominant line format in this slice is:
- `<Uhhhh...>     /xLL/xTT     ANNOTATION`

Where:
- `<U...>` is the Unicode scalar (4 to 8 hex digits observed in this chunk).
- `/xLL/xTT` is the encoded BIG5-HKSCS byte pair (lowercase hex in-file).
- `ANNOTATION` is usually `<CJK>`, but may be a descriptive Unicode name.

### 2) Structural statistics (from this chunk only)
- Total lines in extracted slice: `8283`
- Complete mapping rows: `8281`
- Incomplete/truncated rows: `2`
  - First line is missing its Unicode key: `   /xbb/xe9     <CJK>`
  - Last line is cut after Unicode key: `<U8CFE>`
- No duplicate encoded byte pairs detected within this chunk.
- No duplicate Unicode keys detected within this chunk.
- Encoded pairs are monotonic non-decreasing across visible complete rows.
- Trail-byte set matches BIG5-style legal trail regions observed in-file (`0x40-0x7e`, `0xa1-0xfe`), with no out-of-pattern trail bytes in this slice.

### 3) Annotation/content composition
- `<CJK>` rows: `7950`
- Non-`<CJK>` named rows: `331`
- Unique non-`<CJK>` names in this chunk: `331` (all unique in this slice)

Representative non-`<CJK>` blocks visible:
- Enclosed/number forms:
  - `CIRCLED DIGIT ONE..TEN` (`/xc6/xa1`..`/xc6/xaa`)
  - `PARENTHESIZED DIGIT ONE..TEN` (`/xc6/xab`..`/xc6/xb4`)
  - `SMALL ROMAN NUMERAL ONE..TEN` (`/xc6/xb5`..`/xc6/xbe`)
- Kangxi/CJK radicals and compatibility forms (e.g., `KANGXI RADICAL SHORT THREAD`, `CJK RADICAL ...`, `CJK COMPATIBILITY IDEOGRAPH-FA0C`, `CJK COMPATIBILITY IDEOGRAPH-FA0D`)
- Kana iteration and voiced marks (`U30FD`, `U30FE`, `U309D`, `U309E`, `U309B`, `U309C`)
- Cyrillic block (capital and small letters) in contiguous encoded region
- Misc symbols (`NUMERO SIGN`, `TELEPHONE SIGN`, fullwidth punctuation, arrows)
- Extended Latin phonetic letters (`U0283`, `U0250`, `U025B`, `U0254`, `U0275`, etc.)

### 4) Unicode width variations
Both BMP and supplementary-plane code points appear in this slice, e.g.:
- BMP example: `<U31CF> ...`
- Supplementary examples: `<U000200CC> ...`, `<U0002008A> ...`, `<U00027607> ...`

This indicates parser/consumer support for variable-length Unicode notation is required.

## Control Flow / Processing Semantics (Data-Driven)
There is no executable control flow in this chunk itself. Effective runtime behavior comes from downstream consumers (e.g., charmap parsers/localedef tooling) that:
1. Read each mapping row,
2. Parse Unicode key + encoded byte pair,
3. Register forward/reverse conversion tables,
4. Resolve symbolic annotations (primarily informational here).

Within this chunk, data ordering is sequential by encoded byte pair, which implies table-like lookup generation rather than algorithmic branching.

## Dependencies

### Immediate dependencies implied by format
- A POSIX/glibc charmap parser that understands:
  - `<U...>` Unicode tokens,
  - byte escape tokens of form `/xHH`,
  - free-form trailing annotation text.
- A consumer that supports both BMP and non-BMP Unicode keys in charmap input.

### Cross-file/runtime dependency context (not inspected here)
- Actual validation rules (e.g., duplicate handling, strictness on malformed lines) are implemented outside this file, likely in localedef/charmap parsing logic.

## Risks and Maintenance Hotspots
- Boundary truncation risk in chunked workflows:
  - This slice starts and ends with incomplete lines; naive per-chunk parsing can misreport errors unless boundary stitching is applied.
- Mixed annotation styles:
  - Most rows use `<CJK>`, but named rows use full descriptive text; fragile parsers that assume only `<...>` tags can fail.
- Supplementary-plane key handling:
  - Parsers restricted to 4-hex Unicode tokens would reject valid rows like `<U000200CC>`.
- Compatibility ideographs present:
  - Normalization-sensitive consumers may need explicit policy when round-tripping compatibility code points.

## Unresolved Cross-Chunk References
Because this is `00002-of-00003`, several items require adjacent chunks for full validation:
- The first row in this slice is partial and depends on chunk `00001` for its Unicode key.
- The final row (`<U8CFE>`) is partial and depends on chunk `00003` for encoded bytes and annotation.
- Presence/location of section delimiters and file-level metadata (`CHARMAP` start/end and header directives) cannot be confirmed from this slice alone.
- Global uniqueness/consistency (entire file, not just this slice) cannot be proven without combining all chunks.

## Conclusion
This chunk is a large, ordered mapping segment of BIG5-HKSCS with predominantly `<CJK>` mappings plus several concentrated blocks of named symbols/scripts. It is structurally consistent in-row, with exactly two chunk-boundary truncations and no in-slice mapping collisions.

### Chunk 3: `chunk-c791d16f32ea-00003-of-00003`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS` (chunk `chunk-c791d16f32ea-00003-of-00003`)

## Scope
- Source path: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
- Byte range analyzed: `524288-593429`
- Chunk size: `69,141` bytes
- This is the final chunk and reaches file EOF (source file size is `593,429` bytes).
- Analysis is strictly limited to content visible in this byte slice.

## High-Level Role of This Chunk
This chunk is the tail of the BIG5-HKSCS charmap file. It contains:
- The end portion of the `CHARMAP` mapping table.
- The `END CHARMAP` terminator.
- The full `WIDTH` section and `END WIDTH`.

So this segment closes both the mapping data and width metadata for the file.

## Visible APIs / Config / Data Surface

### 1) Mapping row schema (CHARMAP tail)
Primary row format in this chunk:
- `<Uhhhh...>     /xLL/xTT     ANNOTATION`

Observed annotation forms:
- `<CJK>` (dominant)
- Explicit Unicode names for a small non-CJK block (box-drawing symbols and one halfwidth symbol)

Examples visible in this chunk:
- `<U8D04>     /xf0/xf4     <CJK>`
- `<U2554>     /xf9/xdd     BOX DRAWINGS DOUBLE DOWN AND RIGHT`
- `<UFFED>     /xf9/xfe     HALFWIDTH BLACK SQUARE`
- `<U0002A3A9>`-style supplementary-plane notation appears heavily in the FA-FE lead-byte region.

### 2) Section markers and file-level closure
- `END CHARMAP` appears once.
- `WIDTH` appears once.
- `END WIDTH` appears once.

This chunk provides the visible closeout markers for both sections.

### 3) WIDTH entries visible
Seven width assignments are present, all assigning width `2`:
- `<U43F0>...<U31CE> 2`
- `<U0002A3A9>...<UFF5A> 2`
- `<U4E00>...<U8FB5> 2`
- `<U30FD>...<U30F6> 2`
- `<U31CF>...<U2EE3> 2`
- `<U7881>...<U256F> 2`
- `<U4E42>...<U79D4> 2`

Note: these ranges are recorded exactly as written; several are not monotonic by scalar value (`start > end` numerically), so interpretation depends on charmap/localedef range semantics rather than naive numeric interval logic.

## Data Profile (Chunk-Local)

### Mapping counts and integrity (this chunk only)
- Total lines in chunk: `2,199`
- Complete mapping lines in this chunk: `2,153`
- One boundary-truncated carry-over line at chunk start:
  - ` /xf0/xf3     <CJK>` (Unicode key is missing in this chunk and must come from chunk `00002`)
- No duplicate Unicode keys within this chunk.
- No duplicate encoded byte pairs within this chunk.
- No replacement characters (`U+FFFD`) introduced during UTF-8 decode of this slice.

### Lead-byte coverage in this chunk
Observed lead bytes span:
- `0xF0` through `0xFE` (15 lead-byte groups, contiguous)

Per-lead behavior:
- `F1`-`F8`: full BIG5-style trail set (`0x40-0x7E`, `0xA1-0xFE`) -> `157` entries each.
- `F0`: only tail fragment here (`0xF4-0xFE`) -> `11` entries (because this chunk starts mid-block).
- `F9`: `157` entries, including the non-`<CJK>` symbol block at `F9/DD`-`F9/FE`.
- `FA`-`FE`: sparse extension regions (`152-153` entries each), with many supplementary-plane Unicode targets.

### Unicode space composition (this chunk only)
- BMP mappings: `1,865`
- Non-BMP mappings: `288`
- Min Unicode value in this chunk: `U+347A`
- Max Unicode value in this chunk: `U+2F8A6`
- No surrogate-range or private-use mappings detected in this chunk.

## Control Flow / Processing Semantics
No executable logic exists in-file, but parser-relevant flow is visible:
1. Continue consuming mapping rows in `CHARMAP` format.
2. Stop CHARMAP parsing at `END CHARMAP`.
3. Enter `WIDTH` section.
4. Apply width assignments (all `2` in this chunk).
5. Stop width parsing at `END WIDTH`.

Operationally, this chunk is the terminal state transition for the file from mapping ingestion to width metadata completion.

## Dependencies
- Depends on glibc/localedef charmap grammar support for:
  - `<U...>` Unicode tokens (4- and 8-hex forms)
  - `/xHH` byte escapes
  - Section sentinels (`END CHARMAP`, `WIDTH`, `END WIDTH`)
  - Width range syntax (`<U...>...<U...> N`)
- Depends on consumer behavior for non-monotonic-looking width ranges (must follow charmap semantics, not simplistic numeric range assumptions).
- Depends on previous chunk boundary for one truncated opening mapping line.

## Risks and Maintenance Concerns
- Boundary-fragment risk:
  - First line is incomplete in this slice (`/xf0/xf3` missing Unicode key), so per-chunk standalone parsing will fail unless chunk stitching is applied.
- Width-range interpretation risk:
  - Several width entries look numerically reversed; tooling that assumes `start <= end` numerically may mis-handle them.
- Extension-plane handling risk:
  - Heavy use of non-BMP code points in FA-FE region requires robust Unicode scalar parsing in downstream tooling.
- Data-table brittleness:
  - Large hand-maintained mapping tails are vulnerable to subtle omissions/reservations; this chunk appears internally consistent but full-file validation is still required for global guarantees.

## Unresolved Cross-Chunk References
- The missing Unicode key for chunk-start fragment ` /xf0/xf3     <CJK>` must be taken from chunk `00002`.
- Width ranges reference code points that originate earlier in the file (for example `U+43F0`, `U+31CE`, `U+2A3A9`, `U+FF5A`); correctness depends on cross-chunk presence/ordering validation.
- Global invariants (whole-file uniqueness, full forward/reverse round-trip behavior, reserved-slot policy) cannot be proven from this chunk alone and require combined analysis of chunks `00001`+`00002`+`00003`.

## Conclusion
This final chunk closes `BIG5-HKSCS` with:
- The last CHARMAP mappings (lead-byte region `F0`-`FE`, including symbol and supplementary-plane assignments),
- An explicit `END CHARMAP`,
- A complete `WIDTH` section assigning double-width (`2`) for seven declared ranges,
- And `END WIDTH` at EOF.
