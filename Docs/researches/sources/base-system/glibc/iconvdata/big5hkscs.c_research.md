# Research: sources/base-system/glibc/iconvdata/big5hkscs.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/iconvdata/big5hkscs.c`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5hkscs.c/chunk-f18f404c86db-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5hkscs.c/chunk-f18f404c86db-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5hkscs.c/chunk-f18f404c86db-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5hkscs.c/chunk-f18f404c86db-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5hkscs.c/chunk-f18f404c86db-00005-of-00006_research.md` |
| 6 | 1310720-1327404 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5hkscs.c/chunk-f18f404c86db-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f18f404c86db-00001-of-00006`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk `chunk-f18f404c86db-00001-of-00006`)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/big5hkscs.c`
- Analyzed byte range: `0-262144`
- This report is limited to what is visible in this chunk only.

## High-level purpose seen in this chunk
- This chunk begins the GNU libc Big5-HKSCS mapping source.
- The visible content is almost entirely a large static mapping table from Big5-HKSCS codepoints to UCS/Unicode code points.
- No runtime conversion function body is visible in this chunk.

## Visible APIs / config / data

### Headers and dependencies (visible)
- `#include <dlfcn.h>`
- `#include <gconv.h>`
- `#include <stdint.h>`
- `#include <stdlib.h>`
- `#include <string.h>`
- `#include <wchar.h>`

These includes indicate integration with glibc gconv/iconv machinery, but no direct use-sites are visible in this byte range yet.

### Comments documenting mapping/config provenance
- File header: “Mapping tables for Big5-HKSCS handling.”
- Commented mapping scope states HKSCS ranges were added for:
1. `0x8140-0xA0FE`
2. `0xFA40-0xFEFE`
- Comment includes an offline-generation recipe using `sed` and a Perl script (`big5.pl`), including the index calculation:
1. `big5 = hex($big5) - 0x8740`
2. `ridx = int($big5 / 256) * 195 + $big5 % 256`

### Data symbols visible in this chunk
- `static const uint32_t big5hkscs_to_ucs[] = { ...` starts in this chunk (around line 52 in chunk-local line view).
- The array is populated with sparse designated initializers (`[index] = 0x...`) and includes both BMP and supplementary-plane code points (examples: `0x43F0`, `0x27267`, `0x2A351`).

### Data extent visible in this chunk
- In this chunk slice, 13,998 designated assignments are visible.
- Visible assigned index range: `0` through `17848`.
- The chunk ends in the middle of the next assignment token (`[17849...`), so the array is not syntactically complete within this chunk alone.

## Control flow visible in this chunk
- No C runtime control flow (no function definitions, no executable `if/for/while/switch` blocks) is present in the analyzed bytes.
- The only control-flow-like constructs are inside comments (the Perl generation script snippet with `while` and `if`).

## Dependency and integration notes
- `gconv.h` inclusion strongly implies this table is consumed by glibc iconv conversion code in later portions of the same file and/or nearby iconvdata modules.
- The visible chunk does not show:
1. lookup logic,
2. error handling,
3. registration/entry points,
4. reverse mapping tables.
- Therefore integration behavior is unresolved within this chunk and must be confirmed in later chunks.

## Risks and maintenance concerns (chunk-local)
1. Sparse table semantics: uninitialized entries in a designated initializer default to `0`; downstream logic must correctly interpret zero (unmapped vs meaningful value) where relevant.
2. Data integrity sensitivity: very large static mapping blocks are brittle; a small index/value drift can silently corrupt conversions.
3. Regeneration reproducibility: mapping derivation is documented via shell/perl snippets in comments, but actual reproducibility depends on exact source charmap/tool behavior across environments.
4. Chunk truncation at byte boundary: this slice ends mid-token (`[17849`), so any parser operating only on this chunk sees incomplete C syntax.

## Unresolved cross-chunk references
The following must be resolved by chunks `00002`–`00006`:
1. Closure of `big5hkscs_to_ucs[]` (`};`) and full index/value coverage.
2. Any reverse mapping tables (UCS to Big5-HKSCS) and their dispatch structure.
3. Runtime conversion functions/macros that consume these tables.
4. Invalid-sequence / unmappable-character handling behavior.
5. Any dynamic loading interactions implied by `<dlfcn.h>`.

