# Chunk Research: `sources/base-system/glibc/iconvdata/ibm939.h` (chunk-a907fb98c3de-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm939.h`
- Byte range analyzed: `262144-477715`
- Chunk size: `215571` bytes
- Coverage position: tail chunk (includes end of file)

## Visible APIs / Symbols / Data

### 1) Tail of a range-index table (declaration starts in prior chunk)
- This chunk starts in the middle of an initializer containing entries of the form:
  - `{ .start = 0xXXXX, .end = 0xXXXX, .idx = <signed int> },`
- Visible rows in this chunk for this table segment: `1348` (including sentinel).
- First visible row in this chunk:
  - `{ .start = 0x82bb, .end = 0x82bb, .idx = -28355 },`
- Last row (sentinel) before table close:
  - `{ .start = 0xffff, .end = 0xffff, .idx =      0 }`
- The table is closed in this chunk with `};`.

Observed high-end codepoint ranges in this visible tail include:
- `0xe000..0xf111`
- `0xf86f`, `0xf929`, `0xf9dc`
- `0xfa0e..0xfa2d`
- `0xff01..0xff5e`
- `0xffe0..0xffe5`

### 2) `static const char __ucs4_to_ibm939db[][2]`
- This symbol declaration begins and fully completes inside this chunk.
- Type/layout: fixed-width 2-byte entries stored as string literals like `"\xNN\xNN"`.
- Total entries in this table body: `11680`.
- Example leading entries:
  - `"\x42\x6a", "\x44\x6a", "\x44\x60", "\x44\xed", ...`
- Final entries end with:
  - `"\x42\x5f", "\x42\xa1", "\x42\x6a", "\x42\x5b"`
- Byte domain observed in entries:
  - First byte range: `0x40..0x7f`
  - Second byte range: `0x40..0xfe`
- No `"\x00\x00"` entries observed.
- Duplicate 2-byte values are present (45 duplicated pairs in this table), indicating many-to-one reverse mapping is represented.

### 3) File terminator
- The chunk contains final header guard closure:
  - `#endif /* ibm939.h */`

## Control Flow (within this chunk)
- No executable code is defined here (no functions, branches, loops, or macros with behavior).
- Behavior is table-driven and consumed elsewhere.

## Dependencies

### Intra-file logical dependencies (visible/inferred)
- The range-index table segment and `__ucs4_to_ibm939db` are structurally coupled.
- Typical usage pattern (inferred from data shape):
  - find matching `.start.. .end` range,
  - compute compacted index using `.idx`,
  - index into `__ucs4_to_ibm939db` to produce 2-byte IBM939-DB output.

### External dependencies not defined in this chunk
- Struct definition for fields `.start`, `.end`, `.idx` is outside this byte range.
- Table consumer logic (iconv conversion routines/macros) is outside this byte range.
- Header guard opening (`#ifndef`/`#define`) is outside this byte range.

## Risks and Maintenance Concerns
- Range/index/table-size coupling risk: any mismatch between range compaction math and table length can cause wrong mappings or OOB access in consumers.
- Sentinel handling risk: consumers must treat `{0xffff,0xffff,0}` as terminator, not a normal mapping.
- Duplicate reverse-map outputs: valid in charset mapping, but can affect round-trip expectations and ambiguity handling.
- Data-edit fragility: dense literal arrays are error-prone for manual edits (off-by-one row shifts, accidental value swaps).

## Unresolved Cross-Chunk References
- Exact symbol name of the range-index table that ends in this chunk (declaration is in chunk 1).
- The exact struct typedef/definition used by `.start/.end/.idx` entries.
- Any comments/docstrings near declaration that explain index formula and invariants.
- Any forward-direction tables and conversion helpers defined earlier in the file.

## Chunk Completion Note
- This report covers only `chunk-a907fb98c3de-00002-of-00002`.
- No per-file merged report is produced here.
