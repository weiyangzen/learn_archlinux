# Chunk Research: `sources/base-system/glibc/iconvdata/ibm1364.h` (chunk-7621ceede60e-00001-of-00003)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1364.h`
- Byte range analyzed: `0-262144`
- This chunk starts at file beginning and ends mid-token inside a large static table.

## Visible APIs / Types / Data Structures

1. Header guard start is present.
- `#ifndef _IBM1364_H`
- `#define _IBM1364_H 1`
- Closing `#endif` is **not** in this chunk.

2. Local struct type used for indexed range mapping.
- `struct gap` with fields:
  - `uint16_t start;`
  - `uint16_t end;`
  - `int32_t idx;`
- This implies dependency on fixed-width integer typedefs (likely from including source context).

3. Static conversion tables (file-local constants).
- `static const uint16_t __ibm1364sb_to_ucs4[256]`
  - Complete within this chunk.
  - 256 entries total.
  - 42 entries are `0x0000` (holes / unmapped or reserved control slots depending on caller semantics).
- `static const struct gap __ibm1364db_to_ucs4_idx[]`
  - Complete within this chunk.
  - 17 rows including a sentinel `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`.
  - Non-sentinel rows define sparse ranges of IBM1364 double-byte code units.
- `static const uint16_t __ibm1364db_to_ucs4[]`
  - Begins in this chunk and continues beyond it.
  - Contains large UCS mapping payload.
  - Chunk ends mid-literal (`0xe3e`), so this array definition is incomplete here.

## Control Flow / Lookup Mechanics (Inferred from Data Layout)

No executable functions are present in this chunk, but table organization clearly encodes lookup behavior used elsewhere:

1. Single-byte path (`__ibm1364sb_to_ucs4`):
- Direct index by one-byte input (`0x00..0xFF`) to UCS code point.
- Constant-time O(1) lookup.

2. Double-byte path (`__ibm1364db_to_ucs4_idx` + `__ibm1364db_to_ucs4`):
- Identify whether code unit belongs to one of the `gap` ranges.
- Compute flattened index as `code_unit + idx` for that range.
- Index into `__ibm1364db_to_ucs4`.
- Sentinel row likely terminates range scanning.

3. Internal consistency evidence visible in this chunk:
- Sum of non-sentinel range widths is `31413` code units.
- Derived flattened index domain from ranges is `[0, 31412]`, requiring exactly `31413` table entries in the completed `__ibm1364db_to_ucs4`.
- Visible complete 4-hex entries in this chunk for `__ibm1364db_to_ucs4`: `30265` (incomplete due to chunk cutoff).

## Dependencies

Within this chunk, direct/implicit dependencies are:

1. C fixed-width integer types:
- `uint16_t`, `int32_t` required for `struct gap` and table element types.

2. External converter logic (not visible here):
- Functions/macros in sibling iconv modules must consume these arrays.
- Correct behavior depends on consistent handling of:
  - `0x0000` entries (invalid vs mapped-to-NUL semantics)
  - sentinel-terminated range table
  - index arithmetic `code + idx`

3. Remaining parts of this same header:
- Reverse mapping tables (UCS4 -> IBM1364) and/or additional metadata likely reside in later chunks.

## Data Characteristics Noted in Chunk

1. `__ibm1364sb_to_ucs4` contains:
- C0/C1 control mappings and many EBCDIC-style punctuation/Latin placements.
- Several halfwidth Hangul compatibility code points (`U+FFA0`.. etc.) and Hangul won sign (`U+20A9`) visible.
- Multiple `0x0000` holes.

2. `__ibm1364db_to_ucs4` early segment contains:
- CJK punctuation, mathematical symbols, fullwidth ASCII variants, Hangul jamo blocks, kana sequences, and many Hangul syllables/PUA-like spans later in chunk.
- Large blocks of `0x0000` placeholders interleaved with dense mapping runs.

## Risks / Potential Issues

1. Chunk truncation risk (high for isolated interpretation):
- This slice ends mid-array literal (`0xe3e`), so parsing or regenerating from this chunk alone would produce invalid C.

2. Semantics of `0x0000` entries are context-sensitive:
- In mapping tables, `0x0000` may mean unmapped or actual U+0000 mapping depending on surrounding conversion code.
- Misinterpretation could introduce silent data corruption or invalid-character handling bugs.

3. Range/index arithmetic coupling:
- Any off-by-one or signed/unsigned mismatch in consumer code would misaddress the large `__ibm1364db_to_ucs4` table.
- Negative `idx` values make signed arithmetic correctness important.

4. Sentinel dependence:
- Consumers relying on sentinel termination must correctly stop at `0xffff` row.

## Unresolved Cross-Chunk References

1. Completion of `__ibm1364db_to_ucs4[]`:
- Remaining entries after the trailing partial token are in later chunks.

2. Presence of reverse tables and conversion helpers:
- Expected structures like UCS->IBM tables or additional index metadata are not yet visible in this chunk.

3. Header closure:
- `#endif` and any trailing declarations/macros are outside this chunk.

4. Validation of total table length:
- Need later chunks to confirm final `__ibm1364db_to_ucs4` count equals derived requirement (`31413`).

## Quick Evidence Pointers (line numbers within this chunk text view)
- `struct gap`: around line 23.
- `__ibm1364sb_to_ucs4[256]`: starts around line 30, closes around line 96.
- `__ibm1364db_to_ucs4_idx[]`: starts around line 98, closes around line 117.
- `__ibm1364db_to_ucs4[]`: starts around line 119; chunk ends at line 7687 with partial token.
