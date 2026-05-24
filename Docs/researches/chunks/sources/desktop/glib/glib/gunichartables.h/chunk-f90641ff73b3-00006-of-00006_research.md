## `sources/desktop/glib/glib/gunichartables.h` (chunk `f90641ff73b3-00006-of-00006`)

- **Purpose**
  - Final section of GLib’s Unicode data tables: case-mapping edge cases and display-width classification ranges.
  - Provides static, compiled lookup data rather than algorithmic logic.

- **Important symbols / data layout**
  - `_TABLE_INDEX ... + G_UNICODE_MAX_TABLE_INDEX` repeated entries: sentinel/default index values for unused table slots.
  - `title_table[][3]`: triplets for titlecase relations (`Lt`, `Lu`, `Ll`) where simple one-to-one rules are insufficient.
  - `special_case_table[]`:
    - Compact UTF-8 encoded special-case mappings.
    - Format (from comment): best single-char fallback, then nul-separated mappings for `[Ll]`, `[Lu]`, `[Lt]`.
    - Offset comments (`/* offset N */`) indicate external index references into this byte blob.
  - `casefold_table[]` (`{ guint16 ch; gchar data[7]; }`):
    - Explicit casefold overrides that cannot be derived by plain lowercase conversion.
    - Includes ligatures, Greek combinations, Roman numerals, enclosed letters, Cherokee, Armenian forms, etc.
  - `struct Interval { gunichar start, end; }`
  - `g_unicode_width_table_wide[]`: codepoint intervals treated as wide (East Asian wide/fullwidth + many emoji blocks).
  - `g_unicode_width_table_ambiguous[]`: ambiguous-width intervals (context/locale dependent in terminals/fonts).

- **Dependencies**
  - GLib core types/macros: `gunichar`, `gchar`, `guint16`, `G_UNICODE_MAX_TABLE_INDEX`.
  - Upstream Unicode property datasets are implied by table content/shape.

- **Integration role**
  - Feeds Unicode helpers in GLib for:
    - case conversion and titlecasing special handling,
    - casefold normalization paths,
    - character display-width decisions used by terminal/UI text layout helpers.
  - This chunk is data-only; correctness depends on lookup code elsewhere interpreting indices/offsets/ordering correctly.

- **Risks**
  - Offset-coupled blobs (`special_case_table`) are fragile if regenerated/edited incorrectly.
  - Width interval mistakes can cause terminal alignment bugs (especially emoji and ambiguous-width characters).
  - Unicode version drift can silently produce outdated casing/width behavior.
  - Locale-sensitive expectations (for example Turkish/I handling) may differ from Unicode default mappings.

- **Study notes**
  - Treat this file as generated/reference data; avoid manual edits.
  - When auditing behavior, cross-check against Unicode `CaseFolding.txt`, `SpecialCasing.txt`, and EastAsianWidth/emoji data for the GLib target Unicode version.
  - Verify interval tables remain sorted/non-overlapping where lookup code assumes binary search.
