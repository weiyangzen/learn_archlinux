# Chunk Research: `sources/base-system/glibc/iconvdata/ibm1388.h` (chunk-f332763c3bac-00002-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1388.h`
- Byte range inspected: `262144-524288`
- Analysis strictly limited to this chunk.

## High-Level Summary
This chunk is predominantly static mapping data used by glibc iconv for IBM1388 conversion tables. It contains:
- The tail of a prior `uint16`-style UCS4 mapping table (starts before this chunk, ends at chunk line 3592 with `};`).
- Complete definitions of two UCS4-to-IBM1388 index tables (`struct gap` arrays):
  - `__ucs4_to_ibm1388sb_idx` (single-byte domain)
  - `__ucs4_to_ibm1388db_idx` (double-byte domain)
- Complete definition of `__ucs4_to_ibm1388sb[][1]` (single-byte result table).
- Beginning and large body of `__ucs4_to_ibm1388db[][2]` (double-byte result table), but not its end; the chunk terminates mid-string literal.

No executable functions or control statements are present in this slice; behavior is data-driven.

## Visible APIs / Data Structures

### 1. Tail of previous mapping table (continuation from prior chunk)
- Chunk lines `1-3592` are numeric hex entries like `0x8c5f`, `0xfec9`, `0xe78d`, with many `0x0000` holes.
- This table closes at chunk line `3592` with `};`.
- Since declaration header is out-of-chunk, exact symbol name/type is unresolved here.

### 2. `__ucs4_to_ibm1388sb_idx`
- Declared at chunk lines `3594-3612`.
- Type: `static const struct gap []`.
- Purpose: range compression index from UCS4 codepoint ranges into linear offsets for `__ucs4_to_ibm1388sb`.
- Sentinel terminator present:
  - `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` at line `3611`.
- Sample ranges:
  - `0x0000..0x00a3`
  - sparse Latin-1 ranges through `0x00ff`
  - `0x203e..0x203e`

### 3. `__ucs4_to_ibm1388sb`
- Declared at chunk lines `3614-3646`.
- Type: `static const char [][1]`.
- One-byte output entries encoded as string literals (`"\xNN"`).
- Includes many fallback/unmapped placeholders `"\x3f"` (ASCII `?`), indicating substitution behavior at table level for unsupported single-byte codepoints.
- Table appears complete in this chunk and closes with `};` at line `3646`.

### 4. `__ucs4_to_ibm1388db_idx`
- Declared at chunk lines `3648-3667`.
- Type: `static const struct gap []`.
- Purpose: range compression index for UCS4-to-double-byte IBM1388 mapping table `__ucs4_to_ibm1388db`.
- Sentinel terminator present:
  - `{ .start = 0xffff, .end = 0xffff, .idx = 0 }` at line `3666`.
- Includes broad Unicode coverage windows:
  - `0x00a4..0x02d9`, `0x0391..0x0451`, `0x0600..0x06ff`, `0x338e..0xa4cf`, `0xe000..0xe864`, `0xfe30..0xffe5`, etc.

### 5. `__ucs4_to_ibm1388db`
- Declared at chunk line `3669` as `static const char __ucs4_to_ibm1388db[][2] =`.
- Entries are two-byte literals (`"\xNN\xNN"`), with frequent `"\x00\x00"` as unmapped sentinel.
- Observed start (line `3671`) includes mixed mapped/unmapped values (`"\x45\x88"`, `"\x00\x00"`, `"\x44\x6a"`, ...).
- Observed tail of chunk (lines `5440-5511`) remains inside this initializer.
- Chunk ends mid-token at line `5511` (`"\x...` not closed), confirming incomplete table in this slice.

## Control Flow (Data-Driven)
There is no procedural control flow in this chunk. Runtime conversion logic is expected elsewhere and likely does:
1. Select SB vs DB mapping path.
2. Locate containing `.start/.end` interval in `__ucs4_to_ibm1388sb_idx` or `__ucs4_to_ibm1388db_idx`.
3. Compute dense index using `idx` adjustment.
4. Read mapped byte(s) from `__ucs4_to_ibm1388sb` or `__ucs4_to_ibm1388db`.
5. Treat `0x3f` (SB) or `0x0000` (DB) as non-roundtrippable/unmapped indicators, depending on caller policy.

This flow is inferred from standard glibc iconv table patterns; execution code is out of chunk.

## Dependencies

### Internal symbol/type dependencies
- `struct gap` type definition is required but not defined in this slice (must exist in earlier/later part of file or included headers).
- Symbols likely consumed by IBM1388 converter implementation generated/compiled with this header.

### External/runtime dependencies
- glibc iconv core conversion routines use these tables.
- Error/substitution semantics for unmapped codepoints depend on caller/converter logic, not solely on this table.

## Risks and Observations
- Heavy reliance on sentinels and sparse offsets means any off-by-one in range/index logic outside this chunk can corrupt mapping results.
- `"\x00\x00"` as DB unmapped marker is ambiguous without consumer contract; if consumer fails to guard it, invalid output bytes could leak.
- `"\x3f"` substitution in SB table bakes in replacement at data level for many entries, potentially reducing strict-error behavior unless logic distinguishes explicit mapping to `?` from fallback.
- This chunk is not syntactically self-contained (cut mid-initializer), so standalone parsing/compilation from chunk content alone is impossible.

## Unresolved Cross-Chunk References
1. Declaration header and symbol name/type for the large numeric table that ends at line `3592` are in chunk `00001`.
2. Complete body and closing `};` of `__ucs4_to_ibm1388db` are in chunk `00003` (or beyond), since this slice ends mid-entry.
3. Any reverse mapping tables (IBM1388 -> UCS4) and converter macros/functions are outside this chunk.
4. Definition location of `struct gap` is outside this slice.

## Evidence Anchors (chunk-local line numbers)
- Prior table closes: line `3592`.
- `__ucs4_to_ibm1388sb_idx`: `3594-3612`.
- `__ucs4_to_ibm1388sb`: `3614-3646`.
- `__ucs4_to_ibm1388db_idx`: `3648-3667`.
- `__ucs4_to_ibm1388db` begins: `3669`; continues through `5511` (truncated by byte-range boundary).
