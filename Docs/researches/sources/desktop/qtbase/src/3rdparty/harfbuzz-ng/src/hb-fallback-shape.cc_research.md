# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-fallback-shape.cc

Source group: `group-013963-209717bea710`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-face-builder.cc`
- **Purpose**: Implements a mutable “builder face” that accumulates OpenType tables (`hb_face_builder_add_table`) and can serialize them into a full font blob.
- **Important symbols/config**:
  - `hb_face_builder_data_t` with `hb_hashmap_t<hb_tag_t, face_table_info_t>`.
  - `compare_entries()` sort order: explicit `order`, then blob length, then tag (deterministic output).
  - `_hb_face_builder_data_reference_blob()` builds sfnt (`TrueTypeTag` vs `CFFTag`) and serializes via `OT::OpenTypeFontFile::serialize_single`.
  - `hb_face_builder_sort_tables()` lets caller prioritize table order (since 5.3.0).
- **Dependencies**: `hb-map.hh`, `hb-open-file.hh`, `hb-serialize.hh`, `hb-face.hh`, OT structs.
- **Integration role**: Used by `hb_face_reference_blob()` fallback path in `hb-face.cc` when a face cannot directly return whole-font blob.
- **Risks**:
  - Ownership subtlety in `hb_face_builder_add_table`: destroys input `blob` on set failure; callers must follow transfer semantics carefully.
  - Serialization failure paths rely on correct error propagation/allocation checks.
- **Study notes**: Understand `tag==0`/`HB_TAG_NONE` convention for whole-face blob access; this file is central to table->font reconstruction.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-face.cc`
- **Purpose**: Core lifecycle and API implementation for `hb_face_t` (creation from blob/tables/file, loaders, table access, metadata, immutability).
- **Important symbols/config**:
  - `hb_face_create_for_tables()` sets callback-based table provider.
  - `hb_face_create()` sanitizes as `OT::OpenTypeFontFile`, creates closure with blob+index.
  - `hb_face_create_or_fail()` validates index via `hb_face_count`.
  - Optional loader plumbing (`HB_NO_OPEN`, `HAVE_FREETYPE`, `HAVE_CORETEXT`, `HAVE_DIRECTWRITE`) via `supported_face_loaders`.
  - `HB_FACE_LOADER` env var controls default loader.
  - `hb_face_reference_blob()` fallback rebuilds via builder and `hb_face_get_table_tags`.
- **Dependencies**: `hb-open-file.hh`, `hb-ot-face.hh`, `hb-ot-cmap-table.hh`, optional backend headers.
- **Integration role**: Canonical bridge between raw font data and higher-level `hb_font_t`; also entry point for backend-specific loading.
- **Risks**:
  - Loader selection can silently vary by build/env (`HB_FACE_LOADER`), affecting format support.
  - Fallback blob reconstruction depends on table-tag callback availability and allocation success.
- **Study notes**: Track callback contracts (`reference_table`, `get_table_tags`) and object immutability behavior before mutation APIs.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-face.h`
- **Purpose**: Public C API declarations for face objects and face-builder APIs.
- **Important symbols/config**:
  - Opaque `hb_face_t`.
  - Creation APIs (`hb_face_create*`, file/blob + loader variants).
  - Callback typedefs: `hb_reference_table_func_t`, `hb_get_table_tags_func_t`.
  - Builder APIs: `hb_face_builder_create/add_table/sort_tables`.
- **Dependencies**: `hb-common.h`, `hb-blob.h`, `hb-map.h`, `hb-set.h`.
- **Integration role**: Stable ABI surface consumed by applications and backend integrations.
- **Risks**: Callback ownership/destroy semantics are easy to misuse from C callers.
- **Study notes**: Read with `hb-face.cc` to map each declaration to real fallback and lifecycle behavior.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-face.hh`
- **Purpose**: Internal C++ definition of `hb_face_t`.
- **Important symbols/config**:
  - Fields: `index`, atomic `upem`, atomic `num_glyphs`, table callback pointers, shaper dataset, `hb_ot_face_t table`.
  - `reference_table()` wraps callback and normalizes null to empty blob.
  - Lazy loaders: `get_upem()/get_num_glyphs()` calling private `load_*`.
  - Shape-plan cache list (`shape_plans`) unless `HB_NO_SHAPER`.
