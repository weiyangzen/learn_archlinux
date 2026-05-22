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
