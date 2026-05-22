# Chunk Research: `sources/base-system/glibc/iconvdata/cp932.c` (`chunk-d2c26238de19-00001-of-00002`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `325765` bytes.
- Chunk size observed: `262144` bytes.
- Chunk SHA-256: `4a45c3882cc5a0a783cac448788ff20c07b3c722a4aabb68ff4abc68ab422ba4`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This file is a glibc iconv mapping source for CP932.
- The visible chunk is almost entirely static lookup data used by table-driven conversion.
- No executable conversion functions are visible yet in this chunk.

## Visible APIs / declarations
Top-level visible declarations (line numbers are within the chunk text):

1. Headers
- `#include <dlfcn.h>` (line 19)
- `#include <stdint.h>` (line 20)
- `#include <wchar.h>` (line 21)

2. CP932-to-Unicode blocks (`uint16_t`)
- `static const uint16_t cjk_block1[703]` (line 23), comment range `0x8140..0x84be`
- `static const uint16_t cjk_block2[93]` (line 159), comment range `0x8740..0x879c`
- `static const uint16_t cjk_block3[94]` (line 185), comment range `0x889f..0x88fc`
- `static const uint16_t cjk_block4[4413]` (line 214), comment range `0x8940..0x9ffc`
- `static const uint16_t cjk_block5[2021]` (line 1290), comment range `0xe040..0xeaa4`
- `static const uint16_t cjk_block6[381]` (line 1790), comment range `0xed40..0xeefc`
- `static const uint16_t cjk_block7[396]` (line 1889), comment range `0xfa40..0xfc4b`

3. Unicode-to-CP932 blocks (`char[2]` bytes)
- `static const char from_ucs4_lat1[248][2]` (line 1991), comment range `0x0000..0x00f7`
- `static const char from_ucs4_greek[193][2]` (line 2043), comment range `0x0391..0x0451`
- `static const char from_ucs4_cjk[32657][2]` (line 2086), comment range `0x2010..0x9fa0` (starts here, not completed in this chunk)

## Visible data and structure details

### 1) `cjk_block*` tables
- These are sparse designated-initializer tables mapping CP932 code-space segments to Unicode code points (`uint16_t`).
- Many entries are omitted intentionally; omitted slots default to `0` in C static initialization.
- Block content includes:
- Symbols/punctuation/full-width forms (`cjk_block1`).
- Compatibility symbols and enclosed forms (`cjk_block2`).
- Large CJK ideograph coverage across multiple CP932 byte ranges (`cjk_block3` through `cjk_block7`).
- Vendor/compatibility zone values appear (examples include `0xfa0e`..`0xfa2d` in later blocks).

### 2) `from_ucs4_*` reverse tables
- These store 2-byte CP932 encodings as string literals (`"\xNN\xNN"`).
- For single-byte CP932 outputs, second byte is `\x00` (example: ASCII range in `from_ucs4_lat1`, and `0x00a5 -> "\\x5c\\x00"`).
- Tables are sparse with designated indexes; unmentioned slots default to `{0,0}` (unmapped marker inferred).
- `from_ucs4_cjk` begins in this chunk and contains thousands of explicit designated mappings, including extension lead bytes such as `0xfa`, `0xfb`, and various `0x87xx` zones.

### 3) Range/index conventions (inferred from visible data)
- Each table has a comment documenting source Unicode or CP932 start/end.
- Actual array lengths do not always equal a simple hex-range width, implying external index logic and sparse mapping strategy.
- The conversion implementation that interprets these tables is not visible in this chunk.

## Control flow in this chunk
- No functions, branches, loops, or call sites are present in the analyzed range.
- Effective "flow" is static initialization only.
- Runtime behavior depends on code outside this chunk that uses these arrays.

## Dependencies

### Compile-time dependencies visible here
- Standard headers: `dlfcn.h`, `stdint.h`, `wchar.h`.
- C designated initializer semantics are required (sparse table initialization).

### Runtime coupling inferred from visible content
- Other parts of `cp932.c` must provide:
- Indexing formulas from CP932 byte pairs to `cjk_block*` offsets.
- Reverse lookup logic that consumes `from_ucs4_*` and treats `{0,0}` as missing.
- Error-handling policy for unmapped values.

## Risks / fragility observed in this chunk
- Dense manual data risk: correctness depends on huge static maps; accidental edits are hard to review safely.
- Sparse-default ambiguity: `0`/`{0,0}` doubles as "no mapping" sentinel and requires careful consumer logic.
- Non-bijective reverse mapping risk: multiple Unicode points can map to same CP932 bytes (visible duplicate values exist), so round-trip behavior can be lossy by design.
- Extension-zone interoperability risk: presence of `0xfa`/`0xfb` and other vendor ranges may differ across non-glibc CP932 implementations.
- Chunk-boundary truncation: this chunk ends inside `from_ucs4_cjk`, so integrity/completeness cannot be validated without the next chunk.

## Unresolved cross-chunk references
Must inspect `chunk-d2c26238de19-00002-of-00002` to resolve:

1. Completion of `from_ucs4_cjk[32657][2]` initializer and its terminating `};`.
2. Any additional reverse tables beyond CJK (if present after this boundary).
3. Actual conversion code paths (functions/macros) using `cjk_block*` and `from_ucs4_*`.
4. Module wiring details likely related to iconv/gconv integration (headers imply more logic later).

## Evidence notes
- Chunk text length decoded to about `3709` lines.
- In-chunk brace count is unbalanced (`{` = 10, `}` = 9), consistent with a mid-initializer cut.
- Final visible line is a truncated mapping entry:
- `... [24778] = "\\xe3\\xf3", [24779] = "\\xe3\\xee", [24781] = "\\xe3\\xf1`
- This confirms the chunk ends inside a string literal/initializer sequence and continues in chunk 2.