## Definitive findings from this chunk
1. The file starts with license/includes and Big5-HKSCS table metadata comments.
2. One major symbol is visible: `static const uint32_t big5hkscs_to_ucs[]`.
3. This chunk is data-dominant; no executable conversion API implementation appears yet.
4. The chunk terminates before the table declaration is complete.

### Chunk 2: `chunk-f18f404c86db-00002-of-00006`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk-f18f404c86db-00002-of-00006)

## Scope
- File: `sources/base-system/glibc/iconvdata/big5hkscs.c`
- Byte range analyzed: `262144..524288` (262,144 bytes)
- This report only covers content visible inside this byte slice.

## Visible Content Summary
- This chunk spans three contiguous regions:
1. Tail of a prior mapping table using designated indices, ending with `};`.
2. A large explanatory comment describing generation of Unicode->Big5 mapping data, including a Perl script (`big5.pl`) snippet.
3. Beginning of `static const unsigned char from_ucs4[][2] = { ... }`, containing dense 2-byte mapping literals.
- The chunk starts and ends mid-structure:
  - Starts mid-row (`] = 0x6F3C, ...`) in the prior table.
  - Ends mid-line in `from_ucs4` at comment anchor `/* 0x58e5 */ ...`.

## Visible APIs / Symbols
- Visible declaration:
  - `static const unsigned char from_ucs4[][2] = {` (table starts in this chunk but does not end in this chunk).
- No callable C functions, exported symbols, macros, or structs are declared in-range.
- One prior table clearly ends in-range (`};`), but its declaration header/name is out of chunk scope.

## Data Structures and Configuration (Visible)

### 1) End of prior designated-index table
- Format: entries like `[index] = 0xVALUE`.
- Visible entries parsed in this chunk segment: `4460`.
- Visible index range: `17850..23395`.
- Visible value range: `0x2550..0x2F8A6`.
- Data includes both BMP and non-BMP Unicode scalar values (e.g., values above `0xFFFF`), consistent with HKSCS extension coverage.
- Gap pattern appears intentionally sparse at block boundaries (`+5`, `+35`, etc.), indicating segmented/partial designated initialization rather than strictly contiguous assignment.

### 2) Generator comment for Unicode->Big5 mapping
- Comment states the mapping is split into separate blocks and shows a pipeline:
  - preprocess Unicode keys,
  - sort,
  - format,
  - feed into `perl big5.pl`.
- Embedded Perl logic (comment-only, non-executable in C compilation) defines:
  - state variables: `$first`, `$old`, `$offset`.
  - `out($adr, $big5)` emitter that prints 5 entries per row with `/* 0x%04x */` anchor formatting.
  - control rule: if Unicode gap from prior point is `>= 128`, break block/start new row set.
  - fill behavior: for smaller gaps, emit zero mappings for skipped code points.

### 3) Start of `from_ucs4` table
- Type: `unsigned char[][2]`.
- Per-entry payload: two escaped bytes (`"\xNN\xNN"`), interpreted as Big5/HKSCS 2-byte code units.
- Null/unassigned sentinel: `"\x00\x00"`.
- Visible in this chunk portion:
  - parsed 2-byte entries: `11879`
  - null entries: `8594` (~72.35%)
  - row anchors (`/* 0xXXXX */`): `2380`
  - visible anchor range: `0x00A2..0x58E5`
- Anchor stepping is predominantly `+5` with `+4/+6` adjustments from row packing/continuation; occasional larger jumps indicate block splits, matching the generator comment behavior.
- Non-null entries include regular Big5 ranges and special/extended byte prefixes (`0xFA..0xFE`) visible in this slice, consistent with extended mapping coverage.

## Control Flow (Visible)
- No runtime C control flow is visible in compiled code paths within this slice.
- The only visible control flow is in comment-embedded Perl pseudocode/script:
  - `if ($offset % 5 == 0)` controls row-comment emission.
  - `if ($ucs - $old >= 128)` controls block breaks.
  - `while ($old + 1 < $ucs)` emits `0x0000` fillers for gaps.
