# Chunk Research: `sources/base-system/glibc/iconvdata/ibm1399.h` (chunk `d8148ba5d5ec-00001-of-00004`)

## Scope
- Analyzed byte range: `0-262144`.
- This chunk begins at file start and contains header/license text plus early table definitions.
- File size is larger (`961,516` bytes), so this chunk is partial and ends mid-table.

## Visible APIs / Types / Symbols

### Include guard and dependency
- Guard macros:
  - `#ifndef _IBM1399_H`
  - `#define _IBM1399_H 1`
- Includes:
  - `#include <stdint.h>`

### Type definition
- `struct gap`
  - Fields:
    - `uint32_t start;`
    - `uint32_t end;`
    - `int32_t idx;`
  - Purpose (inferred from usage): compact range descriptor for sparse double-byte mapping tables.

### Visible static data symbols
1. `static const uint32_t __ibm1399sb_to_ucs4[256]`
- Single-byte IBM1399 byte (`0x00..0xFF`) to UCS-4 mapping.
- Contains C0/C1 controls, ASCII-like mappings, half-width Katakana (`U+FF61..U+FF9F`), currency/punctuation variants (`U+20AC`, `U+203E`, etc.).
- Uses `0x0000001a` in multiple slots (likely substitution/control-style mapping; exact semantic depends on caller logic in other files).

2. `static const struct gap __ibm1399db_to_ucs4_idx[]`
- Sparse range index for double-byte codes.
- Entries visible:
  - `{ .start = 0x00004040, .end = 0x00004040, .idx = -16448 }`
  - `{ .start = 0x00004141, .end = 0x00006885, .idx = -16704 }`
  - `{ .start = 0x00006941, .end = 0x000089bd, .idx = -16891 }`
  - `{ .start = 0x0000b341, .end = 0x0000d54c, .idx = -27518 }`
  - `{ .start = 0x0000d641, .end = 0x0000d795, .idx = -27762 }`
  - `{ .start = 0x0000d88c, .end = 0x0000daeb, .idx = -28008 }`
  - `{ .start = 0x0000dc62, .end = 0x0000dc65, .idx = -28382 }`
  - `{ .start = 0x0000dda4, .end = 0x0000e146, .idx = -28700 }`
  - `{ .start = 0x0000e270, .end = 0x0000e4cc, .idx = -28997 }`
  - `{ .start = 0x0000e5a3, .end = 0x0000e7cc, .idx = -29211 }`
  - `{ .start = 0x0000e861, .end = 0x0000eae4, .idx = -29359 }`
  - `{ .start = 0x0000eb77, .end = 0x0000eb78, .idx = -29505 }`
  - `{ .start = 0x0000ec44, .end = 0x0000eccd, .idx = -29708 }`
  - Sentinel: `{ .start = 0xffffffff, .end = 0xffffffff, .idx = 0 }`

3. `static const uint32_t __ibm1399db_to_ucs4[]`
- Large double-byte IBM1399 to UCS-4 table.
- Starts with punctuation and script blocks (Greek, Cyrillic, full-width forms, kana, symbols, box drawing) and then extensive Han ideograph mappings.
- Contains many `0x00000000` entries denoting unmapped/unused positions in the flattened sparse-index scheme.
- This array is not complete in this chunk; chunk terminates during this initializer.

## Visible Data Patterns
- Mix of:
  - Direct BMP code points (`U+0000..U+FFFF`).
  - CJK compatibility/private-use-like values used by IBM mappings (`U+F9xx`, `U+FAxx` entries visible).
  - Supplementary-plane code points (`> U+FFFF`, e.g., `0x0002A6B2`) encoded as 32-bit UCS-4 values.
- Table design indicates two-level handling:
  - Single-byte map via fixed-size 256-entry array.
  - Double-byte map via `gap` range compression + flattened value array.

## Control Flow (Inferred from Data Contract)
No executable functions appear in this chunk, but data implies standard lookup flow used by iconv charmap backends:
1. Determine whether input byte sequence is single-byte or double-byte (logic outside this chunk).
2. For single-byte: index directly into `__ibm1399sb_to_ucs4[byte]`.
3. For double-byte:
  - Locate matching `struct gap` range where `start <= code <= end`.
  - Compute flattened index using `code + idx` (negative `idx` values make sparse ranges dense).
  - Fetch UCS-4 from `__ibm1399db_to_ucs4[computed_index]`.
4. Interpret `0x00000000`/special entries according to conversion runtime (error, unassigned, or substitution behavior decided outside this file).

## Dependencies
- Direct compile-time dependency:
  - `<stdint.h>` for fixed-width integer types.
- Runtime/semantic dependencies (not present in this chunk):
  - IBM1399 gconv implementation code that consumes these tables.
  - Error/substitution policy in glibc iconv framework (e.g., handling of unmapped zeros and control/substitute values).

## Risks / Quality Notes
1. Ambiguity of sentinel/unmapped values without consumer code
- `0x00000000` appears both as a legitimate Unicode value and likely “no mapping” placeholder in dense tables; correctness depends on caller-side checks.

2. Special value usage (`0x001A`)
- `__ibm1399sb_to_ucs4` uses `U+001A` repeatedly; if consumers treat it as a valid mapped character versus substitution marker differently, behavior may vary.

3. Sparse index fragility
- Correctness depends on exact alignment between `__ibm1399db_to_ucs4_idx` ranges and offsets into `__ibm1399db_to_ucs4`; any edit drift introduces silent mapping corruption.

4. Chunk boundary truncation
- The double-byte table is incomplete in this chunk, so full validation of index coverage and terminal bounds is not possible here.

## Unresolved Cross-Chunk References
- Remaining portion of `__ibm1399db_to_ucs4[]` (continues past byte `262144`).
- Any reverse-mapping tables (likely UCS4→IBM1399) are not visible in this chunk.
- Closing `#endif` for include guard is not visible.
- Any helper macros/structures/functions appearing later in file are out of scope.
- Full consistency checks needed across later chunks:
  - final array length,
  - relationship between gap ranges and data-table bounds,
  - presence of reverse lookup structures and their gap/index schemes.

## Worker Constraints Compliance
- No web browsing used.
- Only requested byte range researched.
- Only chunk report output file under `Docs/researches/chunks/...` was created/modified.
- No per-file merged report was generated.
