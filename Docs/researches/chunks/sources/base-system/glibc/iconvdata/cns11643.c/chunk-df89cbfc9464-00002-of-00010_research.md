# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00002-of-00010)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/cns11643.c`
- Byte range analyzed: `262144-524288` (exact slice only)
- Analysis is limited to content visible in this chunk and does not assume adjacent bytes.

## High-level Summary
- This chunk is static mapping-table content (no runtime C logic).
- It contains:
  - Tail end of a preceding mapping table (table symbol starts in previous chunk).
  - Full definition of `__cns11643l4_to_ucs4_tab`.
  - Start and large partial body of `__cns11643l5_to_ucs4_tab`.
- Embedded comments document reproducible table-generation pipelines for plane 4 and plane 5.

## Visible APIs / Symbols
Visible exported data symbols in this chunk:
- `const uint32_t __cns11643l4_to_ucs4_tab[]` (starts at chunk line ~218)
- `const uint32_t __cns11643l5_to_ucs4_tab[]` (starts at chunk line ~2068)

Additional structure markers:
- Closure of prior table at chunk line ~192: `};`
- Closure of level-4 table at chunk line ~2042: `};`
- Level-5 table is still open at chunk end (no closing `};` in this slice).

## Config / Data Notes Embedded in Source
Two generator documentation blocks are present:

1. Before `__cns11643l4_to_ucs4_tab`
- Declares the table is compact ("contains no hole").
- Generation pipeline in comment:
  - `grep -E '^0x4' CNS11643.TXT | awk '{print $1, $2}' | perl tab.pl`
- `tab.pl` computes normalized index from CNS code using base `0x42121`:
  - `local($c)=hex($cns)-0x42121;`
  - output index: `int($c / 256) * 94 + ($c & 0xff)`

2. Before `__cns11643l5_to_ucs4_tab`
- Same compact/no-hole comment style.
- Generation pipeline switches to `'^0x5'` records.
- `tab.pl` base changes to `0x52121`:
  - `local($c)=hex($cns)-0x52121;`

Interpretation:
- Both tables are generated from CNS11643 source data using per-plane base offsets and identical index-packing logic.

## Data Characteristics
### Tail of preceding table (name not visible in this chunk)
- Chunk starts mid-token (`f,`) and immediately continues designated initializers, proving left-boundary truncation.
- The visible tail ends at `[0x19bd] = 0x92b0,` and then closes with `};`.
- This aligns with prior chunk ownership of the symbol declaration.

### `__cns11643l4_to_ucs4_tab`
- Type: `uint32_t` (supports both BMP and non-BMP UCS values).
- Observed stats within this chunk:
  - Entries: `7286`
  - Index span: `0x0000..0x1c81`
  - Holes in visible span: `12` (`0x0098`, `0x00fc`, `0x027d`, `0x0298`, `0x02ee`, `0x039b`, `0x05a3`, `0x08ad`, `0x0ca9`, `0x0d11`, `0x1854`, `0x1936`)
  - Value span: `0x3401..0x2fa1c`
  - Values `> 0xffff`: `3476`
- Table is fully closed in this chunk.

### `__cns11643l5_to_ucs4_tab` (partial)
- Starts at index `[0x0000]` and continues through visible `[0x132a]` at chunk end.
- Observed stats for visible portion:
  - Entries: `4906`
  - Index span: `0x0000..0x132a`
  - Holes in visible span: `1` (`0x00e6`)
  - Value span: `0x3441..0x2fa1a`
  - Values `> 0xffff`: `4614`
- No closing `};` in this chunk; definition continues in next chunk.

## Control Flow (Within This Chunk)
- No C runtime control flow appears (`if/for/while/switch/return` absent in compiled code region).
- Only constant designated initializers and comments are present.
- Commented Perl snippet includes `while`/`if`, but this is documentation for offline generation, not runtime behavior.

## Dependencies
### Intra-file dependencies
- These arrays are data dependencies for converter logic elsewhere in `cns11643.c` (outside this chunk).
- Chunk depends on previous bytes for:
  - full symbol identity/opening of the table that ends at line ~192.
- Chunk depends on subsequent bytes for:
  - completion/closure of `__cns11643l5_to_ucs4_tab`.
  - any following tables and dispatch/conversion routines.

### External/tooling dependencies (documentation-time)
- The source comments reference:
  - `CNS11643.TXT`
  - `grep`, `awk`, `perl`
  - inline `tab.pl` algorithm
- These are provenance/regeneration dependencies, not runtime-linked dependencies.

## Risks / Maintenance Concerns
- Boundary truncation risk:
  - Chunk begins and ends mid-structure; isolated compilation/parsing of this slice is invalid by construction.
- Data-edit fragility:
  - Dense generated mapping constants are high risk for accidental index/value drift if manually edited.
- Contract consistency risk:
  - Consumers must use the same normalized index semantics as generation comments; mismatch would mis-map code points.
- Auditability risk:
  - Large sparse-designated arrays are hard to review manually without automated diff/check tooling.

## Unresolved Cross-Chunk References
- Full declaration context (symbol name/opening) for the table that closes at chunk line ~192 must be read from chunk `00001`.
- Remainder and closing `};` of `__cns11643l5_to_ucs4_tab` are in chunk `00003`.
- Any subsequent plane tables and conversion logic (lookup/dispatch/error handling) are outside this chunk.
- Reverse mapping tables, if present, are not visible in this byte range.

## Boundary Notes
- Start boundary: inside an active initializer list (`..., [0x1604] = ...`), with first visible bytes `f,`.
- Mid-chunk boundary 1: prior table closes, then level-4 generator comment and `__cns11643l4_to_ucs4_tab` begin.
- Mid-chunk boundary 2: level-4 closes, then level-5 generator comment and `__cns11643l5_to_ucs4_tab` begin.
- End boundary: chunk cuts off while level-5 initializer list is still open.
