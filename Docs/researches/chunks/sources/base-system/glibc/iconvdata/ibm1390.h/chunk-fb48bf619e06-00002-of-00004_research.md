# Chunk Research: `ibm1390.h` (chunk-fb48bf619e06-00002-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1390.h`
- Byte range analyzed: `262144-524288`
- This chunk starts in the middle of `__ibm1390db_to_ucs4` data and ends in the middle of `__ucs4_to_ibm1390db` data.
- Analysis is restricted to visible declarations and data in this slice only.

## Visible APIs / Types / Constants

### Completed declaration tail from previous chunk
1. `static const uint32_t __ibm1390db_to_ucs4[]`
- This chunk begins mid-initializer and includes the closing section of the table.
- Tail region contains many `0x00000000` entries and a terminal run of `0xffffffff` entries before `};`.
- No declaration header for this symbol appears in this chunk (it is inherited from chunk 1 context).

### Combined-sequence metadata
1. `#define HAS_COMBINED 1`
- Feature flag indicating presence of combined/decomposed mappings.

2. `struct divide`
- Fields:
  - `uint16_t res1;`
  - `uint16_t res2;`
- Represents a two-codepoint decomposition result.

3. `#define __TO_UCS4_COMBINED_MIN 0xecb5`
4. `#define __TO_UCS4_COMBINED_MAX 0xeccd`
- Bounds for double-byte code values requiring combined output.

5. `static const struct divide __ibm1390db_to_ucs4_combined[]`
- Fully visible and closed in this chunk.
- 25 designated entries indexed by `[code - __TO_UCS4_COMBINED_MIN]`.
- Observed content classes:
  - Kana + combining mark mappings, e.g. base kana with `0x309a`.
  - Latin/phonetic bases with combining accents (`0x0300`, `0x0301`).
  - Tone-like pair swapping (`0x02e9` and `0x02e5`).

### UCS4 -> IBM1390 single-byte reverse mapping
1. `static const struct gap __ucs4_to_ibm1390sb_idx[]`
- Fully visible and closed.
- 10 range entries including sentinel `{ .start = 0xffffffff, .end = 0xffffffff, .idx = 0 }`.
- Sparse range-index compaction over Unicode points for single-byte output.

2. `static const char __ucs4_to_ibm1390sb[][1]`
- Fully visible and closed.
- 237 one-byte encoded outputs (including control mappings and `"\x3f"` fallback bytes).
- Count matches covered Unicode span size derived from `__ucs4_to_ibm1390sb_idx` ranges.

### UCS4 -> IBM1390 double-byte reverse mapping
1. `static const struct gap __ucs4_to_ibm1390db_idx[]`
- Fully visible and closed.
- 134 entries including sentinel terminator.
- Very broad sparse Unicode coverage:
  - Low BMP (`0x00a0...`), large CJK blocks, private-use regions, and supplementary plane ranges (`0x2000b...0x2a6b2`).
- Uses strongly negative `.idx` offsets (down to about `-128796`) for dense table index projection.

2. `static const char __ucs4_to_ibm1390db[][2]`
- Starts in this chunk and remains open at chunk end.
- Contains 2-byte encoded outputs as C string literals like `"\xd6\x41"` and many `"\x00\x00"` placeholders for unmapped entries.

## Data Layout and Semantics (inferred from visible data)
- The file segment implements three mapping patterns used by iconv tables:
  - Direct lookup tables (`[][1]` and `[][2]` byte payload arrays).
  - Gap-index tables (`struct gap`) to convert sparse Unicode/codepoint ranges into dense array offsets.
  - Special combined-output table (`struct divide`) for code values expanding to two Unicode scalars.
- `__ibm1390db_to_ucs4_combined` is explicitly range-bounded by macros and addressed by subtraction, implying O(1) indexing for that special band.
- The reverse tables encode output bytes as `char` string literals to preserve raw byte values.

## Control Flow (external, inferred contract)
No executable functions are defined in this chunk; control flow exists in consumer conversion routines elsewhere. Based on visible tables, expected flow is:
1. For IBM1390 DB input -> UCS4:
- Lookup base mapping in `__ibm1390db_to_ucs4`.
- If code is within `__TO_UCS4_COMBINED_MIN..MAX` and combined mode is enabled (`HAS_COMBINED`), fetch two-codepoint result from `__ibm1390db_to_ucs4_combined`.

2. For UCS4 -> IBM1390 single-byte:
- Scan/locate matching range in `__ucs4_to_ibm1390sb_idx` until sentinel.
- Compute dense index using `.idx` offset.
- Emit one byte from `__ucs4_to_ibm1390sb`.

3. For UCS4 -> IBM1390 double-byte:
- Scan/locate matching range in `__ucs4_to_ibm1390db_idx` until sentinel.
- Compute dense index using `.idx` offset.
- Emit two bytes from `__ucs4_to_ibm1390db`.

## Dependencies
- Uses types from `<stdint.h>` (`uint16_t`, etc.), though include is outside this chunk.
- Depends on prior declaration context from chunk 1 (`struct gap`, prior table starts).
- Depends on downstream glibc/iconv conversion code for lookup loops, bounds checking, and output emission.

## Risks / Observations
1. Signed-offset index arithmetic
- `.idx` values are negative and large in magnitude; consumer must prevent underflow/overflow and out-of-bounds access when deriving dense indices.

2. Sentinel-terminated range tables
- Both reverse index arrays rely on `0xffffffff` sentinel entries; any consumer bug in termination handling risks linear overrun.

3. Ambiguous null placeholders
- `0x00000000` (UCS4 table) and `"\x00\x00"` (DB reverse table) appear frequently as unmapped slots; behavior depends on caller interpretation and fallback policy.

4. Combined output expansion handling
- `HAS_COMBINED` mappings produce two Unicode code points from one source code; conversion routines need capacity/error handling for multi-scalar output.

5. Chunk truncation at both ends
- Start and end are mid-initializer boundaries; local parsers must tolerate incomplete syntax across chunk seams.

## Unresolved Cross-Chunk References
- Beginning and majority of `__ibm1390db_to_ucs4[]` are in chunk 1.
- Completion of `__ucs4_to_ibm1390db[][2]` is in chunk 3.
- Any post-table declarations (and file trailer/`#endif`) are outside this chunk.
- Concrete runtime logic that consumes these arrays is in other translation units, not visible here.

## Structural Metrics (this chunk only)
- Byte length: `262144`
- Approximate decoded lines: `4439`
- `static const` declarations visible: `5`
- `#define` directives visible: `3`
- Closed table/struct blocks in-slice:
  - tail close of `__ibm1390db_to_ucs4`
  - `struct divide`
  - `__ibm1390db_to_ucs4_combined`
  - `__ucs4_to_ibm1390sb_idx`
  - `__ucs4_to_ibm1390sb`
  - `__ucs4_to_ibm1390db_idx`
- Open at chunk end: `__ucs4_to_ibm1390db[][2]`
