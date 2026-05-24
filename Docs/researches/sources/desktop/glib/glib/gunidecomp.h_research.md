# Research: sources/desktop/glib/glib/gunidecomp.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/glib/glib/gunidecomp.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/glib/glib/gunidecomp.h/chunk-609423e2bf0b-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/glib/glib/gunidecomp.h/chunk-609423e2bf0b-00002-of-00003_research.md` |
| 3 | 524288-634205 | `Docs/researches/chunks/sources/desktop/glib/glib/gunidecomp.h/chunk-609423e2bf0b-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-609423e2bf0b-00001-of-00003`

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

### Chunk 2: `chunk-609423e2bf0b-00002-of-00003`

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

### Chunk 3: `chunk-609423e2bf0b-00003-of-00003`

## `sources/desktop/glib/glib/gunidecomp.h` (chunk `chunk-609423e2bf0b-00003-of-00003`)

### Purpose
This chunk is a generated Unicode decomposition data payload for GLib. It encodes how many precomposed/compatibility code points decompose into one or two code points, supporting Unicode normalization behavior.

### Important symbols and configuration
- `decomposition_step`:
  - `ch`: source code point to decompose.
  - `a`, `b`: decomposition result code points (`b == 0` means single-code-point decomposition).
- `static const decomposition_step decomp_step_table[]`:
  - Large mapping table covering many scripts and symbol blocks.
  - Includes canonical-style decompositions (e.g., Latin letters + combining marks), and compatibility-style decompositions (e.g., CJK compatibility ideographs in `0xF900...`, `0x2F800...` ranges).
- Preceding string blob (visible at chunk start):
  - Null-terminated UTF-8 entries with explicit offsets.
  - Contains multilingual tokens/symbols (Arabic forms, kana-related marks, punctuation, phonetic symbols, CJK forms, etc.).
  - This is likely referenced by index tables elsewhere in the same header.

### Dependencies
- Uses GLib Unicode scalar type `gunichar`.
- Intended to match Unicode normalization/decomposition rules from Unicode data generation.
- No runtime logic in this chunk; it is data consumed by normalization code elsewhere.

### Integration role
- Acts as a core lookup backend for decomposition during text normalization and equivalence handling.
- Enables cross-script canonicalization behavior needed by search/sort/compare and text processing in GLib-based stacks.
- The `#endif /* DECOMP_H */` confirms this is the end of a guarded generated header.

### Risks
- High risk if manually edited: table integrity/order/offset coupling can break lookups.
- Unicode version drift risk: if generator/data version changes, stale tables can produce incorrect normalization.
- Memory footprint and cache behavior risk due to very large static tables.
- Implicit contract risk: consumers may rely on ordering for fast lookup (not shown here, but strongly suggested by table form).

### Study notes
- Treat this file as generated artifact, not hand-authored business logic.
- To understand behavior, study the lookup/search functions that consume `decomp_step_table` in GLib normalization code.
- Pay attention to distinctions between canonical decomposition mappings and compatibility mappings (especially CJK compatibility blocks and symbolic forms).
