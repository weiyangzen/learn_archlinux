### `sources/desktop/glib/glib/gunichartables.h` (chunk `f90641ff73b3-00005-of-00006`)

**Purpose**
- This chunk is a large generated Unicode lookup dataset used by GLib’s Unicode property/case APIs.
- It shows compressed page tables for:
  - Unicode general category/type classification (`G_UNICODE_*` + table index offsets).
  - Character attribute/case-mapping data (`attr_data`, `attr_table_part1`, `attr_table_part2`).

**Important symbols and structure**
- `type_table_part2[768]`: page-level type mapping for `U+E0000..U+10FFFF`.
  - Entries are either direct categories (`G_UNICODE_UNASSIGNED`, `G_UNICODE_PRIVATE_USE`, etc.) or references to per-page data.
- `attr_data[][256]`: per-page 256-entry attribute/case map blocks.
  - Many `0x0000` (no mapping), simple one-to-one case pairs, plus encoded special values like `0x10000xx` (likely indirections/special-case handling).
- `attr_table_part1[821]`: page index map for `U+0000..U+334FF`.
  - Uses either an `attr_data` page index or `0x0000 + G_UNICODE_MAX_TABLE_INDEX` as a compact default/no-data marker.
- `attr_table_part2[768]`: same idea for `U+E0000..U+10FFFF`, mostly default/no-data in this chunk.

**Dependencies**
- GLib base types/macros: `gint16`, `gunichar`, `G_UNICODE_*`, `G_UNICODE_MAX_TABLE_INDEX`.
- Consumers are likely Unicode helper functions in GLib (type checks, upper/lower/title conversions, case folding).

**Integration role**
- Core static data backend: runtime Unicode APIs do fast O(1)-style page lookup instead of heavy logic.
- Compression by page dedup/default markers keeps binary size manageable while covering full Unicode ranges.

**Risks / maintenance concerns**
- Highly opaque, generated data: manual edits are unsafe.
- Correctness depends on generator + Unicode version sync; drift can cause subtle text bugs.
- Magic encoded values (`0x10000xx`) require matching decode logic elsewhere; mismatches are high-risk.
- `gint16` indexing/offset conventions must stay consistent with `G_UNICODE_MAX_TABLE_INDEX` semantics.

**Study notes**
- Treat this file as generated artifact; trace behavior in the decoding/consumer functions first.
- To understand a specific codepoint: follow `attr_table_part{1,2}` page selection -> `attr_data[page][offset]` -> decode path for plain vs encoded value.
- The repeated category/default runs indicate extensive page-level dedup and sparse special-case coverage.
