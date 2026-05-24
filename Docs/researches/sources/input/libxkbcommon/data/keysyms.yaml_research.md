# Research: sources/input/libxkbcommon/data/keysyms.yaml

Source group: `group-022725-f6e6d950a5f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/data/keysyms.yaml`

**Purpose**
- Canonical keysym registry for `libxkbcommon`: maps numeric keysym values (`0x...`) to symbolic names and optional Unicode/case metadata.
- Acts as source data for generated lookup tables (keysym name resolution, Unicode conversion, case mapping).

**Important symbols/configuration**
- Top-level key: keysym numeric value in hex.
- Per-entry fields:
  - `name`: stable keysym identifier (e.g., `A`, `Greek_ALPHA`, `XF86AudioMute`).
  - `code point` (optional): Unicode scalar value when the keysym represents a character.
  - `lower` / `upper` (optional): keysym-level case partner links.
- Includes multiple classes of keysyms:
  - ASCII/Latin and extended Latin.
  - Script blocks (Greek, Cyrillic, Arabic, Hebrew, Thai, Hangul, Armenian, Georgian, Sinhala, etc.).
  - Dead keys (`dead_*`), IM/input-mode keys, keypad keys.
  - Special function/media/vendor extensions (`XF86*`, Sun/HP/osf/3270).
  - Dense braille mappings (`0x1002800`–`0x10028ff`).

**Dependencies**
- Depends on X11 keysym naming/value conventions and Unicode code point assignments.
- Likely consumed by build-time generators/parsers in `libxkbcommon` (not shown here), not intended as hand-used runtime logic.

**Integration role**
- Provides a single authoritative data source for:
  - `keysym <-> name` lookups.
  - `keysym -> Unicode` conversion where defined.
  - Case folding/transform behavior via `upper`/`lower`.
  - Support of non-character and vendor keysyms across desktop stacks.

**Risks**
- Manual edits can break bidirectional links (`upper`/`lower`) or introduce orphaned mappings.
- Some entries intentionally omit `code point` (functional keys); downstream consumers must handle null mappings correctly.
- Non-unique Unicode targets and legacy aliases can cause ambiguity if consumers assume one-to-one mapping.
- Vendor/private ranges may drift with upstream standards; stale entries can break compatibility.

**Study notes**
- Treat this as declarative schema data, not executable logic.
- Verify invariants when auditing:
  - Hex key uniqueness.
  - `upper`/`lower` reciprocity.
  - `code point` validity.
  - Expected presence/absence of `code point` by key class.
- High-value areas to inspect first: dead-key set, XF86/media extensions, and full braille block completeness.

