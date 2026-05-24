# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/svg/svg.hh

Source group: `group-013984-095691e7a38c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/svg/svg.hh`

### Purpose
Implements HarfBuzz-side support for OpenType `SVG ` color glyph documents: table access, document lookup by glyph, blob normalization (including gzip handling), and a lightweight per-document cache used by painting and ID/glyph span lookup.

### Important symbols and configuration
- `HB_OT_TAG_SVG`: OpenType table tag constant (`'SVG '`).
- `hb_ot_svg_reference_normalized_blob(...)`: references an SVG blob, optionally gunzips it, enforces `HB_SVG_MAX_DOCUMENT_SIZE`, returns normalized data pointer/length.
- `SVGDocumentIndexEntry`: maps glyph range (`startGlyphID..endGlyphID`) to SVG document offset/length; provides sanitize and sub-blob reference.
- `SVG`: table model with `svgDocEntries` (sorted array), lookup helpers, shallow sanitize, and nested `accelerator_t`.
- `SVG::accelerator_t`: runtime helper wrapping sanitized table blob, document lookup APIs, paint hook (`paint_glyph`), and lazy cache lifecycle.
- `svg_doc_cache_t`: cached parsed document state: raw SVG pointer/len, defs entries, per-glyph spans, ID span hashmap, glyph range bounds.
- `_hb_svg_cache_impl::parse_cache_entries_linear(...)`: single-pass tag scanner that extracts:
  - all element ID spans,
  - `<defs>` content entries,
  - `id="glyphNNN"` spans for glyph-specific fragments.
- `MAX_DEPTH = 128`: hard limit on element nesting depth in parser stack.

### Dependencies
- HarfBuzz core/container APIs: `hb_blob`, `hb_vector_t`, `hb_hashmap_t`, `hb_pair_t`, `hb_atomic_t`, sanitize context.
- Compression helpers: `hb_blob_is_gzip`, `hb_gzip_get_uncompressed_size`, `hb_blob_decompress_gzip`.
- Paint integration: `hb_paint_funcs_t::image(...)` with `HB_PAINT_IMAGE_FORMAT_SVG`.
- C runtime helpers: `memcmp`, `strlen`, `isspace`, `isalnum`.

### Integration role
- Acts as the OpenType SVG table backend used by higher-level HarfBuzz color glyph rendering.
- `paint_glyph` provides a direct “whole-document blob as SVG image” path.
- Cache APIs (`doc_cache_get_glyph_span`, `doc_cache_find_id_span`) support finer-grained SVG fragment access for glyph/ID targeting.
- Thread-safe lazy cache install is done per document index using atomic compare-exchange, avoiding duplicate shared cache ownership.

### Risks and edge cases
- Parser is intentionally non-XML-compliant and heuristic; malformed/complex SVG constructs may fail cache building.
- Attribute parsing for `id` is strict/simple (`id="..."` or `id='...'` only).
- First-wins behavior in `id_spans` can hide later duplicate IDs.
- Nesting deeper than `MAX_DEPTH` fails parsing and cache creation.
- Cache creation failure returns `nullptr`; callers must handle degraded behavior.
- Bounds checks are present, but incorrect assumptions on `glyphNNN` naming convention can leave glyph spans unresolved.

### Study notes
- Data flow is: table lookup → sub-blob extraction → normalize/decompress → optional cache parse → paint/span lookup.
- Safety model combines sanitize-time structural checks with runtime size bounds and span validity checks.
- Performance model favors one-time linear parse per document and lock-free read access afterward.