- This script explains layout and sparsity semantics of `from_ucs4` but is documentation/provenance, not active runtime logic.

## Dependencies (Visible and Inferred)
- Directly visible dependencies in this chunk: none (no include lines or external symbol calls in-range).
- Inferred from table form:
  - conversion code elsewhere in `big5hkscs.c` consumes these tables for iconv/gconv transformations.
  - interpretation of `"\x00\x00"` as unmapped/failure/substitute depends on consumer logic outside this range.

## Risks and Maintenance Notes (Chunk-Local)
- Boundary-edit risk is high:
  - chunk starts/ends mid-table; isolated edits here can break initializer syntax or alignment.
- Sentinel handling risk:
  - large density of `"\x00\x00"` entries in `from_ucs4`; incorrect handling in lookup routines could silently map to invalid output.
- Regeneration risk:
  - generator logic is present as comment only; if source mapping data or script behavior changes outside this file, manual edits can drift from intended generated form.
- Sparse designated-index table at chunk start suggests reliance on precise index math in adjacent code; off-by-one errors in consumers would be difficult to detect by inspection of this slice alone.

## Unresolved Cross-Chunk References
- Prior table declaration name/type and full start are outside this chunk; only its tail and terminator are visible.
- `from_ucs4` continues beyond this chunk; full size and table closure are not visible here.
- Runtime code that indexes into `from_ucs4` and checks unmapped entries is outside this chunk.
- Any constants/macros that define base Unicode offset or block segmentation for `from_ucs4` are not visible in-range.

## Notes for Merger Stage
- This chunk contributes:
  - end-of-table evidence for one Unicode mapping dataset,
  - provenance comments for Unicode->Big5 table generation,
  - and the beginning/data profile of `from_ucs4`.
- Merge with neighboring chunk reports to recover:
  - full declaration boundaries,
  - exact consumer control flow,
  - and end-to-end conversion behavior.
- Per instruction, no per-file merged report is produced here.

### Chunk 3: `chunk-f18f404c86db-00003-of-00006`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk-f18f404c86db-00003-of-00006)

## Scope
- File: `sources/base-system/glibc/iconvdata/big5hkscs.c`
- Byte range analyzed: `524288..786432` (262,144 bytes)
- This report only covers content visible inside this byte slice.

## Visible Content Summary
- The chunk is entirely inside a large string-literal mapping table; no function bodies, macros, includes, or type declarations are visible in-range.
- Visible format is repeated groups like:
  - `/* 0xXXXX */ "\\xNN\\xNN", "\\xNN\\xNN", "\\xNN\\xNN", "\\xNN\\xNN", "\\xNN\\xNN",`
- The chunk starts mid-entry and ends mid-comment, confirming this is an interior table segment.

## Data Structures and Configuration (Visible)
- Apparent mapping payload: 2-byte encoded values represented as escaped byte-string literals (e.g., `"\\xa4\\x68"`).
- Null/sentinel mapping entries are represented by `"\\x00\\x00"`.
- Measured in this chunk:
  - Anchored row markers (`/* 0x... */`): `3495`
  - Entries per anchored row: `5` (uniform)
  - Additional carry-in entry before first visible anchor: `1`
  - Total visible entries parsed: `17476`
  - Null entries (`"\\x00\\x00"`): `4644` (~26.57%)
- Visible anchor range in this chunk:
  - First full anchor: `0x58eb`
  - Last full anchor: `0x9d29`
- Anchor step pattern is mostly +5, with +4/+6 appearing where line/row alignment shifts. This is consistent with fixed-width table formatting rather than semantic control flow.

## Visible APIs
- None visible in this slice.
- No callable symbols, exported functions, structs, or macros appear in-range.

## Control Flow
- None visible in this slice.
- No `if`, `for`, `switch`, `goto`, or function dispatch logic appears in-range.

## Dependencies (Directly Visible vs Inferred)
- Directly visible dependencies: none (no includes or symbol references appear in this byte range).
- Inferred dependency context (from content form only): this table segment is consumed by conversion logic elsewhere in the same source file or adjacent iconv/gconv code paths, but the consumer symbols are outside this chunk.

