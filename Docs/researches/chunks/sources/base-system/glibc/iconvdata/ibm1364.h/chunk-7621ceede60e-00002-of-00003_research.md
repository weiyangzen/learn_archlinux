# Chunk Research Report

- Worker slot: 12
- Chunk id: `chunk-7621ceede60e-00002-of-00003`
- Source: `sources/base-system/glibc/iconvdata/ibm1364.h`
- Byte range analyzed: `262144-524288` (inclusive start, exclusive end)
- Scope constraint: only this chunk was inspected.

## 1) Visible APIs / Declarations

This chunk is data-only (no functions/macros defined here) and is in the middle of the header.

Visible declaration boundaries inside this chunk:

1. Tail of a prior `uint16_t` mapping array (name not visible in this chunk) finishes at logical line 289 with `};`.
2. `static const struct gap __ucs4_to_ibm1364sb_idx[]` starts at line 291 and ends at line 314.
3. `static const char __ucs4_to_ibm1364sb[][1]` starts at line 316 and ends at line 347.
4. `static const struct gap __ucs4_to_ibm1364db_idx[]` starts at line 349 and ends at line 368.
5. `static const char __ucs4_to_ibm1364db[][2]` starts at line 370 and continues past chunk end (not closed in this chunk).

Notes on cross-chunk type/API visibility:

- `struct gap` is used by two tables in this chunk, but its type definition is not present in this slice (it is in another chunk).

## 2) Data / Configuration Content

### 2.1 Trailing part of prior `uint16_t` table (unknown identifier in this chunk)

- Chunk starts in the middle of numeric literals: `c, 0xe3ed, 0xe3ee, ...`.
- Visible content shows many BMP code points, with dense ranges and frequent `0x0000` holes.
- Large runs of private-use area values are visible (for example around `0xe468...`, `0xe524...`, `0xe5e0...`, `0xe69c...`).
- This table closes at line 289.

Interpretation:

- This is the continuation/final segment of the forward mapping array that began in the previous chunk.
- `0x0000` entries likely denote unmapped slots for source codes that do not convert.

### 2.2 `__ucs4_to_ibm1364sb_idx` (reverse single-byte index map)

- Contains range-compression metadata from Unicode to single-byte IBM1364.
- Uses sparse ranges with an additive `.idx` offset.
- Ends with sentinel `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`.

Observed ranges include:

- ASCII/control block: `0x0000..0x009f`
- Isolated symbols: `0x00a2`, `0x00a6`, `0x00ac`, `0x2022`, `0x203c`, `0x203e`, `0x20a9`, etc.
- Halfwidth compatibility ranges around `0xffa0..0xffee` in multiple segments.

### 2.3 `__ucs4_to_ibm1364sb[][1]` (reverse single-byte payload)

- One-byte encoded outputs for the index ranges above.
- Contains explicit byte values such as control/ASCII compatible bytes, EBCDIC-like placements, and many `"\x3f"` entries.

Important behavior encoded in data:

- `"\x3f"` appears repeatedly, indicating fallback substitution to `0x3F` (`?`) for representational gaps in this reverse map.
- Not every entry is fallback; many Unicode code points map to concrete single-byte codes.

### 2.4 `__ucs4_to_ibm1364db_idx` (reverse double-byte index map)

- Range index for Unicode to double-byte IBM1364 mapping.
- Covers broad script/blocks including:
  - `0x00a1..0x01c2`
  - `0x0391..0x0451`
  - `0x1100..0x11f9` (Hangul Jamo range)
  - `0x3000..0x327f`, `0x3380..0x33dd`
  - `0x4e00..0x7e9c`, `0x7f36..0x8b9a`, `0x8c37..0x947f`, `0x9577..0x9f9c`
  - `0xac00..0xd7a3` (Hangul syllables)
  - `0xe000..0xe757` (PUA)
  - `0xf843..0xfa0b`, `0xff01..0xffe6`
- Ends with sentinel `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`.

### 2.5 `__ucs4_to_ibm1364db[][2]` (reverse double-byte payload)

- Starts in this chunk but does not terminate within this chunk.
- Entries are 2-byte encoded results represented as string literals (for example `"\x49\x5c"`, `"\x41\x76"`, ...).
- `"\x00\x00"` occurs heavily, representing unmapped/unavailable Unicode points for this reverse direction.
- Visible chunk includes long dense subranges with patterned lead bytes (`0x4a`, `0x4c`, `0x4d`, `0x4e`, `0x44`, `0x45`, etc.), consistent with contiguous code-page regions.
- Chunk ends mid-initializer; no closing `};` is visible.

## 3) Control Flow / Lookup Mechanics (Inferred from Layout)

No executable control flow is present in this chunk. Data structure strongly implies standard glibc iconv table lookup behavior:

1. For UCS4->IBM1364 single-byte attempt:
   - Locate a matching range in `__ucs4_to_ibm1364sb_idx`.
   - Compute linearized position via `.idx` adjustment.
   - Fetch one-byte result from `__ucs4_to_ibm1364sb`.

2. For UCS4->IBM1364 double-byte attempt:
   - Locate range in `__ucs4_to_ibm1364db_idx`.
   - Compute linearized position.
   - Fetch 2-byte result from `__ucs4_to_ibm1364db`.

3. Unmapped behavior likely encoded as:
   - `"\x00\x00"` for no double-byte mapping.
   - Sometimes `"\x3f"` in single-byte table for substitution mapping.

## 4) Dependencies

Visible/inferred dependencies within this chunk:

- Depends on `struct gap` definition from another part of the header.
- Depends on consumer code (elsewhere in glibc iconvdata) that interprets `.idx` math and sentinel semantics.
- Depends on contiguous completeness of `__ucs4_to_ibm1364db` across chunk boundaries; this chunk alone cannot provide full reverse double-byte mapping.

No external library calls or runtime APIs are declared in this slice.

## 5) Risks and Quality Concerns

1. Boundary truncation risk:
   - Chunk begins and ends inside table initializers, so local-only review cannot validate full initializer integrity.

2. Ambiguous zero payload semantics:
   - `"\x00\x00"` in reverse DB table appears to mean unmapped; if consumer logic misinterprets zero as valid output bytes, conversion bugs can occur.

3. Substitution policy asymmetry:
   - Single-byte reverse table contains explicit `"\x3f"` substitutions while DB reverse table uses mostly `"\x00\x00"`; caller policy must consistently decide whether to substitute or fail.

4. Index arithmetic safety:
   - Negative `.idx` values are expected; consumer must clamp/check computed indexes to avoid out-of-bounds access on malformed input paths.

## 6) Unresolved Cross-Chunk References

Items not resolvable from this chunk alone:

- Name and full body of the `uint16_t` table that ends at line 289 (it starts in previous chunk).
- Completion of `__ucs4_to_ibm1364db[][2]` table (continues into next chunk).
- Any subsequent declarations after the truncated tail of this chunk (potential further tables, include-guard end, etc.).
- Exact call sites/conversion routines that consume these tables (not present here).

## 7) Evidence Notes

- Extracted chunk length: exactly `262144` bytes.
- Reconstructed logical lines in extracted text: `3726`.
- First visible bytes in this chunk: starts mid-token (`"c, 0xe3ed, 0xe3ee,..."`).
- Last visible bytes in this chunk: ends mid-entry within `__ucs4_to_ibm1364db` (`... "\x5a\x6d", "\x00\x00", "\x00\x00", `).
