# Research: sources/desktop/glib/glib/gscripttable.h

Source group: `group-009843-6c6b8be42feb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gscripttable.h`

**Purpose**
- Auto-generated Unicode Script lookup data for GLib (`DO NOT EDIT` notice points to `gen-unicode-tables.pl`).
- Encodes mapping from Unicode code points to `GUnicodeScript` values (`G_UNICODE_SCRIPT_*`), including `COMMON`, `INHERITED`, and `UNKNOWN`.

**Important symbols / configuration**
- `G_EASY_SCRIPTS_RANGE 8192` (`0x2000`): defines fast-path range size.
- `g_script_easy_table[8192]` (`guchar`): direct index table for code points `U+0000..U+1FFF` (dense lookup).
- `g_script_table[]`:
  - Struct fields: `gunichar start`, `guint16 chars`, `guint16 script`.
  - Run-length style ranges for code points from `0x2000` upward, including BMP and supplementary planes.
- Many modern script blocks are present (for example `GARAY`, `TODHRI`, `GURUNG_KHEMA`, `OL_ONAL`, `TAI_YO`), indicating a recent Unicode dataset snapshot at generation time.

**Dependencies**
- GLib core typedefs: `guchar`, `gunichar`, `guint16`.
- Script enum constants `G_UNICODE_SCRIPT_*` (declared elsewhere in GLib Unicode headers).
- Build-time generator: `gen-unicode-tables.pl` and its Unicode data inputs.

**Integration role**
- Data backend for script-property APIs (notably `g_unichar_get_script`-style classification paths).
- Two-tier design balances speed and size:
  - O(1) direct table for low code points.
  - Compressed range table for the rest.

**Risks / maintenance concerns**
- Manual edits will be lost and can desync from generator inputs.
- If Unicode version updates are not followed by regeneration, script results can become outdated.
- `static const` in a header can duplicate data per translation unit if included broadly (code size risk); intended usage should keep inclusion scoped.
- `UNKNOWN` entries are intentional for unassigned/unsupported code points, but consumers must handle them explicitly.

**Study notes**
- Practical lookup model appears to be:
  1. If `cp < G_EASY_SCRIPTS_RANGE`, return `g_script_easy_table[cp]`.
  2. Else, locate containing interval in `g_script_table` and return its `script`.
- Useful follow-up files for full behavior: Unicode property lookup implementation (likely in GLib unicode source, e.g. `guniprop.c`) and the table generator script.