## Risks and Quality Notes (Chunk-Local)
- High density of `"\\x00\\x00"` entries indicates many unmapped code points; if lookup code does not treat this as invalid/unassigned, conversion correctness issues can occur.
- Data-table integrity risk: because this is a large manual/static mapping region, off-by-one indexing or table-boundary misalignment in external consumer logic would be hard to detect from this segment alone.
- This chunk begins/ends mid-structure; isolated editing here would be error-prone without adjacent chunk verification.

## Unresolved Cross-Chunk References
- Table declaration name/type are not visible (opening declaration is outside this byte range).
- Start boundary context is missing: chunk begins with trailing `", "\\x00\\x00",` from a prior row.
- End boundary context is missing: chunk ends after `/*` beginning next anchor/comment.
- No visibility into:
  - How index `0xXXXX` is computed by callers.
  - How `"\\x00\\x00"` is interpreted (hard-fail, substitute, or skip).
  - Whether this segment belongs to one monolithic table or a subsection in a larger mapping block.

## Notes for Merger Stage
- This is a pure data chunk report and should be merged with neighboring chunk reports to recover:
  - full declaration header,
  - exact table symbol ownership,
  - and conversion-path behavior.
- Per instruction, no per-file merged report is produced here.

### Chunk 4: `chunk-f18f404c86db-00004-of-00006`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk-f18f404c86db-00004-of-00006)

## Scope
- File: `sources/base-system/glibc/iconvdata/big5hkscs.c`
- Byte range analyzed: `786432..1048576` (262,144 bytes)
- This report is strictly limited to content visible in this byte slice.

## Visible Content Summary
- This chunk remains inside a large static mapping table of 2-byte string literals (format like `"\\xNN\\xNN"`).
- The chunk begins mid-row and ends mid-row:
  - Start begins with trailing row content at logical marker `0x9d2e` (no opening `/*` at byte start).
  - End stops after `/* 0x24a1d */ "\\x00\\x00", "\\x00\\x00", "` (truncated token sequence).
- No includes, macros, function definitions, or struct declarations are visible in this range.

## Visible APIs / Config / Data

### APIs
- None visible in this chunk. There are no callable symbols, exported interfaces, or function-like macros in-range.

### Data representation (visible)
- Repeated anchored rows with comment markers:
  - `/* 0x.... */ "\\x..\\x..", ...`
- Each row stores five 2-byte entries when complete.
- `"\\x00\\x00"` is heavily used as a sentinel/unmapped value.

### Quantitative profile for this chunk
- Anchored row markers found: `3456`
- Parsed 2-byte entries in-slice: `17251`
- Null/sentinel entries (`"\\x00\\x00"`): `15713` (`91.08%`)
- Anchor range in this slice:
  - First full anchor: `0x9d33`
  - Last full anchor: `0x24a1d`
- Anchor progression is monotonic (no descending anchor values).

### Notable anchor segments visible
- End of BMP-region style anchors around `0x9d..` through `0x9fc7`.
- Jumped singleton/small sections visible at:
  - `0xF907`
  - `0xFA0C`
  - `0xFE30`
  - `0xFF01`
- Then extended supplementary-plane anchors beginning at `0x20021` and continuing sparsely through `0x24a1d` in this slice.
- Large discontinuities in anchor values (showing sparse block stitching):
  - `0x9fc7 -> 0xf907` (diff `22848`)
  - `0xfa0c -> 0xfe30` (diff `1060`)
  - `0xffeb -> 0x20021` (diff `65590`)

## Control Flow
- No executable control flow is visible in this byte range.
- This chunk is pure table payload; lookup/dispatch logic is outside the slice.

## Dependencies (visible vs inferred)
- Direct dependencies visible in this slice: none (no headers or symbols appear in-range).
- Inferred dependency: external conversion logic (outside this chunk) must index/read this table and interpret `"\\x00\\x00"` correctly.

## Risks and Maintenance Concerns (chunk-local)
1. Sentinel interpretation risk: the very high null density means consumer logic must reliably treat `"\\x00\\x00"` as unmapped/invalid where intended.
2. Sparse-range stitching risk: multiple anchor jumps imply index calculations must be exact; any off-by-one at block boundaries can silently map wrong characters.
3. Mid-token boundaries: chunk starts/ends in incomplete lexical context, so isolated parsing/editing of only this chunk can corrupt table syntax.
4. Data-edit fragility: manual edits in dense escape-literal tables are error-prone and hard to review semantically.

