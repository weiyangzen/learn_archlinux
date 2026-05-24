# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/sbix/sbix.hh

Source group: `group-013983-6bcef8dca1b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/sbix/sbix.hh`

**Purpose**
- Implements HarfBuzz OpenType `sbix` (Standard Bitmap Graphics) table support: parsing/sanitization, glyph image lookup, PNG extents extraction, painting hooks, and table subsetting/serialization.

**Important symbols / configuration**
- `HB_OT_TAG_sbix`: OpenType tag constant (`'sbix'`).
- `struct SBIXGlyph`:
  - Fields: `xOffset`, `yOffset`, `graphicType`, `data`.
  - `copy(...)` clones one glyph record during subsetting.
- `struct SBIXStrike`:
  - Strike-level metadata: `ppem`, `resolution`, `imageOffsetsZ`.
  - `get_glyph_blob(...)` resolves glyph bitmap bytes, handles `'dupe'` indirection (bounded retry loop), enforces `graphicType`.
  - `subset(...)` remaps old/new glyph IDs and rewrites strike offsets/data.
- `struct sbix`:
  - Table header: `version`, `flags`, `strikes`.
  - `sanitize(...)`, `subset(...)`, `serialize_strike_offsets(...)`, `add_strike(...)`.
- `struct sbix::accelerator_t`:
  - Runtime facade used by shaping/render pipeline.
  - `choose_strike(...)` picks best strike by requested PPEM.
  - `reference_png(...)`, `get_png_extents(...)`, `get_extents(...)`, `paint_glyph(...)`.
  - Supports PNG path explicitly (`HB_TAG('p','n','g',' ')`).

**Dependencies**
- Internal HarfBuzz infrastructure from `hb-open-type.hh` and `hb-paint.hh`.
- Uses HarfBuzz serialization/sanitization/subset types (`hb_serialize_context_t`, `hb_sanitize_context_t`, `hb_subset_context_t`), blob APIs, font/face APIs, and paint callback interface.

**Integration role**
- Connects OpenType color bitmap data to:
  - glyph metrics/extents computation (from PNG IHDR + sbix offsets),
  - glyph painting (`funcs->image(...)`),
  - font subsetting output (retaining only mapped glyph bitmaps/strikes).
- Acts as the `sbix` backend in the broader OT Color handling inside HarfBuzz (vendored in Qt).

**Risks / edge cases**
- PNG-only rendering path is implemented; other `sbix` graphic types (`jpg`, `tiff`) are not used here.
- Binary parsing relies on offset arithmetic and minimal structural checks; malformed tables are mostly filtered, but correctness depends heavily on sanitizer coverage.
- `'dupe'` chain resolution is capped (`retry_count = 8`), preventing loops but potentially dropping deeply chained references.
- `paint_glyph()` behavior depends on blob mutability check (`hb_blob_is_immutable`); worth validating expected semantics against HarfBuzz blob API behavior.
- `get_png_extents()` assumes IHDR layout via direct struct view and guards only some dimensions; no explicit PNG signature/type validation in this file.

**Study notes**
- Key flow to trace: `accelerator_t::paint_glyph` -> `reference_png` -> `SBIXStrike::get_glyph_blob`.
- For subsetting behavior, inspect how `serialize_strike_offsets()` snapshots/push-pop serializer state and drops empty strikes.
- Useful comparison target: other HarfBuzz color table implementations (e.g., CBDT/COLR) to understand consistency of strike selection, extent scaling, and paint callback contracts.

