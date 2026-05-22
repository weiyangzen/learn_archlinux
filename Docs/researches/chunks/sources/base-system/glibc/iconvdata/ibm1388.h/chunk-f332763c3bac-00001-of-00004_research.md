# Chunk Research: `sources/base-system/glibc/iconvdata/ibm1388.h` (`chunk-f332763c3bac-00001-of-00004`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `822594` bytes.
- Chunk size observed: `262144` bytes.
- Chunk SHA-256: `45d363ad61be1462fa41b2dd33e63a78edc933adebe8fc1da4c3489a5262d9a2`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This header contains static mapping tables used by glibc `iconvdata` for IBM1388 character set conversion.
- Visible content is data-centric: one small helper struct and large constant lookup tables.
- No function bodies are present in this range; runtime conversion logic is expected in the including conversion implementation.

## Visible APIs / declarations
Top-level items visible in this chunk:

1. Header guard
- `#ifndef _IBM1388_H` (line 20)
- `#define _IBM1388_H 1` (line 21)

2. Range-index helper type
- `struct gap` (line 23) with fields:
- `uint16_t start;`
- `uint16_t end;`
- `int32_t idx;`

3. Single-byte to Unicode table
- `static const uint16_t __ibm1388sb_to_ucs4[256] = { ... };` (starts line 30, closes line 96)
- Exactly 256 hex values are present in initializer.

4. Double-byte range index table
- `static const struct gap __ibm1388db_to_ucs4_idx[] = { ... };` (starts line 98, closes line 110)
- 10 entries are visible, including terminal sentinel `{ .start = 0xffff, .end = 0xffff, .idx = 0 }`.

5. Double-byte to Unicode data table
- `static const uint16_t __ibm1388db_to_ucs4[] = { ...` (starts line 112)
- Initializer is not closed within this chunk (continues into later chunks).

## Visible data and structure

### `__ibm1388sb_to_ucs4[256]`
- Full 256-entry SBCS mapping table is complete in this chunk.
- Contains control mappings in low byte region and many printable mappings (ASCII-like Latin letters/digits, punctuation).
- Several entries are `0x0000`, which likely represent unmapped/invalid single-byte positions for this encoding.

### `__ibm1388db_to_ucs4_idx[]`
- Acts as sparse range metadata for DBCS byte-pair domains; each record maps an encoded interval to an offset adjustment (`idx`) used to address the dense data array.
- Visible entries:
- `{ start=0x4040, end=0x4040, idx=-16448 }`
- `{ start=0x4141, end=0x6c9f, idx=-16704 }`
- `{ start=0x6d41, end=0x804e, idx=-16865 }`
- `{ start=0x8141, end=0xcc67, idx=-17107 }`
- `{ start=0xcd41, end=0xcea6, idx=-17324 }`
- `{ start=0xcf41, end=0xeffe, idx=-17478 }`
- `{ start=0xf641, end=0xf790, idx=-19080 }`
- `{ start=0xf847, end=0xf8f0, idx=-19262 }`
- `{ start=0xfbd0, end=0xfc99, idx=-19997 }`
- Sentinel `{ start=0xffff, end=0xffff, idx=0 }`

### `__ibm1388db_to_ucs4[]`
- Very large DBCS-to-Unicode lookup payload begins here and dominates chunk content.
- Visible content includes many mapped code points from multiple script/symbol blocks (examples present in this chunk include Greek, Cyrillic, fullwidth forms, kana, bopomofo, box drawing, Arabic blocks, CJK ideographs, and numerous symbols), interleaved with `0x0000` gaps.
- Chunk ends mid-initializer with trailing fragment `..., 0x0000, 0x`.

## Control flow
- No executable control flow exists in this chunk.
- Behavior is table-driven: conversion routines elsewhere will read these static arrays, likely using `__ibm1388db_to_ucs4_idx` to compute offsets into `__ibm1388db_to_ucs4`.
- The sentinel in the `struct gap` array suggests iterative lookup across ranges until end marker.

## Dependencies

### Type and include dependencies visible from chunk
- Uses fixed-width integer types (`uint16_t`, `int32_t`), implying dependence on standard integer typedef availability from includer context.
- Header guard indicates this file is intended for inclusion into other conversion code, not standalone compilation unit.

### External runtime dependency (inferred)
- Actual conversion procedures are not visible in this byte range; they must exist in other glibc iconvdata files that consume these tables.

## Risks and fragility
- Data integrity risk: this file is a massive table artifact; small accidental edits can silently corrupt charset mappings.
- Ambiguity of `0x0000`: consumer must distinguish legitimate NUL mapping vs unmapped sentinel semantics to avoid incorrect conversions.
- Sparse-index correctness risk: incorrect `idx` or range boundaries in `__ibm1388db_to_ucs4_idx` would misalign lookups into `__ibm1388db_to_ucs4`.
- Partial-chunk limitation: `__ibm1388db_to_ucs4` is incomplete here, so total size, closing syntax, and any subsequent reverse-mapping tables cannot be validated yet.

## Unresolved cross-chunk references
Items requiring `chunk-00002` and later for full understanding:

1. Completion of `__ibm1388db_to_ucs4[]` initializer and its final element count.
2. Presence of additional tables likely needed for reverse conversion (e.g., UCS4-to-IBM1388 mappings) beyond this chunk.
3. Closing `#endif` for `_IBM1388_H` guard (not visible in this chunk).
4. Any auxiliary index tables/macros declared after this chunk boundary.

## Evidence notes
- Total decoded lines in this chunk: `7691`.
- In-isolation brace balance is `+1` (`{` minus `}`), consistent with an open initializer continuing into next chunk.
- `#endif` is not visible within byte `0-262144`.
