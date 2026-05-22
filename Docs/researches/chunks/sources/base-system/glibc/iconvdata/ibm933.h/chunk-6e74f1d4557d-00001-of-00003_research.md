# Chunk Research: `ibm933.h` (chunk-6e74f1d4557d-00001-of-00003)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm933.h`
- Byte range analyzed: `0-262144`
- This report is strictly limited to this byte slice; the chunk ends in the middle of an initializer.

## Visible APIs / Config / Data

### 1. File guards, includes, and shared index type
- Include guard starts in this chunk:
  - `#ifndef _IBM933_H`
  - `#define _IBM933_H 1`
- Headers used by this slice:
  - `<gconv.h>`
  - `<stdint.h>`
- Shared range-index structure used by multiple mapping tables:
  - `struct gap { uint16_t start; uint16_t end; int32_t idx; };`

### 2. `__ibm933sb_to_ucs4` (single-byte IBM933 -> Unicode)
- Declaration: `static const uint16_t __ibm933sb_to_ucs4[256]`
- Fully present in this chunk.
- Data characteristics:
  - 256-entry lookup table keyed by one input byte.
  - Values are UCS code points (`uint16_t`).
  - Some entries are `0x0000`, which can represent NUL (valid) and also often function as "no mapping" placeholders in these generated tables; disambiguation is external to this slice.
  - Contains ASCII/control mappings plus halfwidth compatibility mappings (e.g., ranges around `0xFFA0+`) and Korean won sign (`0x20A9`).

### 3. `__ibm933db_to_ucs4_idx` (double-byte IBM933 index ranges)
- Declaration: `static const struct gap __ibm933db_to_ucs4_idx[]`
- Fully present in this chunk.
- Role:
  - Sparse range-to-dense-index mapping for double-byte IBM933 code units.
  - Each entry provides `[start, end]` and an `idx` offset used to compute dense index into the payload table.
- Observed characteristics:
  - Large table with many non-contiguous ranges.
  - Uses negative `idx` values extensively.
  - Includes terminal sentinel `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`.
- Visible entry count in this slice: `2071` range rows.

### 4. `__ibm933db_to_ucs4` (double-byte IBM933 -> Unicode payload)
- Declaration: `static const uint16_t __ibm933db_to_ucs4[]`
- Fully present in this chunk.
- Role:
  - Dense payload table indexed via the `__ibm933db_to_ucs4_idx` offset/range calculation.
- Observed characteristics:
  - Contains punctuation/symbol blocks and large Hangul/Hanja/CJK coverage values.
  - Includes compatibility/private-use values in parts of the table.
- Visible code-point literal count in this slice: `10757` (`0xNNNN` entries).

### 5. `__ucs4_to_ibm933sb_idx` and `__ucs4_to_ibm933sb` (Unicode -> single-byte IBM933)
- Declarations:
  - `static const struct gap __ucs4_to_ibm933sb_idx[]`
  - `static const unsigned char __ucs4_to_ibm933sb[]`
- Both are fully present in this chunk.
- Role:
  - Reverse mapping for single-byte side, with sparse Unicode ranges compacted via `idx` and resolved into one-byte output values.
- Observed characteristics:
  - Index table includes sentinel `{0xffff,0xffff,0}`.
  - Payload includes many direct byte values and repeated fallback-like byte `0x3f` (`'?'`) entries.
- Visible counts:
  - `__ucs4_to_ibm933sb_idx`: `25` `struct gap` rows.
  - `__ucs4_to_ibm933sb`: `279` byte literals.

### 6. `__ucs4_to_ibm933db_idx` (Unicode -> double-byte IBM933 index ranges)
- Declaration begins in this chunk:
  - `static const struct gap __ucs4_to_ibm933db_idx[]`
- Only partially present in this slice.
- Chunk ends mid-entry on line 4476 (`... .idx = -2286`), so closure and sentinel are not visible here.
- Visible row count before truncation: `1067` `struct gap` rows.

## Control Flow (within this chunk)
- No executable functions/macros with logic are defined in this slice.
- Runtime control flow is data-driven and implemented elsewhere in glibc iconv modules.
- From the visible data contract, expected consumer behavior is:
  1. Determine whether conversion path is SB or DB.
  2. For sparse domains, scan/select a `struct gap` range.
  3. Compute dense index with `idx` offset arithmetic.
  4. Read mapped byte(s) or UCS value from corresponding payload table.
  5. Use sentinel termination where present.

## Dependencies
- In-file dependencies visible in this chunk:
  - `struct gap` is reused by three index tables in this slice.
  - DB forward map depends on `__ibm933db_to_ucs4_idx` + `__ibm933db_to_ucs4` coupling.
  - SB reverse map depends on `__ucs4_to_ibm933sb_idx` + `__ucs4_to_ibm933sb` coupling.
- External dependencies:
  - `<stdint.h>` for fixed-width integer types.
  - `<gconv.h>` and glibc gconv/iconv runtime code that performs range search, index math, fallback/error handling, and byte emission.

## Risks / Quality Notes
1. Chunk boundary truncation
- This chunk is not syntactically self-contained (`brace delta` in-slice is positive; final table is open), so standalone parsing/compilation of this slice will fail.

2. Offset-index arithmetic sensitivity
- Extensive negative `idx` values mean consumer logic must do strict bounds-safe arithmetic. Any off-by-one/range-selection bug can index wrong code points or read out of bounds.

3. Ambiguous null/placeholder semantics
- `0x0000` and `0x3f` appear in mapping payloads. This chunk alone does not define whether each occurrence means valid mapping, replacement, or unmapped marker; behavior depends on conversion code and companion chunks.

4. Heavy static data footprint
- Large static tables increase binary/data size and can affect cache behavior; expected for legacy iconv tables but worth noting for constrained environments.

## Unresolved Cross-Chunk References
- To chunk `00002`:
  - Continuation and completion of `__ucs4_to_ibm933db_idx[]` (currently truncated).
  - Likely start of the corresponding payload table for Unicode->DB output.
- To chunk `00003`:
  - Remaining reverse DB mapping payload and file trailer (`#endif`) if not already completed in chunk 2.
- External unresolveds (outside this file/chunk):
  - Exact fallback/error semantics used by gconv runtime when an entry is absent or maps to placeholder-like values.

## Structural Metrics (this chunk only)
- Byte length analyzed: `262144`
- Decoded lines in slice: `4476`
- `static const` declarations visible: `6`
- Fully closed `static const` declarations in-slice: `5`
- Open/truncated declarations at end of slice: `1` (`__ucs4_to_ibm933db_idx[]`)
