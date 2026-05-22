# Chunk Research: `ibm1399.h` (chunk-d8148ba5d5ec-00002-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1399.h`
- Byte range analyzed: `262144-524288`
- Approximate line span in full file: `5244-9682`
- This chunk starts and ends in the middle of data structures.

## High-level summary
This chunk is primarily static mapping data for IBM-1399 iconv conversion. It contains:
- The tail of a prior UCS4 mapping table (starts mid-list in this chunk).
- Combined-character decode metadata (`HAS_COMBINED`, `struct divide`, min/max bounds, and combined mapping table).
- Reverse mapping index/data for single-byte output.
- Reverse mapping index/data for double-byte output (table starts here but does not finish in this chunk).

No executable functions are defined in this slice; behavior is table-driven.

## Visible APIs / config / data structures

### 1) End of preceding UCS4 table (unknown symbol in this chunk)
- At chunk start (line ~5244), data appears as continuation of `0x0000xxxx` entries.
- Visible sentinel-style tail near line ~7848 includes repeated `0xffffffff` values before closing `};`.
- Because declaration name is outside this byte range, it is unresolved in this chunk.

### 2) Combined-character support switch and table
- `#define HAS_COMBINED 1` (line ~7850)
- Local type:
  - `struct divide { uint16_t res1; uint16_t res2; };` (lines ~7852-7856)
- Bounds macros:
  - `#define __TO_UCS4_COMBINED_MIN 0xecb5` (line ~7857)
  - `#define __TO_UCS4_COMBINED_MAX 0xeccd` (line ~7858)
- Data table:
  - `static const struct divide __ibm1399db_to_ucs4_combined[] = { ... }` (starts line ~7859)
  - Indexed designated initializers keyed by `code - __TO_UCS4_COMBINED_MIN`.
  - Entries map one IBM1399 code to two Unicode scalars (`res1`, `res2`), e.g. kana + combining mark and phonetic/tonal pairs.

### 3) UCS4 -> IBM1399 single-byte reverse mapping
- Index ranges:
  - `static const struct gap __ucs4_to_ibm1399sb_idx[] = { ... }` (line ~7888)
  - Includes ranges like `0x00000000-0x0000009f`, `0x0000ff61-0x0000ff9f`, etc.
  - Terminator sentinel: `{ .start = 0xffffffff, .end = 0xffffffff, .idx = 0 }` (line ~7899)
- Data payload:
  - `static const char __ucs4_to_ibm1399sb[][1] = { ... }` (line ~7902)
  - 1-byte encoded values.
  - Unmapped/substitution-like entries include repeated `"\x3f"`.

### 4) UCS4 -> IBM1399 double-byte reverse mapping
- Index ranges:
  - `static const struct gap __ucs4_to_ibm1399db_idx[] = { ... }` (line ~7936)
  - Large sparse coverage across BMP and supplementary planes.
  - Contains many discontinuous ranges and large negative `.idx` offsets.
  - Terminator sentinel present: `{ .start = 0xffffffff, .end = 0xffffffff, .idx = 0 }` (line ~8071)
- Data payload:
  - `static const char __ucs4_to_ibm1399db[][2] = { ... }` (starts line ~8074)
  - Contains 2-byte codes such as `"\xd6\x41"`, `"\xd7\x41"`, `"\xd8\x8c"`, etc., intermixed with `"\x00\x00"` holes.
  - This array does **not** close within this chunk; chunk ends mid-literal near line ~9682 (`"\x56\xfa", "\x00\x0`).

## Implied control flow / lookup mechanics
Although no functions are present, these tables imply the conversion flow used by surrounding iconv logic:

1. Decode path (IBM1399 DB -> UCS4)
- Regular mappings likely come from earlier tables (partly visible tail at chunk start).
- If code point is in `__TO_UCS4_COMBINED_MIN..MAX`, combined lookup uses
  `__ibm1399db_to_ucs4_combined[code - MIN]` to emit two Unicode scalars.

2. Encode path (UCS4 -> IBM1399)
- Determine whether UCS4 falls into a range in `__ucs4_to_ibm1399sb_idx` or `__ucs4_to_ibm1399db_idx`.
- Compute compressed index via `.idx` offset.
- Fetch output byte(s) from `__ucs4_to_ibm1399sb` (1 byte) or `__ucs4_to_ibm1399db` (2 bytes).
- Sentinel row with `0xffffffff` signals end-of-index scanning.

## Dependencies (within and outside this chunk)
- Depends on `struct gap` definition not present in this chunk (must exist earlier in file or included template).
- Uses `uint16_t` in `struct divide`; requires stdint types available from enclosing compilation context.
- These tables are not standalone APIs; they are consumed by iconvdata conversion framework/macros in adjacent file regions.

## Data quality observations and risks
- Sparse tables are intentionally padded with zeros (`0x00000000`, `"\x00\x00"`) and fallback-like bytes (`"\x3f"`).
  - Risk: misinterpreting placeholders as valid mappings if caller-side checks are wrong.
- Combined mapping correctness depends on strict bounds checks with `MIN/MAX`.
  - Risk: off-by-one would index wrong pair or OOB.
- Large `struct gap` index offsets (many negative `.idx` values) are compact but brittle.
  - Risk: manual edits can silently desynchronize range/index/data alignment.
- Chunk boundary cuts through active initializers at both ends.
  - Risk for chunk-local analysis: declaration ownership/completeness cannot be fully validated without adjacent chunks.

## Unresolved cross-chunk references
1. The array/data structure that begins before line ~5244 and ends near line ~7848 is unnamed in this chunk.
2. `struct gap` type definition is not visible in this chunk.
3. `__ucs4_to_ibm1399db[][2]` is only partially present; completion (and any following declarations/macros) is in the next chunk.
4. Runtime code that consumes `HAS_COMBINED`, `__ibm1399db_to_ucs4_combined`, and reverse index tables is outside this chunk.

## Notable constants observed
- Combined range: `0xecb5..0xeccd`
- Single-byte index sentinel: `0xffffffff/0xffffffff`
- Double-byte index sentinel: `0xffffffff/0xffffffff`
- Frequent unmapped markers in reverse data: `"\x3f"` (SB) and `"\x00\x00"` (DB)
