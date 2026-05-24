## `sources/base-system/glibc/iconvdata/ibm932.h`

### Purpose
Defines static lookup tables for GNU libc `iconv` conversion between IBM932 (Japanese code page, mixed single-byte + double-byte) and UCS-4/Unicode.

### Important Symbols / Data Layout
- `struct gap { uint16_t start, end; int32_t idx; }`
  - Range-compression metadata for table indexing.
- `__ibm932sb_to_ucs4[]`
  - Single-byte IBM932 byte (`0x00..0xFF`) to UCS-4 mapping.
- `__ibm932db_to_ucs4_idx[]` + `__ibm932db_to_ucs4[]`
  - Double-byte range index table + flattened mapping table.
  - Sentinel terminator entry `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`.
- `__ucs4_to_ibm932sb_idx[]` + `__ucs4_to_ibm932sb[]`
  - Reverse single-byte mapping (UCS-4 to IBM932 SBCS region).
- `__ucs4_to_ibm932db[][2]`
  - Reverse double-byte mapping as `(UCS-4, IBM932 code)` pairs.
  - Includes many BMP ideographs/symbols, compatibility code points (`FAxx/F9xx`), and private-use mappings (`U+E000..`).

### Dependencies
- `#include <gconv.h>`
- `#include <stdint.h>`
- Pure data header; no functions.

### Integration Role
Acts as a data backend for IBM932 `gconv` module logic (decode/encode paths) in glibc iconvdata. Conversion code uses these tables for fast byte-to-Unicode and Unicode-to-byte lookup, including dense ranges and sparse exceptions.

### Risks / Edge Cases
- `0x0000` entries mark unmapped/invalid positions; callers must treat as conversion failure or fallback.
- Non-bijective mappings exist (some Unicode points collapse to same IBM932 code), so round-trip fidelity is not guaranteed for all characters.
- Private-use and compatibility mappings can produce behavior differences across platforms/fonts.
- Any manual edits are high risk: off-by-one in `gap.idx` or ordering errors can silently corrupt conversion results.

### Study Notes
- IBM932 here is explicitly split into SBCS + DBCS handling.
- `gap` indexing pattern implies computed index like `table[code + idx]` for covered ranges.
- Reverse DBCS table is large and sparse by Unicode space; practical use is likely search-based rather than direct indexing.
- This file is essentially generated/curated mapping data; validation should rely on conversion test vectors, not manual inspection.
