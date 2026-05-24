### `sources/desktop/glib/glib/gunichartables.h` (chunk `f90641ff73b3-00004-of-00006`)

- **Purpose (from chunk):** This section is bulk Unicode general-category data (`G_UNICODE_*`) arranged as page-sized lookup tables, plus a first-level index (`type_table_part1`) that maps Unicode pages (`U+0000`..`U+334FF`) to either:
  - a page entry in the large category table, or
  - a compressed “uniform page” marker (`G_UNICODE_* + G_UNICODE_MAX_TABLE_INDEX`).

- **Important symbols/config visible here:**
  - `G_UNICODE_UPPERCASE_LETTER`, `G_UNICODE_LOWERCASE_LETTER`, `G_UNICODE_OTHER_LETTER`
  - `G_UNICODE_NON_SPACING_MARK`, `G_UNICODE_DECIMAL_NUMBER`, `G_UNICODE_OTHER_NUMBER`
  - `G_UNICODE_OTHER_SYMBOL`, `G_UNICODE_MATH_SYMBOL`, `G_UNICODE_OTHER_PUNCTUATION`
  - `G_UNICODE_FORMAT`, `G_UNICODE_PRIVATE_USE`, `G_UNICODE_UNASSIGNED`
  - `type_table_part1[821]` with comment `/* U+0000 through U+334FF */`
  - `G_UNICODE_MAX_TABLE_INDEX` used as a compression discriminator in index entries.

- **Observed data patterns in this chunk:**
  - Long runs of homogeneous pages (especially `OTHER_LETTER`, `OTHER_SYMBOL`, `UNASSIGNED`, `PRIVATE_USE`) suggest aggressive dedup/compression.
  - High-plane/special blocks are visible:
    - many `FORMAT` entries around page `3584` (likely tag/format control area),
    - dense `NON_SPACING_MARK` around page `3585`,
    - large `PRIVATE_USE` runs at pages `4095`, `4351`,
    - mixed symbol/number regions and many unassigned gaps.
  - The table includes sparse exceptions embedded in mostly-uniform pages (e.g., occasional `MATH_SYMBOL`, `CURRENCY_SYMBOL`, `OTHER_PUNCTUATION`).

- **Dependencies and integration role:**
  - Depends on GLib integer type `gint16` and the `GUnicodeType` enum constants/macros.
  - This table is a core data backend for Unicode classification in GLib (inference: consumed by `gunicode` category/type lookup paths such as character-type APIs).

- **Risks / maintenance concerns:**
  - Extremely generated-data-heavy; manual edits are error-prone.
  - Correctness depends on strict alignment between first-level index semantics and second-level page arrays.
  - Any enum/macro value shift (`G_UNICODE_MAX_TABLE_INDEX`, category ordering) can silently corrupt decoding.
  - Unicode-version updates must regenerate all related tables consistently; partial updates would create misclassification bugs.

- **Study notes:**
  - Treat this as generated artifact, not handwritten logic.
  - When tracing behavior, focus on the decode rule in the consumer code: “index entry < max table index => page lookup; otherwise uniform category.”
  - For debugging specific code points, compute page/offset and inspect whether the page is explicit or compressed to a uniform category.
