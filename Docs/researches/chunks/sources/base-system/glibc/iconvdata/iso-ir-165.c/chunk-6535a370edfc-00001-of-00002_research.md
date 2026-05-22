# Chunk Research: `sources/base-system/glibc/iconvdata/iso-ir-165.c` (chunk-6535a370edfc-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/iso-ir-165.c`
- Byte range analyzed: `0-262144` (start inclusive, end exclusive)
- File size: `361910` bytes
- Visible chunk size: `262144` bytes
- Visible decoded lines in this chunk: `1-3790` (line 3790 is truncated mid-line at the byte boundary)
- Constraint followed: analysis limited strictly to this chunk, no web browsing

## High-level Role of This Chunk
This chunk is a large static mapping-data segment for glibc iconv charset conversion for `ISO-IR-165`.

The visible content defines:
1. A gap-index table for Unicode-to-ISO-IR-165 lookup compaction.
2. A large forward mapping byte-pair table (`__isoir165_from_tab`) that is still in-progress at chunk end.
3. A reverse mapping table (`__isoir165_to_tab`) from encoded positions to Unicode code points, also in-progress at chunk end.

No executable conversion functions are present in this chunk.

## Visible APIs / Symbols

1. `const struct gap __isoir165_from_idx[]` (starts at line 23)
- Purpose: sparse Unicode range descriptors (`start`, `end`, `idx`) used for compressed indexing into the “from” mapping table.
- Entries visible in this chunk: `519`.
- First visible entry: `{ .start = 0x0021, .end = 0x007e, .idx = -33 }`.
- Last visible entry in this chunk section: `{ .start = 0xffe3, .end = 0xffe5, .idx = -50584 }`.

2. `const char __isoir165_from_tab[29852]` (starts at line 547)
- Purpose: forward map payload from Unicode (via gap/index arithmetic) to two-byte ISO-IR-165 encoded units.
- Storage format: flat byte string literals, typically 2-byte cells (e.g., `"\x2a\x21"`), with `"\x00\x00"` used as unmapped/sentinel values.
- Declared fixed size is visible (`29852` bytes), but the initializer is not complete in this chunk.

3. `const uint16_t __isoir165_to_tab[]` (starts at line 2683)
- Purpose: reverse map from encoded table position/index into Unicode BMP code points.
- Storage format: sparse designated initializers like `[0x0000] = 0x3000`.
- Visible designated mappings in this chunk: `3315`.
- First visible mapping: `[0x0000] = 0x3000`.
- Last fully visible mapping before cutoff: `[0x0df1] = 0x6ce3`.

## Config / Structural Elements
- Single include: `#include "iso-ir-165.h"` (line 20).
- The file header states this is generated table-style data “for conversion to and from ISO-IR-165” and “converting from UCS using gaps”.
- Relies on `struct gap` definition from `iso-ir-165.h` (not shown in this chunk).

## Data Characteristics

### `__isoir165_from_idx[]` behavior model
The `idx` field is negative and appears intended for index normalization, commonly used in glibc charmaps as:
- If Unicode code point `wc` lies in a gap range `[start, end]`, then mapped table offset is `wc + idx`.

This enables compressed range coverage without allocating a full Unicode-sized table.

### `__isoir165_from_tab` payload model
- Byte pairs represent encoded code units in ISO-IR-165 code space.
- Many entries are contiguous patterned ranges; others are sparse with explicit `\x00\x00` holes.
- Because this chunk cuts the initializer, no chunk-local guarantee can be made yet that initializer length actually equals `29852` without chunk 2.

### `__isoir165_to_tab[]` payload model
- Maps table indices (hex designated keys) to Unicode code points.
- Includes punctuation/symbol blocks, kana/zhuyin/greek/cyrillic, then extensive CJK ideograph mappings in the visible portion.
- Type is `uint16_t`, so values are BMP-only in visible section.

## Control Flow (Chunk-local)
There is no runtime control flow in this chunk:
- No functions.
- No loops/branches.
- No dynamic logic.

All “behavior” is data-driven and implemented by other gconv/iconv logic consuming these tables.

## Dependencies

### Direct compile-time dependency in chunk
- `iso-ir-165.h` (required for `struct gap` and extern declarations/shared definitions).

### Implied runtime dependencies outside chunk
- gconv conversion routines that:
1. Locate proper gap range in `__isoir165_from_idx`.
2. Compute normalized indices into `__isoir165_from_tab`.
3. Perform reverse lookup via `__isoir165_to_tab` with charset-specific index calculations.
4. Handle unmapped entries (`\x00\x00` or missing designated indices).

These routines are not in this chunk.

## Risks / Review Notes

1. Boundary truncation risk in this chunk
- Chunk ends mid-token (`"[0x"`), so both large arrays are incomplete in this view.
- Any completeness, size consistency, or final trailing-syntax validation must be deferred to chunk 2.

2. Sparse mapping fragility
- Correctness depends on external index arithmetic exactly matching how tables were generated.
- Off-by-one or wrong range dispatch in consumer code would silently map to wrong symbols.

3. Sentinel semantics
- `\x00\x00` entries in `__isoir165_from_tab` likely indicate unmapped code points.
- Consumers must treat them as invalid/unassigned mapping, not literal encoded NUL pair output.

4. `char` signedness handling
- Encoded bytes are stored in `char`; downstream code must avoid sign-extension bugs when promoting to wider integer types.

5. Table size contract verification pending
- Declared `__isoir165_from_tab[29852]` cannot be fully validated from this chunk alone due to truncation.

## Unresolved Cross-chunk References
The following require `chunk-6535a370edfc-00002-of-00002`:

1. Completion and closure of `__isoir165_from_tab` initializer.
2. Completion and closure of `__isoir165_to_tab` initializer and any subsequent symbols.
3. Any additional index metadata (e.g., `to_idx`-style gap tables) possibly defined after the cut.
4. File-end exports/registration glue used by glibc gconv modules.
5. Final syntactic closure and full symbol inventory for this source file.

## Exact Chunk-end Observation
At byte `262144`, the file is inside `__isoir165_to_tab[]` and truncates after:
- last complete visible mapping: `[0x0df1] = 0x6ce3,`
- followed by an incomplete start of next designated index: `  [0x`

## Completion Status
- This is a chunk-only report for `chunk-6535a370edfc-00001-of-00002`.
- Per-file merged report intentionally not created (awaiting all chunks).
