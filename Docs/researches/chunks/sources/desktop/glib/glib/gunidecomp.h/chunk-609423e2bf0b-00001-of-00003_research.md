## `sources/desktop/glib/glib/gunidecomp.h` (chunk `00001/00003`)

- **Purpose**
  - Auto-generated Unicode normalization data header (`DO NOT EDIT`) used to drive decomposition and combining-class lookup.
  - This chunk is data-only (no functions), covering early/major portions of lookup tables.

- **Important symbols / configuration**
  - `G_UNICODE_LAST_CHAR` = `0x10ffff`: Unicode scalar upper bound.
  - `G_UNICODE_MAX_TABLE_INDEX` = `0x110000 / 256`: page-count constant for 256-codepoint paging.
  - `G_UNICODE_LAST_CHAR_PART1`, `G_UNICODE_LAST_PAGE_PART1`: split-point constants for multi-part table lookup.
  - `G_UNICODE_NOT_PRESENT_OFFSET` = `65535`: sentinel meaning “no canonical/compat decomposition”.
  - `cclass_data[][256]`: page-local combining-class values (`guchar`), sparse-by-page.
  - `combining_class_table_part1[821]`, `combining_class_table_part2[768]`: page→index mapping layers; many entries use sentinel-style `0 + G_UNICODE_MAX_TABLE_INDEX`.
  - `decomposition` struct:
    - `gunichar ch`
    - `guint16 canon_offset`
    - `guint16 compat_offset`
  - `decomp_table[]`: sorted codepoint records; per-codepoint canonical/compat offsets into decomposition payloads (payload array not reached in this chunk).

- **Dependencies**
  - GLib base integer/Unicode typedefs (`guchar`, `gint16`, `gunichar`, `guint16`).
  - Upstream Unicode database and GLib’s code-generation pipeline (implied by generated-file banner and table form).

- **Integration role**
  - Core data source for normalization/decomposition routines elsewhere in GLib.
  - Enables fast table-driven lookup: codepoint → page table → combining class and decomposition offsets.

- **Risks / maintenance**
  - Manual edits are unsafe (generated artifact, tight offset coupling).
  - Offset corruption would silently break normalization results.
  - Heavy use of numeric sentinels/indirection makes logic easy to misread without generator context.
  - `guint16` offsets cap per-table address space; correctness depends on generator constraints.

- **Study notes**
  - To fully understand semantics, inspect:
    - The consumer functions that interpret `canon_offset`/`compat_offset`.
    - The decomposition payload array(s) referenced by these offsets (not in this chunk).
    - The generator script/rules that encode sentinel and page-index conventions.
