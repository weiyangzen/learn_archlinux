# Chunk Research: `ibm933.h` (chunk-6e74f1d4557d-00002-of-00003)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm933.h`
- Byte range analyzed: `262144-524288`
- Analysis is limited to this slice only; both chunk boundaries cut through larger declarations/initializers.

## Visible APIs / Config / Data

### 1. Tail of a `struct gap`-style range index table (declaration header not visible)
- The chunk starts mid-line (`1 },`), so the table name/type declaration is in chunk 1.
- Immediately visible content is a long sequence of entries shaped like:
  - `{ .start = 0xXXXX, .end = 0xXXXX, .idx = -NNNNN },`
- This table is fully closed in this chunk with:
  - Sentinel entry: `{ .start = 0xffff, .end = 0xffff, .idx =      0 }`
  - Closing brace: `};`
- Quantitative profile within this chunk:
  - Visible range entries: `4219`
  - Single-point ranges (`start == end`): `2886`
  - Multi-point ranges: `1333`
- The final visible non-sentinel ranges include high Unicode/compatibility bands such as:
  - `0xe000..0xe757`
  - `0xf843..0xf86e`
  - `0xf900..0xfa0b`
  - `0xff01..0xff5e`
  - `0xffe0..0xffe6`

### 2. `static const char __ucs4_to_ibm933db[][2] = { ...`
- This declaration begins in this chunk (line-local position around slice line `4224`).
- It is a 2-byte mapping table encoded as string literals like `"\x49\x5c"`.
- Table is not closed before chunk end; initialization continues into chunk 3.
- Visible hex-pair literal count in this chunk: `3116`.

## Control Flow (inferred from visible data contracts)
No functions are present in this slice. Runtime behavior is implemented elsewhere in iconv conversion code. Based on the visible table formats:

1. Unicode scalar input is expected to be range-located via the preceding gap index table.
2. Dense index is expected to be computed using `.idx` offset arithmetic.
3. A 2-byte IBM933 code is then fetched from `__ucs4_to_ibm933db[][2]`.
4. Sentinel `{0xffff,0xffff,0}` likely terminates linear/iterative range scans.

## Dependencies
- Depends on prior declarations outside this slice:
  - `struct gap` type definition (not visible here).
  - Symbol name of the just-closed range table (not visible here).
- Depends on downstream glibc `iconvdata` conversion logic for:
  - Range search strategy.
  - Index arithmetic and bounds checks.
  - Emission/error policy for mapped/unmapped cases.
- Uses C raw-byte table conventions (`"\xNN\xNN"`) that rely on consumers treating entries as opaque bytes, not text.

## Risks / Observations
1. Seam truncation at both ends
- Start of chunk is mid-entry; end of chunk is mid-table. Any tooling that assumes syntactic completeness per chunk will fail.

2. Signed offset indexing risk
- Large negative `.idx` values require careful arithmetic; consumer bugs can cause out-of-bounds indexing.

3. Sentinel dependence
- Correct handling of sentinel entry is mandatory; bad termination logic can overrun the range table.

4. Ambiguous unmapped representation (cross-slice unknown)
- This chunk shows encoded byte pairs but does not include full table completion, so exact unmapped placeholder conventions cannot be confirmed from this slice alone.

## Unresolved Cross-Chunk References
- From chunk 1:
  - Table declaration header and earlier entries for the just-closed range index table.
  - Any earlier related tables/macros/types used by this section.
- Into chunk 3:
  - Remainder and closure of `__ucs4_to_ibm933db[][2]`.
  - Any subsequent tables/trailer guards.
- External (other files):
  - Actual conversion routines that consume these data tables.

## Structural Metrics (this chunk only)
- Byte length: `262144`
- Decoded lines in slice: `4745`
- `static const` declarations visible: `1`
- `#define`/`#include`/`struct` declarations visible: `0`
- `struct gap`-style entries visible: `4219`
- Closed declarations in-slice: `1` (the preceding range-index table)
- Open declarations at chunk end: `1` (`__ucs4_to_ibm933db[][2]`)