- **Dependencies**: `hb-shaper.hh`, `hb-shape-plan.hh`, `hb-ot-face.hh`.
- **Integration role**: Internal state holder used by shaping and table access pipelines.
- **Risks**: Internal cache invalidation/concurrency correctness depends on atomic and object lifecycle discipline.
- **Study notes**: Focus on lazy metrics loading and callback indirection, since many public APIs flow through these methods.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-fallback-shape.cc`
- **Purpose**: Minimal fallback shaper when advanced shapers are unavailable (`!HB_NO_FALLBACK_SHAPE`).
- **Important symbols/config**:
  - `_hb_fallback_shape()` maps codepoints to nominal glyphs, sets advances/origins per direction, handles default-ignorables as space if available.
  - Reverses buffer for backward directions; clears glyph flags.
  - Trivial face/font shaper-data create/destroy stubs.
- **Dependencies**: `hb-shaper-impl.hh`; runtime uses `hb_font_t`, `hb_unicode_funcs_t`, `hb_buffer_t`.
- **Integration role**: Safety net shaping path preserving basic glyph mapping/positioning.
- **Risks**: No script-specific shaping features (GSUB/GPOS complexity absent), so typographic quality is limited.
- **Study notes**: Useful baseline for understanding what “minimum shaping correctness” means in HarfBuzz.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-font.cc`
- **Purpose**: Main implementation of font function dispatch, font object lifecycle, backend func selection, scaling/synthetic transforms, variations, drawing/painting APIs.
- **Important symbols/config**:
  - Default/nil callback implementations for every `hb_font_funcs_t` method; parent-chaining and scaling logic.
  - `hb_font_funcs_set_*` generated setters with immutable checks and per-callback user-data/destroy handling.
  - `supported_font_funcs` + `HB_FONT_FUNCS` env var + `hb_font_set_funcs_using()`.
  - `hb_font_t` create/destroy/sub-font, serial invalidation via `changed()`.
  - Synthetic style APIs (`set_synthetic_bold/slant`) and variation APIs (`set_variations`, named instances, normalized/design coords).
  - Deprecated trampolines maintain compatibility for legacy callback forms.
- **Dependencies**: `hb-font.hh`, draw/paint machinery, OT var tables, optional backends (`ft`, `fontations`, `coretext`, `directwrite`).
- **Integration role**: Central runtime abstraction used by shaping engines to query glyph metrics, outlines, colors, and variation-aware behavior.
- **Risks**:
  - Complex callback layering (font funcs + parent + synthetic transforms) increases subtle behavior differences.
  - Variation setters allocate/replace coordinate arrays; partial failure leaves old state intact but needs careful caller expectations.
  - Backend selection can differ by build and environment.
- **Study notes**: Start with `hb_font_set_funcs_using`, `changed()`, and default callback fallbacks to understand most downstream behavior.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-font.h`
- **Purpose**: Public C API for font objects and virtual font-function interface.
- **Important symbols/config**:
  - Opaque `hb_font_t`, `hb_font_funcs_t`.
  - Full callback typedef set (metrics, glyph mapping, origins, extents, draw/paint).
  - Setters for callback hooks and high-level query APIs.
  - Runtime config APIs: scale/ppem/ptem, synthetic style, variations, named instance.
  - Constant `HB_FONT_NO_VAR_NAMED_INSTANCE`.
- **Dependencies**: `hb-face.h`, `hb-draw.h`, `hb-paint.h`.
- **Integration role**: Primary extension point for client-defined font backends.
- **Risks**: Large callback surface; inconsistent callback completeness can trigger fallback paths with different behavior/perf.
- **Study notes**: Pair with `hb-font.hh` for exact fallback semantics and synthetic adjustments.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-font.hh`
- **Purpose**: Internal C++ implementation for `hb_font_funcs_t` and `hb_font_t` behavior.
- **Important symbols/config**:
  - Macro-defined callback table (`HB_FONT_FUNCS_IMPLEMENT_CALLBACKS`) shared across struct/setter/getter logic.
  - `hb_font_t` internal state: scales, synthetic params, variation coords, parent/font-func pointers, serials.
  - Rich helper methods:
    - fallback origin/extents handling,
    - synthetic extents/outline adjustment,
    - direction-aware metric queries,
    - glyph string parse/format helpers,
    - cache invalidation in `changed()`.
