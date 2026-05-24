# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/CBDT/CBDT.hh

Source group: `group-013980-200152009e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/CBDT/CBDT.hh`

### Purpose
Implements HarfBuzz OpenType color bitmap support for `CBLC` (location/index) and `CBDT` (bitmap data): parsing/sanitization, glyph lookup, subset reconstruction, PNG extraction, metrics/extents, and paint callback integration.

### Important Symbols / Configuration
- Table tags: `HB_OT_TAG_CBLC`, `HB_OT_TAG_CBDT`.
- Core table structs:
  - `CBLC`, `CBDT`
  - `BitmapSizeTable`, `IndexSubtableArray`, `IndexSubtableRecord`, `IndexSubtable`
- Supported index formats in practice: `1` and `3` (format `2/4/5` mostly TODO/unsupported paths).
- Supported image formats in practice:
  - Extents: formats `17`, `18`
  - PNG extraction: formats `17`, `18`, `19`
- Version checks: both tables accept major version `2` or `3`.
- Strike selection policy: `CBLC::choose_strike()` picks best ppem match from `sizeTables`.

### Dependencies
- HarfBuzz internals: `hb-open-type.hh`, `hb-paint.hh`, serializer/sanitizer/vector/blob/plan/subset/font APIs.
- OpenType offset/container helpers (`Offset32To`, `Array32Of`, `UnsizedArrayOf`, etc.).
- Rendering hook: `hb_paint_funcs_t::image(...)` with `HB_PAINT_IMAGE_FORMAT_PNG`.

### Integration Role
- Runtime path:
  - `CBDT::accelerator_t` loads sanitized `CBLC`/`CBDT`.
  - Finds strike + subtable for glyph, resolves bitmap offset/length.
  - Computes extents and/or returns PNG blob.
  - `paint_glyph()` bridges bitmap glyph into generic HarfBuzz paint pipeline.
- Subset path:
  - `CBLC::subset()` builds a new `CBLC` in serializer and rebuilds `CBDT` payload in parallel buffer (`cbdt_prime`), then injects new `CBDT` table via `plan->add_table`.
  - Lookup remaps new gids to old gids and reconstructs index subtables/records with offset link fixups.

### Risks / Edge Cases
- Partial format support: many TODO branches for index formats `2/4/5` and non-`17/18/19` image formats.
- Failure-heavy control flow in subsetting: many rollback/snapshot/pop-discard paths; correctness depends on strict serializer state discipline.
- Sparse/gap handling is subtle (`fill_missing_glyphs`, lookup gap filtering); could mis-handle uncommon font layouts.
- Bounds checks exist, but correctness relies on accurate offset arithmetic (`imageDataOffset`, local offsets, alignment padding for format 3).
- `paint_glyph()` treats immutable/empty blob as failure path; behavior depends on blob mutability conventions in HarfBuzz.

### Study Notes
- Read in this order for understanding:
  1. `CBDT::accelerator_t` methods (`get_extents`, `reference_png`, `paint_glyph`)
  2. `IndexSubtable*` and `IndexSubtableRecord` (lookup + offset math)
  3. `BitmapSizeTable::subset` and `CBLC::subset`
- Key mental model: `CBLC` is index metadata; actual image bytes live in `CBDT`, and subsetting must keep both tables in sync.

