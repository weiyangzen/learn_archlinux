# Chunk Research: `ibm1390.h` (chunk-fb48bf619e06-00001-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1390.h`
- Byte range analyzed: `0-262144`
- This chunk starts at file byte 0 (contains the file header and opening declarations).
- This chunk ends in the middle of a large static array initializer.

## Visible APIs / Types / Constants

### Header and include guards
- `#ifndef _IBM1390_H` / `#define _IBM1390_H 1` are present.
- Dependency: `#include <stdint.h>`.

### Type definition
- `struct gap` with fields:
  - `uint32_t start;`
  - `uint32_t end;`
  - `int32_t idx;`
- Purpose (inferred from usage in this chunk): compact indexing over sparse code ranges for table lookup.

### Visible static conversion tables
1. `static const uint32_t __ibm1390sb_to_ucs4[256]`
- Fully visible and closed in this chunk.
- Single-byte codepage-to-Unicode mapping table (256 entries).
- Contains control code mappings and many full-width/Katakana-related Unicode values (`U+FF61..U+FF9F`, etc.).
- Several entries map to `0x0000001a` (SUB control character), likely serving as replacement/undefined mappings.

2. `static const struct gap __ibm1390db_to_ucs4_idx[]`
- Fully visible and closed in this chunk.
- Ordered range/index descriptor array with entries like:
  - `{ .start = 0x00004040, .end = 0x00004040, .idx = -16448 }`
  - ...
  - sentinel terminator `{ .start = 0xffffffff, .end = 0xffffffff, .idx = 0 }`
- Encodes sparse double-byte input ranges and an index offset (`idx`) to project source code values into a dense table index.

3. `static const uint32_t __ibm1390db_to_ucs4[]`
- Starts in this chunk but is **not closed** in this chunk.
- Contains a large Unicode mapping dataset for double-byte codes.
- Includes many scripts/symbol blocks (observed examples: Greek, Cyrillic, Roman numeral symbols, full-width punctuation/Latin, CJK ideographs).
- Ends mid-initializer at trailing token `0x00005767` with no trailing comma or closing `};` in this byte range.

## Data Layout and Semantics (inferred)
- Table design uses two strategies:
  - Direct indexing for single-byte values (`__ibm1390sb_to_ucs4[byte]`).
  - Sparse-range remap + dense table for double-byte values (`__ibm1390db_to_ucs4_idx` + `__ibm1390db_to_ucs4`).
- `struct gap.idx` values are negative offsets, indicating target index likely computed as:
  - `dense_index = source_code + idx` for a matching `[start, end]` range.
- Zero values (`0x00000000`) appear throughout the double-byte table and likely represent undefined/unmapped entries.

## Control Flow Present in This Chunk
- No executable functions/macros with runtime control flow are defined in this chunk.
- Only static data/type declarations are present.
- Effective control flow is external (performed by converter logic in other translation units) and likely:
  1. Determine single-byte vs double-byte path.
  2. For single-byte: direct lookup.
  3. For double-byte: find matching range in `__ibm1390db_to_ucs4_idx` until sentinel.
  4. Compute adjusted index via `idx` and lookup in `__ibm1390db_to_ucs4`.

## Dependencies
- Direct compile dependency: `<stdint.h>` for fixed-width integer types.
- Implicit dependency: iconv/glibc conversion implementation that consumes these symbols (not present in this chunk).
- No external library calls, syscalls, or dynamic allocations in this chunk.

## Risks / Observations
1. Sentinel-based range iteration contract
- Consumers must honor the `0xffffffff` sentinel in `__ibm1390db_to_ucs4_idx`.
- Missing/incorrect sentinel handling in consumer code would risk out-of-bounds scans.

2. Index arithmetic safety
- `idx` is signed and often negative; consumer code must perform bounds-safe arithmetic before indexing `__ibm1390db_to_ucs4`.

3. Ambiguous unmapped semantics
- Both `0x00000000` and `0x0000001a` appear in mappings.
- If callers treat these inconsistently, behavior may differ for invalid/undefined input.

4. Chunk truncation risk for local parsing
- This chunk ends inside `__ibm1390db_to_ucs4`; any parser assuming syntactic completeness will fail unless chunk stitching is applied.

## Unresolved Cross-Chunk References
Because this chunk ends mid-array, the following require later chunks:
- Completion and closing `};` of `__ibm1390db_to_ucs4`.
- Any subsequent tables likely needed for reverse mapping (e.g., UCS4-to-IBM1390 data), additional gap indices, or helper constants.
- Closing header guard `#endif`.
- Definitive interpretation of mapping sentinel/unmapped semantics from downstream usage context.

## Quick Structural Metrics (within this chunk)
- Approximate lines in extracted chunk text: `5244`
- Hex literals observed: `20849`
- `static const` declarations visible: `3`
- Completed `};` blocks visible: `3`
  - `struct gap` type
  - `__ibm1390sb_to_ucs4`
  - `__ibm1390db_to_ucs4_idx`
- `__ibm1390db_to_ucs4` remains open at chunk end.
