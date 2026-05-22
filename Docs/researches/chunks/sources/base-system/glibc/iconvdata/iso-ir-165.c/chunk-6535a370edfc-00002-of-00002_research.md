# Chunk Research: `sources/base-system/glibc/iconvdata/iso-ir-165.c` (chunk-6535a370edfc-00002-of-00002)

## Scope
- Analyzed byte range: `262144-361910` only.
- This slice is data-only and starts mid-initializer.
- The first visible token is truncated (`0df2] = 0x8bab`), confirming the table declaration/opening braces are outside this chunk.
- The chunk ends with `};`, indicating the visible data segment closes a table definition that began earlier.

## Visible APIs / Symbols
- No function, macro, type, or named symbol declaration is visible in this slice.
- Effective visible construct: continuation and termination of a designated-initializer array/table defined in an earlier chunk.

## Visible Config / Data
- Content consists of designated mappings in the form `[0xNNNN] = 0xMMMM`.
- Observed mapping characteristics within this chunk:
  - Parsed entries matching full pattern: `5072`.
  - Index range (parsed): `0x0df3 .. 0x2283`.
  - Value range (parsed): `0x4e00 .. 0x9fa0`.
  - Monotonic indices: yes (no decreases in parsed sequence).
  - Duplicate indices in parsed sequence: none.
  - Density within parsed span: ~`96.33%` (sparse designated-initializer array with occasional holes).
- Domain appears to be Unicode BMP CJK code points (values predominantly in CJK Unified Ideographs block ranges).
- The final visible entries include `[0x2280] = 0x9f81` through `[0x2283] = 0x9491`, then table close `};`.

## Control Flow (within this chunk)
- No runtime control flow is present:
  - No `if`, `switch`, loops, or calls.
- Semantics are compile-time static data initialization only.
- Any conversion logic that indexes/validates this table is outside the analyzed range.

## Dependencies
- C language/compiler feature dependency:
  - Relies on designated initializers for array/table population.
- Cross-chunk file dependency:
  - Table identifier, element type, total bounds, and any accompanying comments are defined before this slice.
  - All read/lookup logic consuming this table is elsewhere (earlier/later file regions or shared iconv framework code).

## Risks / Maintenance Concerns
- Chunk-boundary truncation:
  - Opening declaration and first entry syntax are cut at chunk start, so local verification cannot prove exact table type/name.
- Sparse table semantics:
  - Holes are implicitly zero-initialized by C; correctness depends on consumer-side handling of zero/unmapped values (not visible here).
- Data-only maintainability:
  - Large static mapping blocks are error-prone to edit manually; this slice contains no inline validation or generation metadata.
- Silent mapping regressions:
  - Without nearby tests/assertions in this slice, incorrect entry edits may compile but alter conversion behavior.

## Unresolved Cross-Chunk References
- Table symbol name, type, and declared size.
- Whether this is a forward map (`encoded -> UCS4`) or reverse map (`UCS4 -> encoded`) in the file’s broader design.
- Handling contract for unmapped/default-zero cells.
- Any generation provenance/comments/scripts likely located outside this chunk.
- Any secondary tables or range dispatch logic selecting this table during conversion.

## Conclusion
- This chunk is the tail of a large static mapping table, ending with `};`.
- It contributes no executable logic; functional behavior is entirely driven by data values and by lookup code not visible in this range.
- Completing interpretation requires chunk 1 (declaration/context) plus consumer logic outside this slice.
