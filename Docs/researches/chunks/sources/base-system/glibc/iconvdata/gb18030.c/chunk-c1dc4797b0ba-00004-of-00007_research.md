# Chunk Research: `gb18030.c` (chunk-c1dc4797b0ba-00004-of-00007)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/gb18030.c`
- Byte range analyzed: `786432-1048576`
- This chunk corresponds approximately to source lines `10285-13977`.
- Analysis is restricted to content visible inside this byte slice only.

## High-level Findings
- The slice is entirely static initializer data; no executable loop/function/macro body is defined in-range.
- It is a mid-section of `static const unsigned char __ucs_to_gb18030_tab1[][2]` (declaration starts in prior chunk).
- Both entry classes are present in this span:
  - synthetic 2-byte tokens for 4-byte GB18030 output (first byte `< 0x81`, mostly `0x2c..0x55` here),
  - direct 2-byte GB mappings (first byte `>= 0x81`) as sparse overrides.

## Visible APIs / Config / Data

### `__ucs_to_gb18030_tab1` (partial body only)
- Visible form: designated initializers ` [0xNNNN] = "\xHH\xLL"`.
- Visible chunk begins mid-line at index `0x0d47` and ends mid-line at index `0x388a`.
- Complete assignments parsable inside the slice: `11075`.
- Complete visible index coverage: `0x0d47..0x3889` with no index gaps.

### Data distribution inside this slice
- `cp[0] < 0x81` entries: dominant in this chunk (synthetic/index-token style).
- `cp[0] >= 0x81` entries: `593` entries (direct 2-byte mappings/overrides).
- `(0x00,0x00)` entries: none visible in this slice.
- Value continuity:
  - large sequential runs (example around start: `0x2ca9, 0x2caa, ...`),
  - interrupted by sparse direct-mapping overrides (e.g., `0xa8bc`, `0xa95c`, `0xa1aa`, `0xfe56`, `0xfe55`, `0xfe5a`, `0xfe5c`, `0xfe5b`).

## Control Flow (Visible)
- None in-range. This chunk contains data only.
- No conditionals, loops, or error-handling macros appear in this byte span.

## Dependencies
- Upstream dependency (previous chunk):
  - `__ucs_to_gb18030_tab1` declaration header and semantic generator comment are outside this chunk.
- Downstream dependency (later code sections):
  - Runtime conversion logic (outside this chunk) classifies each 2-byte cell by `cp[0]` (`0`, `<0x81`, `>=0x81`) to decide illegal/direct-2-byte/four-byte encoding paths.
- Structural dependency:
  - This chunk does not include the table close `};`; initializer continues into later chunk(s).

## Risks / Maintenance Notes
- High-density lookup data is brittle to manual editing; a single byte change silently alters conversion behavior.
- Mixed encoding semantics in one table cell format (`cp[0]` acting as discriminator) increase maintenance risk if producer/consumer logic diverges.
- Sparse overrides inside long monotonic runs are easy to lose in regeneration or hand merges.
- Chunk boundaries are both non-structural:
  - starts mid-entry context,
  - ends mid-entry (`[0x388a]` truncated in-byte-range view),
  making isolated edits/reviews error-prone without adjacent chunks.

## Unresolved Cross-Chunk References
- Exact opening context of this slice:
  - prior entry (`[0x0d46]`) and surrounding declaration comments are outside range.
- Exact continuation context after this slice:
  - completion of `[0x388a]`, subsequent indices, and eventual `};` are outside range.
- Runtime consumers are not visible in this slice and must be reconciled during merge-level analysis.

## Suggested Follow-up for Merger Stage
- Reconcile this chunk with chunk `00003` (table declaration/semantics) and chunk `00005` (continuation/closure).
- Validate that all sparse `cp[0] >= 0x81` overrides remain intact after any regeneration or deduplication work.
- Cross-check table-class decoding assumptions against the `TO_LOOP` consumer logic in later file regions.
