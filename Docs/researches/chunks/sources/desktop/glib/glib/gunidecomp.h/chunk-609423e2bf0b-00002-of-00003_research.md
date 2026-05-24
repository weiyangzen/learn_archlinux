### `sources/desktop/glib/glib/gunidecomp.h` (CHUNK `chunk-609423e2bf0b-00002-of-00003`)

**Purpose**
- This chunk is data-heavy Unicode decomposition metadata, not executable logic.
- It maps many code points (notably Arabic presentation forms, fullwidth forms, mathematical alphanumerics, enclosed symbols, CJK compatibility ideographs, etc.) to decomposition expansions.

**Important symbols / configuration**
- Repeated table entries of the form `{ codepoint, x, y }`, with frequent `G_UNICODE_NOT_PRESENT_OFFSET`.
- `G_UNICODE_NOT_PRESENT_OFFSET` acts as a sentinel for a missing decomposition slot.
- `static const gchar decomp_expansion_string[]` stores UTF-8 NUL-terminated expansion strings.
- Inline comments like `/* offset 2309 */` define stable byte offsets into `decomp_expansion_string`, which table records reference.
- Data appears sorted by code point, suggesting lookup-friendly generation.

**Dependencies**
- Depends on GLib type/macros (`gchar`, `G_UNICODE_NOT_PRESENT_OFFSET`).
- Depends on exact UTF-8 byte encoding and exact offset bookkeeping.
- Likely generated from Unicode decomposition sources rather than manually curated.

**Integration role**
- Serves as a core lookup table for Unicode normalization/decomposition in GLib (canonical/compatibility decomposition paths inferred from dual-offset structure).
- Centralizes decomposition expansions in one compact byte blob to reduce duplicated string storage.

**Risks**
- Offset corruption risk: any insertion/reordering in `decomp_expansion_string` can silently break many mappings.
- Sentinel misuse risk: wrong placement of `G_UNICODE_NOT_PRESENT_OFFSET` could route to wrong decomposition behavior.
- Unicode-version drift risk if generator/data are not refreshed with upstream standard changes.
- Hard to review manually due to scale and encoded byte literals.

**Study notes**
- This chunk starts/ends mid-structure; it does not show type definitions or consumers.
- To validate behavior, inspect:
  1. struct definition for the `{ codepoint, x, y }` records,
  2. lookup/decomposition functions that interpret offsets/sentinel,
  3. generation pipeline that guarantees offset consistency.
