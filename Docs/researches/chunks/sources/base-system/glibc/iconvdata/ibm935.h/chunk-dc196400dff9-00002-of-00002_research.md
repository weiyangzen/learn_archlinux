# Chunk Research: `sources/base-system/glibc/iconvdata/ibm935.h` (chunk-dc196400dff9-00002-of-00002)

## Scope
- File: `sources/base-system/glibc/iconvdata/ibm935.h`
- Byte range: `262144-399511` (inclusive start, EOF end)
- Approximate line span in full file: `4541-6520`
- This chunk starts and ends cleanly at file EOF, but starts mid-initializer from prior chunk.

## Visible APIs / Declarations
This chunk contains no functions or macros. It only contributes static mapping data used by the iconv conversion implementation:

1. Tail of a `struct` range/index table (name declared in earlier chunk)
- Entry shape is visible as:
  - `{ .start = <UCS4>, .end = <UCS4>, .idx = <signed offset> },`
- The table terminates in this chunk with sentinel:
  - `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`
- Then closed with `};`.

2. Full declaration of a reverse mapping table:
- `static const char __ucs4_to_ibm935db[][2] = { ... };`
- Each element is a 2-byte string literal (`"\xNN\xNN"`) representing one IBM935 double-byte code unit pair.
- This table runs from shortly after chunk start through near EOF.

3. Header guard closure
- `#endif /* ibm935.h */`

## Data Layout and Semantics
### 1) Range-index table tail (UCS4 lookup indexer)
- This appears to be a compressed lookup index for Unicode code-point ranges.
- `.start`/`.end` encode inclusive UCS4 intervals.
- `.idx` is a precomputed arithmetic offset that, when added to a UCS4 value, yields an index into `__ucs4_to_ibm935db`.
- The portion in this chunk covers high Unicode blocks including:
  - CJK ranges in the `0x8Fxx`-`0x9Fxx` region,
  - private-use and full-width/symbol ranges such as `0xE000-0xE757`, `0xFF01-0xFF5E`, `0xFFE0-0xFFE5`.
- Sentinel `0xffff` marks termination for runtime scan/binary search logic (implemented outside this header).

### 2) `__ucs4_to_ibm935db` mapping payload
- Dense, static payload of 2-byte encoded values.
- The table includes:
  - Many contiguous byte-pair progressions (e.g., long blocks from `0x79xx` onward in lexicographic byte order),
  - Non-contiguous explicit mappings for symbols/compatibility points,
  - Duplicates for some code points (at least one repeated pair appears earlier in the chunked excerpt, e.g., `"\x44\x4a"` repeated in close proximity), likely reflecting aliasing/compatibility mappings upstream in Unicode selection.
- Because each element is exactly 2 bytes, consumers can index directly and emit fixed-width DBCS output for mapped characters.

## Inferred Control Flow (from data contract)
No executable control flow is defined in this chunk, but data shape implies the runtime algorithm used elsewhere:

1. Converter receives a UCS4 code point.
2. It finds a matching range in the range-index table.
3. It computes dense index `i = codepoint + idx`.
4. It reads `__ucs4_to_ibm935db[i]` to obtain output bytes.
5. If no range matches (or sentinel reached), conversion reports unmappable input.

This is typical glibc iconv table-driven conversion behavior and consistent with this chunk’s structure.

## Dependencies
### Internal dependencies (same file, other chunk)
- The range-index table declaration name and its leading entries are not in this chunk; this chunk only contains its continuation and terminator.
- Any single-byte (SBCS) mapping arrays or forward IBM935->UCS4 tables are outside this chunk.

### External dependencies (outside file)
- Consumer code in glibc iconv modules depends on these exact table names and layouts.
- `struct` type for range entries (likely `struct gap` or equivalent used across iconvdata headers) is defined elsewhere and not visible here.

## Risks / Maintenance Concerns
1. Index-coupling fragility
- `.idx` values are tightly coupled to exact ordering/length of `__ucs4_to_ibm935db`.
- Any insertion/removal/reordering in table payload without regenerating `.idx` ranges can silently corrupt mappings.

2. Sentinel correctness reliance
- Runtime lookup likely depends on final `{0xffff,0xffff,0}` terminator.
- Accidental truncation or malformed final entry could cause out-of-bounds scan behavior in consumers.

3. Duplicate/alias mapping ambiguity
- Repeated byte pairs may be intentional, but manual edits risk introducing unintended duplicates or collisions.
- Without generator provenance in chunk, correctness is difficult to audit by inspection.

4. Data-only review difficulty
- Very large literal tables are hard to review manually; regression risk is high if edited directly rather than generated.

## Unresolved Cross-Chunk References
The following items require chunk `00001-of-00002` (or file-level context) for full interpretation:

1. Exact declaration/type name of the range-index array whose tail appears here.
2. Any comments documenting generation source/version for these tables.
3. Companion tables for IBM935 conversion direction(s), especially:
- IBM935 -> UCS4 mapping arrays,
- SBCS/DBCS split handling.
4. Inclusion site(s) and macros/functions that consume `__ucs4_to_ibm935db`.

## What This Chunk Conclusively Adds
- Completes the UCS4 range-index mapping table with terminal sentinel.
- Defines the full `__ucs4_to_ibm935db` 2-byte reverse mapping array.
- Closes `ibm935.h` header guard (end of file).