- **Dependencies**: `hb-face.hh`, `hb-outline.hh`, `hb-paint-extents.hh`, shaper infra.
- **Integration role**: Encapsulates the actual behavior behind public C APIs in `hb-font.cc`.
- **Risks**:
  - Synthetic + fallback + parent-scaling interactions are subtle and can change output metrics.
  - Serial/data invalidation (`data.fini()`) is critical for correctness after any mutation.
- **Study notes**: Key file for debugging metric mismatches and synthetic-style side effects.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-fontations.h`
- **Purpose**: Public integration header for Fontations backend.
- **Important symbols/config**:
  - `hb_fontations_font_set_funcs(hb_font_t*)` (since 11.0.0).
- **Dependencies**: `hb.h`; actual implementation is elsewhere.
- **Integration role**: Enables selecting Fontations-backed font funcs via direct call or `hb_font_set_funcs_using("fontations")` when built with support.
- **Risks**: Availability depends on `HAVE_FONTATIONS` build config in core.
- **Study notes**: Small API shim; behavior lives in backend implementation and generic font dispatch.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-free-pool.hh`
- **Purpose**: Simple internal free-list pool allocator template for small persistent objects.
- **Important symbols/config**:
  - `template <typename T, unsigned ChunkLen=32> hb_free_pool_t`.
  - `alloc()` lazily allocates chunk and threads intrachunk free list.
  - `release()` pushes object back to free list.
  - Static assertions ensure pointer-sized slot compatibility.
- **Dependencies**: `hb.hh`, `hb_vector_t`, HarfBuzz alloc/free helpers.
- **Integration role**: Low-overhead reusable allocator utility for internal structures.
- **Risks**:
  - Not thread-safe.
  - `release()` assumes caller returns only pool-owned objects.
  - Potential memory retention (chunks live until pool destruction).
- **Study notes**: Good candidate for profiling object churn hotspots; simplicity is intentional over allocator sophistication.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ft-colr.hh`
- **Purpose**: FreeType COLR bridge translating FT color glyph paint graph/layers into HarfBuzz paint callbacks.
- **Important symbols/config**:
  - `_hb_ft_paint_composite_mode()` maps FT composite enums to HB paint modes.
  - `hb_ft_paint_context_t` tracks palette, recursion/cycle guards (`hb_decycler_t`), depth/edge limits.
  - `_hb_ft_paint()` recursive dispatcher for COLRv1 paint formats (solid/gradients/glyph refs/transforms/composites).
  - `hb_ft_paint_glyph_colr()` entrypoint handling COLRv1 first, then COLRv0 layers fallback.
  - Honors custom palette overrides via `paint_funcs->custom_palette_color`.
- **Dependencies**: FreeType `FT_COLOR_H`, HarfBuzz paint/decycler/bounded utilities, `hb_ft_font_t`.
- **Integration role**: Core of HarfBuzz+FreeType color glyph rendering path, including clipping and transform handling.
- **Risks**:
  - Complex recursion/graph traversal; bounded by `HB_MAX_NESTING_LEVEL` and `HB_MAX_GRAPH_EDGE_COUNT`.
  - Lock/unlock around callback invocations is delicate for thread safety/reentrancy.
  - Palette/alpha conversions depend on FT fixed-point conventions (noted compatibility workaround).
- **Study notes**: Study with COLRv1 spec and FT APIs; this file is key for debugging color glyph rendering mismatches between backends.