## Unresolved Cross-Chunk References
- Table declaration header/name/type for this specific string-literal block is not visible in this slice.
- The code that consumes this mapping (index computation, error handling, fallback behavior) is outside this range.
- Whether additional mapping tables or alias tables are immediately before/after this chunk remains unresolved here.
- The semantic meaning of anchor comments (`0x....`) is inferred as index/codepoint labels but must be confirmed from declaration context in adjacent chunks.

## Worker Contract Notes
- Only this chunk range was analyzed.
- Only this chunk report file was written.
- No per-file merged report was generated.

### Chunk 5: `chunk-f18f404c86db-00005-of-00006`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk-f18f404c86db-00005-of-00006)

## Scope
- File: `sources/base-system/glibc/iconvdata/big5hkscs.c`
- Byte range analyzed: `1048576..1310720` (262,144 bytes)
- This report is limited to content visible in this byte slice only.

## Visible Content Summary
- The chunk is entirely a continuation of a large static mapping table encoded as escaped 2-byte string literals.
- Observed row format is consistent throughout:
  - `/* 0xXXXX */ "\\xNN\\xNN", "\\xNN\\xNN", "\\xNN\\xNN", "\\xNN\\xNN", "\\xNN\\xNN",`
- The slice starts mid-row and ends mid-literal/comment context:
  - First visible line begins with a trailing fragment (`\x00\x00", "\xfc\xed", ...`) rather than a declaration boundary.
  - Last visible line ends at `/* 0x2f829 */ "`, indicating continuation into the next chunk.
- No function definitions, macros, includes, or table declaration headers are visible in this range.

## Visible APIs / Symbols
- No callable APIs, exported symbols, structs, enums, or macros are declared in this chunk.
- The table symbol name/type are out of range; only its interior data rows are visible.

## Data Structures and Configuration (Visible)
- Apparent structure: fixed-width table entries mapping logical code-point positions to 2-byte encoded values.
- Entry representation:
  - Assigned mapping: `"\\xNN\\xNN"`
  - Unassigned/sentinel: `"\\x00\\x00"`
- Quantitative profile for this chunk:
  - Total complete 2-byte entries parsed: `17,228`
  - Null sentinel entries (`"\\x00\\x00"`): `16,443`
  - Non-null mappings: `785`
  - Anchor comments (`/* 0x... */`): `3,460`
  - Anchor range in-slice: `0x24a23 .. 0x2f829`
- Anchor step behavior (between consecutive visible anchors):
  - Dominant stride: `+5` (`3129` occurrences), matching 5 entries per printed row.
  - Minor stride variation: `+4` (`160`) and `+6` (`134`) due to row/fragment alignment.
  - Sparse larger jumps (e.g., `+140`) indicate block discontinuities within the full table.

## Control Flow
- No C runtime control flow is present in this byte slice.
- There are no visible `if`, `for`, `while`, `switch`, `goto`, or `return` constructs.
- This chunk functions purely as static data payload.

## Dependencies
- Direct dependencies visible in-range: none.
- Inferred dependencies outside the chunk:
  - Conversion/lookup logic elsewhere in `big5hkscs.c` (or related gconv/iconv glue) must consume this table.
  - Interpretation semantics for `"\\x00\\x00"` (invalid/unmapped/fallback) are defined outside this slice.

## Risks and Maintenance Notes (Chunk-Local)
- Data integrity sensitivity:
  - Any byte-pair typo alters mapping results silently.
  - Because rows are dense and repetitive, human review is error-prone.
- High unmapped density risk:
  - `16,443 / 17,228` entries are sentinel nulls in this chunk.
  - Consumer code must reliably reject/handle null mappings; mishandling could emit invalid output.
- Boundary-edit risk:
  - The chunk starts/ends mid-structure; isolated edits can break initializer syntax or misalign following entries.
- Regeneration drift risk:
  - Table appears generated/formatted; manual patching in interior segments can diverge from upstream generation artifacts.

