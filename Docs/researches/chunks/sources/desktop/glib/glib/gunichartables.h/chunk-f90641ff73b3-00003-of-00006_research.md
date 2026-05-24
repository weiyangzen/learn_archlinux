## `sources/desktop/glib/glib/gunichartables.h` (CHUNK `f90641ff73b3-00003-of-00006`)

- **Purpose**
  - This chunk is a large slice of GLib’s Unicode **general-category lookup data**: per-codepoint category tags like `G_UNICODE_OTHER_LETTER`, `G_UNICODE_NON_SPACING_MARK`, `G_UNICODE_DECIMAL_NUMBER`, `G_UNICODE_OTHER_SYMBOL`, and `G_UNICODE_UNASSIGNED`.
  - It is data-only (no logic here), intended for fast runtime classification of `gunichar` values.

- **Important symbols / structure seen**
  - Repeated category constants from `GUnicodeType` enum space (`OTHER_LETTER`, `UPPERCASE_LETTER`, `LOWERCASE_LETTER`, `FORMAT`, `MODIFIER_LETTER`, `LETTER_NUMBER`, `CURRENCY_SYMBOL`, `MATH_SYMBOL`, etc.).
  - Page markers like `/* page 274, index 78 */` indicate a paged table layout (likely fixed-size pages) and deduplicated/indexed page storage.
  - Very long runs of `G_UNICODE_UNASSIGNED` show sparse or reserved Unicode regions.
  - Late-chunk regions shift heavily to `G_UNICODE_OTHER_SYMBOL` and `G_UNICODE_OTHER_NUMBER`, suggesting symbol-heavy blocks.

- **Dependencies**
  - Depends on Unicode category enum definitions (`G_UNICODE_*` constants) from GLib headers.
  - Consumed by GLib Unicode property/query code (category/type checks), not standalone.

- **Integration role**
  - Core backing table for character-type APIs (`g_unichar_*` family) and higher-level text behavior that relies on Unicode category classification.

- **Risks**
  - Manual edits are high-risk: positional table corruption would silently misclassify codepoints.
  - Regeneration/version skew risk: if Unicode data source or generator changes but this table isn’t regenerated consistently, behavior drifts from expected Unicode properties.
  - Large static data footprint; correctness depends on exact index/page mapping outside this chunk.

- **Study notes**
  - Treat this as generated artifact; focus review on generator + index mapping logic elsewhere.
  - For validation, sample-check boundary pages (where categories switch sharply) and `UNASSIGNED` spans.
  - This chunk ends mid-token (`G_UNICODE_UPPER...`), so complete interpretation needs adjacent chunk(s).
