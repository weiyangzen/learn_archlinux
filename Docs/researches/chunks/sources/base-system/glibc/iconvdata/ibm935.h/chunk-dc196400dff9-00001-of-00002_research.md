# Chunk Research: `sources/base-system/glibc/iconvdata/ibm935.h` (chunk `dc196400dff9-00001-of-00002`)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm935.h`
- Byte range analyzed: `0-262144`
- Coverage in this chunk: file header, includes, shared `struct gap`, complete single-byte forward/reverse tables, complete double-byte forward tables, and a **partial** double-byte reverse index table.

## Visible APIs / Declarations
From this chunk, the following declarations are visible:

- Header guard and includes:
  - `#ifndef _IBM935_H` / `#define _IBM935_H 1` (lines 19-20)
  - `#include <gconv.h>` (line 22)
  - `#include <stdint.h>` (line 23)
- Shared range-index descriptor:
  - `struct gap { uint16_t start; uint16_t end; int32_t idx; };` (lines 25-30)
- Forward mapping tables (IBM935 -> UCS4):
  - `static const uint16_t __ibm935sb_to_ucs4[256]` (lines 33-67)
  - `static const struct gap __ibm935db_to_ucs4_idx[]` (lines 69-218)
  - `static const uint16_t __ibm935db_to_ucs4[]` (lines 220-1262)
- Reverse mapping tables (UCS4 -> IBM935), fully visible for single-byte:
  - `static const struct gap __ucs4_to_ibm935sb_idx[]` (lines 1264-1282)
  - `static const unsigned char __ucs4_to_ibm935sb[]` (lines 1284-1313)
- Reverse mapping for double-byte starts but is truncated in this chunk:
  - `static const struct gap __ucs4_to_ibm935db_idx[]` starts at line 1315 and is cut off at chunk end (line 4541 ends mid-entry).

## Data Structures and Semantics

### `struct gap`
- Encodes a sparse interval and an index bias:
  - `start`, `end`: inclusive range bounds.
  - `idx`: additive offset used to map a code value into a dense array index.
- Typical lookup model used by glibc iconvdata tables:
  - For input `x`, find a `gap` where `start <= x <= end`.
  - Compute `array_index = x + idx`.
  - Read target table entry at `array_index`.

### `__ibm935sb_to_ucs4[256]` (single-byte forward map)
- 256-entry direct lookup table.
- Includes C0/C1 control mappings and ASCII-like assignments.
- Undefined/unused single-byte slots are represented by `0x0000` in many positions.
- Last byte maps to `0x009F` (line 66).

### `__ibm935db_to_ucs4_idx[]` + `__ibm935db_to_ucs4[]` (double-byte forward map)
- `__ibm935db_to_ucs4_idx[]` has 147 visible `gap` entries and a sentinel terminator:
  - Final sentinel: `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` (line 217).
- Ranges are sparse and non-contiguous over IBM935 double-byte code space.
- `__ibm935db_to_ucs4[]` is the dense target array for those indexed ranges.
- Content includes Greek and Cyrillic near the beginning (lines 222+), with extensive later blocks including Private Use Area values (e.g., `0xE6DE..0xE757` around lines 1248-1261).

### `__ucs4_to_ibm935sb_idx[]` + `__ucs4_to_ibm935sb[]` (single-byte reverse map)
- `__ucs4_to_ibm935sb_idx[]` has 16 `gap` entries including sentinel:
  - Sentinel: `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` (line 1281).
- `__ucs4_to_ibm935sb[]` is a dense byte table used via those ranges.
- Many entries are `'\x3f'` (0x3F, `?`) acting as fallback/unrepresentable marker in reverse mapping data.

### `__ucs4_to_ibm935db_idx[]` (double-byte reverse index, partial)
- Begins at line 1315.
- Contains at least 3225 complete `gap` entries within this chunk portion.
- Chunk ends mid-record at line 4541 (`{ .start =`), so this declaration is incomplete here.

## Control Flow (within this chunk)
- No functions or executable logic are defined in this byte range.
- Control flow is entirely data-driven and externalized to consumer code (glibc gconv modules) that performs:
  - range search over `struct gap` arrays,
  - index rebasing with `idx`,
  - and lookup into dense mapping arrays.

## Dependencies
- Direct includes:
  - `<stdint.h>`: fixed-width integer types used in table definitions.
  - `<gconv.h>`: glibc conversion framework integration context (types/macros used by consuming code).
- Implicit dependency:
  - The table consumers in glibc iconv conversion implementation must honor the `gap` + rebased-index convention and sentinel termination pattern.

## Risks / Observations
- Ambiguity risk in single-byte forward map:
  - `0x0000` appears both as a valid mapping for byte `0x00` and as filler for many undefined slots. Correct behavior depends on consumer logic distinguishing unmapped slots from valid NUL mapping.
- Data integrity sensitivity:
  - `idx` values are predominantly negative and tightly coupled to table layout; any off-by-one or range corruption causes silent mis-mapping.
- Fallback semantics:
  - Reverse single-byte table contains many `0x3F` entries, implying substitution behavior for unmappable points; correctness depends on caller policy.
- Chunk-boundary truncation:
  - `__ucs4_to_ibm935db_idx[]` is incomplete in this chunk, preventing full verification of reverse double-byte coverage and terminal sentinel.

## Unresolved Cross-Chunk References
The following must be resolved from `chunk-dc196400dff9-00002-of-00002`:

- Completion of `__ucs4_to_ibm935db_idx[]` (currently truncated).
- Presence and full contents of the corresponding dense reverse double-byte table (expected symbol likely `__ucs4_to_ibm935db[]`).
- File trailer closure (`};`, `#endif`) and any additional declarations/macros after the truncation point.

## Chunk-Local Conclusion
This chunk establishes the core IBM935 mapping data model and provides complete forward maps plus complete single-byte reverse maps. The reverse double-byte index is only partially visible and requires chunk 2 to complete validation of UCS4->IBM935 double-byte conversion data.