## Unresolved Cross-Chunk References
- Table declaration header (name/type/opening brace) is not visible in this chunk.
- Table termination (`};`) is not visible in this chunk.
- Index-base semantics for `/* 0xXXXX */` anchors are defined elsewhere.
- Runtime lookup/error-handling behavior for null sentinel entries is outside this range.
- Whether this range belongs entirely to a single table or spans table subsection boundaries cannot be finalized from this slice alone.

## Notes for Merger Stage
- This chunk contributes a late-stage interior segment of a large encoded mapping table with very high null-entry density and sparse assigned mappings.
- Merge with adjacent chunk reports to reconstruct:
  - full table declaration and closure,
  - exact lookup/indexing logic,
  - and conversion error semantics.
- Per worker contract, no per-file merged report is produced here.

### Chunk 6: `chunk-f18f404c86db-00006-of-00006`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk-f18f404c86db-00006-of-00006)

## Scope
- Source byte range analyzed: `1310720-1327404`.
- This appears to be the terminal section of `big5hkscs.c`.
- Content includes:
1. Tail of the reverse lookup byte table (`from_ucs4`) with many sparse `"\x00\x00"` entries and selected mapped two-byte values.
2. Full definition of `from_ucs4_idx[]` (UCS-4 range index metadata into `from_ucs4`).
3. gconv conversion configuration macros.
4. Full `BODY` logic for both conversion directions using `<iconv/loop.c>`.
5. Top-level include of `<iconv/skeleton.c>`.

## Visible APIs / Config / Data

### Static lookup index
- `from_ucs4_idx[]` is a static array of `{ from, to, offset }` triples:
  - `from`/`to`: inclusive Unicode code point ranges.
  - `offset`: base into `from_ucs4` string-table for direct index math `offset + ch - from`.
- Ranges cover BMP + supplementary planes, ending with:
  - `{ 0x2f825, 0x2f8cd, 63831 }`
  - `{ 0x2f994, 0x2f9d4, 64000 }`
- Commented generation pipeline documents reproducibility from BIG5-HKSCS mapping source via `sed | sort | perl big5.pl`.

### Conversion identity and loop wiring
- Charset name macro: `CHARSET_NAME "BIG5HKSCS//"`.
- Direction loop names:
  - `FROM_LOOP from_big5hkscs`
  - `TO_LOOP to_big5hkscs`
- Stateful behavior macros indicate both directions are implemented (`ONE_DIRECTION 0`) with init/fini generation enabled (`DEFINE_INIT 1`, `DEFINE_FINI 1`).
- Min/max I/O unit sizes defined for loop template:
  - Big5->UCS4 input 1..2 bytes, output 4..8 bytes.
  - UCS4->Big5 input fixed 4 bytes, output 1..2 bytes.

### State and flush semantics
- `PREPARE_LOOP` introduces:
  - `saved_state`
  - `int *statep = &data->__statep->__count;`
- `SAVE_RESET_STATE(Save)` snapshot/restore macro used by skeleton/loop framework.
- `EMIT_SHIFT_TO_INIT` flushes buffered state:
  - In FROM direction, outputs queued UCS-4 (4 bytes).
  - In TO direction, outputs queued 2-byte Big5 sequence.
  - On insufficient output space, sets `status = __GCONV_FULL_OUTPUT`.
- State payload packing:
  - High bits (`>> 3`) carry queued char/bytes.
  - Low 3 bits preserve framework flags.

## Control Flow (Detailed)

### 1) Big5-HKSCS -> UCS-4 (`FROM_LOOP`)
- If no queued pending UCS-4 in state:
  - Read `ch = *inptr`.
  - If lead byte `0x81..0xfe`, parse as 2-byte sequence:
    - Require second byte availability; else `__GCONV_INCOMPLETE_INPUT`.
    - Compute lookup index: `idx = (ch - 0x87) * 195 + ch2 - 0x40`.
    - Validate mapping via `big5hkscs_to_ucs[idx]` and byte ranges.
  - Invalid/missing mapping path:
    - Checks four hardcoded combining special cases by `idx`:
      - `8862` => emit `U+00CA` then `U+0304`
      - `8864` => emit `U+00CA` then `U+030C`
      - `88A3` => emit `U+00EA` then `U+0304`
      - `88A5` => emit `U+00EA` then `U+030C`
    - Otherwise triggers `STANDARD_FROM_LOOP_ERR_HANDLER(1)`.
    - For combining case, consumes 2 input bytes, emits first UCS-4 immediately, queues second if buffer lacks room.
  - If byte is `0xff`, immediate error handler.
  - Else ASCII/single-byte: consume one byte and emit same code point.
