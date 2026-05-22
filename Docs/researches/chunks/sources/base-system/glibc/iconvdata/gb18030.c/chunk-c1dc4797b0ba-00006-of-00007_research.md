# Chunk Research: `gb18030.c` (chunk-c1dc4797b0ba-00006-of-00007)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/gb18030.c`
- Byte range analyzed: `1310720-1572864`
- Approximate source line span: `17669-21361`
- Analysis is restricted to content visible inside this byte slice only.

## High-level Findings
- This chunk is static initializer data only, with no executable code paths in-range.
- Visible content is a middle section of `static const unsigned char __ucs_to_gb18030_tab1[][2]`.
- In this slice, all complete visible entries are direct 2-byte mappings (`ch1 >= 0x81` by the table's documented class semantics from earlier chunks).
- Both chunk boundaries cut through entries:
  - start begins mid-entry text (`63cf] = "\\x93\\x9b", ...`),
  - end truncates entry `[0x8f13]`.

## Visible APIs / Config / Data

### `__ucs_to_gb18030_tab1` (partial body only)
- Visible initializer format:
  - `[0xNNNN] = "\xHH\xLL"`
- Complete assignments parsed inside this slice: `11075`.
- Complete visible index range: `0x63d0..0x8f12`.
- Index continuity inside parsed set: contiguous (`break_count = 0`).
- Value class distribution in this slice (by first byte `HH`):
  - `(0,0)` unmapped: `0`
  - synthetic 4-byte-token form (`0x20..0x80`): `0`
  - direct 2-byte mapping (`>=0x81`): `11075`

### Observed data characteristics in this slice
- The mapping is dense and mostly regular in layout, but semantically mixed across many lead-byte families.
- Frequent lead-byte families include long runs like `0x94..0xa0`, then `0xdc/0xdd/0xde`, with many other GB lead bytes interleaved.
- Representative visible entries near start:
  - `[0x63d0] = "\x93\x9c"`
  - `[0x63d2] = "\xde\xf0"`
  - `[0x6402] = "\xc1\xcc"`
- Representative visible entries near end:
  - `[0x8f03] = "\xbd\xcf"`
  - `[0x8f10] = "\xb7\xf8"`
  - `[0x8f12] = "\xde\x64"`

## Control Flow (Visible)
- None in-range.
- No function bodies, loop macros, branches, or error labels are present in this byte range.

## Dependencies
- Upstream dependency (earlier chunk):
  - Declaration, comments, and class semantics for `__ucs_to_gb18030_tab1` are defined before this slice.
- Downstream dependency (later chunk/code):
  - Runtime converter logic (outside this slice) interprets table entries based on first-byte class and emits final GB18030 bytes.
- Structural dependency:
  - The table is not opened or closed within this slice; this chunk is internal table body only.

## Risks / Maintenance Notes
- High-density mapping data is fragile for manual edits; a one-byte typo alters a Unicode mapping silently.
- Boundary truncation at both ends makes isolated editing/review hazardous without adjacent chunks.
- The absence of in-slice comments/logic means semantic intent must be inferred from neighboring chunks; this increases risk of misclassification if chunk context is ignored.
- Because this segment is entirely direct-2-byte mappings, accidental regeneration with wrong class encoding rules could introduce hard-to-spot regressions.

## Unresolved Cross-Chunk References
- Preceding partial entry for index `0x63cf` is cut at chunk start.
- Entry `[0x8f13]` is cut at chunk end and must be completed from the next chunk.
- Table declaration line and eventual closing `};` are outside this range.
- Runtime consumer paths (`TO_LOOP`/reverse mapping logic) are not visible in this slice.

## Suggested Follow-up for Merger Stage
- Reconcile chunk `00006` with `00005` and `00007` to restore complete edge entries and confirm contiguous initializer syntax.
- Validate that this direct-mapping-only span matches the class semantics established where `__ucs_to_gb18030_tab1` is documented.
- During merged per-file review, cross-check against runtime conversion dispatch to ensure no class interpretation drift.
