# Chunk Research Report

- Worker slot: 8
- Chunk id: `chunk-132c2f05edad-00001-of-00003`
- Source: `sources/base-system/glibc/iconvdata/ibm937.h`
- Byte range: `0-262144`

## Scope Notes

This report covers only bytes `0..262143` of the source file. The chunk ends in the middle of a string literal inside `__ucs4_to_ibm937db`, so some structures are intentionally marked as partial and deferred to later chunks.

## Visible File Structure

- Header guard start:
  - `#ifndef _IBM937_H` (line 19)
  - `#define _IBM937_H 1` (line 20)
- Includes:
  - `<gconv.h>` (line 22)
  - `<stdint.h>` (line 23)
- Local type:
  - `struct gap { uint16_t start; uint16_t end; int32_t idx; };` (lines 25-30)

No conversion functions/macros are present in this chunk; only static data and index tables are visible.

## Visible APIs / Data Tables

### 1) `__ibm937sb_to_ucs4` (complete in this chunk)

- Declaration: line 33
- Type: `static const uint16_t __ibm937sb_to_ucs4[256]`
- Closed in chunk: yes (ends line 67)
- Count confirmed: 256 entries
- Purpose (inferred from naming/content): single-byte IBM937 codepoint to UCS-4 mapping.
- Characteristics:
  - Contains control mappings and ASCII-like mappings.
  - Uses `0x0000` in many positions, likely representing unmapped/reserved bytes.

### 2) `__ibm937db_to_ucs4_idx` (complete in this chunk)

- Declaration: line 69
- Type: `static const struct gap __ibm937db_to_ucs4_idx[]`
- Closed in chunk: yes (ends line 185)
- Count confirmed: 114 `struct gap` entries
- First entry: `{ .start = 0x4040, .end = 0x4040, .idx = -16448 }`
- Last entry: `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` (sentinel)
- Purpose: sparse range index for double-byte IBM937 input. Typical lookup pattern is range check then direct indexing via `table[code + idx]`.

### 3) `__ibm937db_to_ucs4` (complete in this chunk)

- Declaration: line 187
- Type: `static const uint16_t __ibm937db_to_ucs4[]`
- Closed in chunk: yes (ends line 2769)
- Count confirmed: 20636 `0x....` entries
- Purpose: flattened payload table consumed by `__ibm937db_to_ucs4_idx` ranges.
- Characteristics:
  - Includes many BMP CJK and related codepoints.
  - Contains dense valid regions and sparse `0x0000` holes for unmapped input bytes.

### 4) `__ucs4_to_ibm937sb_idx` (complete in this chunk)

- Declaration: line 2771
- Type: `static const struct gap __ucs4_to_ibm937sb_idx[]`
- Closed in chunk: yes (ends line 2775)
- Count confirmed: 2 entries
- Entries:
  - `{ .start = 0x0000, .end = 0x00ff, .idx = 0 }`
  - `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` sentinel
- Purpose: reverse single-byte mapping range index.

### 5) `__ucs4_to_ibm937sb` (complete in this chunk)

- Declaration: line 2777
- Type: `static const char __ucs4_to_ibm937sb[][1]`
- Closed in chunk: yes (ends line 2811)
- Count confirmed: 256 entries
- Purpose: UCS-4 (0x0000..0x00FF index domain) to IBM937 single-byte output.
- Characteristics:
  - Uses one-byte strings.
  - Contains many `"\x3f"` entries (question mark fallback) and some `"\x00"` entries.

### 6) `__ucs4_to_ibm937db_idx` (complete in this chunk)

- Declaration: line 2813
- Type: `static const struct gap __ucs4_to_ibm937db_idx[]`
- Closed in chunk: yes (ends line 2843)
- Count confirmed: 28 entries
- First entry: `{ .start = 0x00a7, .end = 0x00f7, .idx = -167 }`
- Last entry: `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` sentinel
- Purpose: sparse UCS-4 range index for reverse double-byte conversion.
- Notable covered ranges include:
  - Punctuation/symbol bands (`0x2010..0x203e`, `0x2103..0x22bf`, `0xfe30..0xfe6b`, `0xff01..0xff5e`)
  - Large CJK spans (`0x4e00..0x7e9c`, `0x7f36..0x8b9f`, ... `0x9e75..0x9fa4`)
  - Private Use Area segment (`0xe000..0xf842`)

### 7) `__ucs4_to_ibm937db` (partial in this chunk)

- Declaration: line 2845
- Type: `static const char __ucs4_to_ibm937db[][2]`
- Closed in chunk: no (continues beyond byte 262143)
- Visible entries counted in-chunk: 6352 two-byte literals
- Chunk ends mid-element/string literal:
  - Tail shows unfinished text after `"\x00\x00", "`

## Control Flow / Conversion Logic (Inferred from Data Design)

No executable conversion logic is present in this byte range, but table design implies standard glibc gconv lookup flow:

- Forward (IBM937 -> UCS4):
  - Single-byte path indexes directly into `__ibm937sb_to_ucs4[byte]`.
  - Double-byte path searches `__ibm937db_to_ucs4_idx` for containing range and computes flattened index using `.idx`.
- Reverse (UCS4 -> IBM937):
  - Single-byte reverse uses `__ucs4_to_ibm937sb_idx` + `__ucs4_to_ibm937sb`.
  - Double-byte reverse uses `__ucs4_to_ibm937db_idx` + `__ucs4_to_ibm937db`.

This chunk provides data needed for these branches but not the caller functions that enforce validity/error handling.

## Dependencies

- Direct header dependencies in this chunk:
  - `<stdint.h>` for fixed-width integer fields in `struct gap`.
  - `<gconv.h>` likely needed by sibling implementation units using these tables.
- Implicit dependency:
  - External converter code (likely in a corresponding `.c`/template include chain) that consumes these `static const` tables.

## Risks and Quality Observations

- Sparse tables use `0x0000` and `"\x00\x00"` as unmapped markers.
  - Risk: if consumer logic does not distinguish a legitimate NUL mapping vs unmapped sentinel, it may emit wrong output or accept invalid input.
- Reverse single-byte table contains many `"\x3f"` entries.
  - Risk: silent lossy conversion (replacement with `'?'`) if strict error mode is expected but caller does not enforce strictness.
- Large flattened arrays rely on arithmetic offsets from `struct gap.idx`.
  - Risk: any off-by-one/range-check bug in consumer code can produce out-of-bounds access.
- Chunk truncation at mid-literal confirms this table is incomplete here.
  - Risk for isolated analysis: cannot validate full size consistency between `__ucs4_to_ibm937db_idx` coverage and payload completion until later chunks are included.

## Unresolved Cross-Chunk References

Items requiring chunk `00002`/`00003` (or full file) to resolve:

- Completion of `__ucs4_to_ibm937db` after current cut point.
- Presence of additional tables after `__ucs4_to_ibm937db` (if any).
- `#endif` for `_IBM937_H` guard (not visible in this chunk).
- Any potential supplementary metadata/macros that constrain how `"\x00\x00"` and `"\x3f"` are interpreted.
- Full-file structural validation: whether all idx ranges are consistent with final payload length.

## Chunk-Local Conclusion

This chunk contains the core forward mapping payloads (`__ibm937sb_to_ucs4`, `__ibm937db_to_ucs4_idx`, `__ibm937db_to_ucs4`) and reverse index scaffolding plus partial reverse double-byte payload (`__ucs4_to_ibm937db`). The main unresolved work for the next chunks is finishing and validating the reverse double-byte table and end-of-file structural closure.