- If queued UCS-4 exists in state:
  - Clear queue bits (`*statep &= 7`) and emit queued character.
- Emits output via `put32`.
- `ONEBYTE_BODY` helper allows direct single-byte path only for `c <= 0x80`.

### 2) UCS-4 -> Big5-HKSCS (`TO_LOOP`)
- Read `ch = get32(inptr)`.
- If queued pending two-byte sequence exists (`*statep >> 3 != 0`):
  - Attempt compose with current combining mark:
    - `0x8866 + U+0304 => 0x8862`
    - `0x8866 + U+030C => 0x8864`
    - `0x88A7 + U+0304 => 0x88A3`
    - `0x88A7 + U+030C => 0x88A5`
  - On match:
    - Output combined two-byte Big5 code, clear queue, consume current UCS-4 (`inptr += 4`), continue.
  - On no match:
    - Output queued bytes first, clear queue, continue without consuming current `inptr` (so same `ch` is retried next iteration).
- If no queued state:
  - `ch <= 0x80`: output single byte ASCII.
  - Else perform range search over `from_ucs4_idx`:
    - If within range: resolve `cp = from_ucs4[offset + ch - from]`.
    - If unresolved (`cp[0] == '\0'`): run `UNICODE_TAG_HANDLER(ch,4)` then `STANDARD_TO_LOOP_ERR_HANDLER(4)`.
    - Else if `ch` is `U+00CA` or `U+00EA`, queue mapped 2-byte sequence and consume input without output (await combining mark).
    - Otherwise output 1 or 2 bytes from `cp` with output-capacity checks.
- Normal path consumes UCS-4 input by `inptr += 4`.

## Dependencies
- Internal glibc iconv framework headers/macros:
  - `<iconv/loop.c>` included twice (macro-parameterized to generate both loops).
  - `<iconv/skeleton.c>` for top-level gconv glue.
- Externally defined in other parts of this source or framework (not in this chunk):
  - `big5hkscs_to_ucs` table.
  - `from_ucs4` table body head (tail visible here).
  - Error/handler macros: `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`, `UNICODE_TAG_HANDLER`.
  - Buffer helpers/macros: `put32`, `get32`, `__glibc_likely`, `__glibc_unlikely`, `__GCONV_*` statuses.
  - gconv state/data structs (`data->__statep->__count`).

## Risks / Edge Cases Noted in This Chunk
- Sparse mapping table behavior:
  - Many entries are `"\x00\x00"`; unresolved code points intentionally fall to error handlers. Behavior depends on external handler policy (strict vs transliteration flags).
- Combining logic is hardcoded to four composed Big5 codes and two base code points (`U+00CA`, `U+00EA`):
  - Any unexpected ordering or additional combining sequences are not handled here.
- Queue/state correctness is critical:
  - Misuse of low 3 flag bits or missed clear (`&= 7`) would corrupt subsequent conversions.
- Output-boundary handling appears careful, but highly stateful branches (especially `not_combining`) rely on loop template re-entry semantics.

## Unresolved Cross-Chunk References
- Definition start and full content of `from_ucs4` (only tail visible here).
- Definition and layout assumptions for `big5hkscs_to_ucs` and its valid indexing domain.
- Macro expansions from `<iconv/loop.c>` and `<iconv/skeleton.c>` that determine final generated function signatures and dispatch behavior.
- Earlier-chunk declarations/comments potentially documenting rationale for specific special-case indices (`8862/8864/88A3/88A5`).

## Chunk-local Conclusion
- This chunk contains the core end-of-file conversion mechanics and state flush behavior for Big5-HKSCS in glibc iconv.
- It confirms bidirectional stateful handling with explicit special-case composition/decomposition logic and table-indexed mappings for general characters.
