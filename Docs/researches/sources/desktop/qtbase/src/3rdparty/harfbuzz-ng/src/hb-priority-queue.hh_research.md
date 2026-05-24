# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-priority-queue.hh

Source group: `group-013975-94e0d6394d26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint.h`

- **Purpose**: Public C API for HarfBuzz paint callbacks used by `hb_font_paint_glyph()` (COLRv0/v1, image glyphs, palette overrides, compositing groups).
- **Key symbols/config**: `hb_paint_funcs_t`, callback typedefs (`push/pop_transform`, clip, color, image, gradients, group, palette override), `hb_color_line_t`, `hb_paint_extend_t`, `hb_paint_composite_mode_t`, image format tags (`PNG`, `SVG`, `BGRA`), manual dispatch helpers (`hb_paint_*`).
- **Dependencies**: `hb-common.h`, `hb-draw.h`; tightly coupled to `hb_font_t`, `hb_blob_t`, color/geometry types, and OpenType COLR semantics.
- **Integration role**: Contract layer between HarfBuzz paint traversal and backend renderer implementation.
- **Risks**: Push/pop nesting must be balanced; `hb_color_line_t` lifetime is callback-local; foreground-color semantics require careful alpha handling; some callbacks optional by glyph/table type.
- **Study notes**: Since-tags show API evolution (notably 14.2.0 clip-path/group-for/sweep tiling helpers); COLR spec links define expected math/compositing behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint.hh`

- **Purpose**: Internal C++ implementation container for `hb_paint_funcs_t` function pointers plus userdata/destructors and utility transform helpers.
- **Key symbols/config**: `HB_PAINT_FUNCS_IMPLEMENT_CALLBACKS` macro expands callback slots consistently across `func`, `user_data`, `destroy`; convenience methods for push/scale/rotate/skew and font/inverse-font transforms; `hb_color_lerp`.
- **Dependencies**: `hb.hh`, `hb-face.hh`, `hb-font.hh`, `hb-geometry.hh`.
- **Integration role**: Bridges public C API to internal method-style dispatch and shared transform helpers used by paint engines.
- **Risks**: `color_glyph()` forwards `user_data->push_clip_glyph` instead of `user_data->color_glyph` (looks like a likely wiring bug); relies on caller honoring transform stack semantics.
- **Study notes**: `push_transform` normalizes `-0.f` translation to `0.f`, likely to avoid backend matrix edge-case handling.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-priority-queue.hh`

- **Purpose**: Generic binary min-heap priority queue (`hb_priority_queue_t<K>`) with insert/extract-min.
- **Key symbols/config**: `item_t = hb_pair_t<K,unsigned>`, `insert`, `pop_minimum`, `minimum`, `bubble_up`, `bubble_down`, heap index helpers.
- **Dependencies**: `hb.hh`, `hb-vector.hh`.
- **Integration role**: Reusable utility for graph/layout/ordering algorithms in HarfBuzz internals.
- **Risks**: Assumes `K` has total ordering via `<=`/`<`; no stable tie-breaker beyond heap behavior; error state comes from backing vector allocation.
- **Study notes**: Constructor can heapify an existing vector in-place; sink-style `operator<<` exists for pipeline usage.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster-draw.cc`

- **Purpose**: Outline rasterizer implementation (`hb_raster_draw_t`) producing A8 coverage images from draw callbacks.
- **Key symbols/config**: Fixed-point pipeline (`HB_RASTER_PIXEL_BITS=8`), edge list `hb_raster_edge_t`, curve flattening (`flatten_quadratic/cubic_*`), analytic scanline accumulation (`area`/`cover`), SIMD row conversion (NEON/SSE2), render entry `hb_raster_draw_render`.
- **Dependencies**: `hb-raster-image.hh`, `hb-geometry.hh`, `hb-machinery.hh`, optional SIMD headers, `hb_draw_funcs_t` callbacks.
- **Integration role**: Core geometry-to-mask engine; also used by raster paint clipping (`clip_rdr` flow).
- **Risks**: Flatteners currently hardwired to recursive paths (`if (false)` gates disable FD variants); numeric edge cases around extreme transforms/fixed-point clamp; relies on winding correctness and balanced path emission.
- **Study notes**: Has reusable image recycling to avoid allocations; `HB_SCOPE_GUARD` ensures one-shot geometry cleanup after render.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster-image.cc`

- **Purpose**: Raster image storage ops: configure/clear/buffer access, PNG decode/encode (if enabled), and full blend-mode compositing.
- **Key symbols/config**: `hb_raster_image_t::configure`, PNG read/write adapters with `setjmp` error paths, premultiplied BGRA conversions, `composite_pixel` supporting HarfBuzz paint composite modes including HSL modes.
- **Dependencies**: `hb-raster-image.hh`, optional `libpng` (`HAVE_PNG`), math functions.
- **Integration role**: Shared image backend for both outline raster (`A8`) and paint raster (`BGRA32`) plus group compositing.
- **Risks**: Heavy per-pixel float math for advanced blend modes; PNG path has many allocation/overflow branches to maintain; only BGRA32 serializes to PNG.
- **Study notes**: Internal buffer rows are bottom-to-top; PNG conversion flips vertically and converts between straight-alpha PNG and premultiplied internal format.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster-image.hh`

- **Purpose**: Internal struct definition for `hb_raster_image_t`.
- **Key symbols/config**: `buffer`, `extents`, `format`, internal methods (`configure`, PNG serialize/deserialize, `composite_from`), helper `hb_raster_image_composite`.
- **Dependencies**: `hb-raster.hh`, `hb-raster.h`, object/vector infrastructure.
- **Integration role**: Private backing type behind public raster-image API.
- **Risks**: Correctness depends on `extents/stride/format` coherence before direct buffer use by callers.
- **Study notes**: Exposes minimal internal surface API; ownership/lifetime managed via HarfBuzz object header conventions.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster-paint.cc`

- **Purpose**: COLR/image paint renderer (`hb_raster_paint_t`) implementing `hb_paint_funcs_t` into BGRA32 surfaces.
- **Key symbols/config**: Lazy init (`ensure_initialized`), transform/clip/group stacks, clip-path rasterization through `clip_rdr`, solid/image/linear/radial/sweep paint callbacks, LUT-based gradient acceleration (`GRADIENT_LUT_SIZE=256`, threshold area), custom palette override callback.
- **Dependencies**: `hb-raster-paint.hh`, `hb-paint.hh`, `hb-machinery.hh`, math, `hb_font_paint_glyph*`.
- **Integration role**: Primary color glyph raster backend; consumes HarfBuzz paint traversal and outputs final `hb_raster_image_t`.
- **Risks**: Many stateful stacks require strict push/pop pairing; clip alpha buffers can be large; inverse-transform singularities early-return silently; image rendering currently supports BGRA/PNG but not SVG path here.
- **Study notes**: `hb_raster_paint_glyph()` wraps paint with base transform push/pop; default `color_glyph` callback returns false (delegates to generic traversal/fallback path).

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster-paint.hh`

- **Purpose**: Internal data model for paint context and clip/surface caches.
- **Key symbols/config**: `hb_raster_clip_t` (rect fast path + optional alpha mask), `hb_raster_paint_t` configuration/state stacks, surface freelist, scratch color-stop storage, effective-transform helpers.
- **Dependencies**: `hb-raster-image.hh`, `hb-geometry.hh`, HarfBuzz containers/maps.
- **Integration role**: Shared state container for all raster paint callbacks in `hb-raster-paint.cc`.
- **Risks**: Validity of non-rect clip masks depends on stride/length invariants; cache growth may increase memory footprint for long-lived contexts.
- **Study notes**: `apply_scale_factor()` scales transform components directly (post-transform minification model).

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster.cc`

- **Purpose**: API documentation module for raster subsystem (`SECTION:hb-raster`).
- **Key symbols/config**: Describes `hb_raster_draw_t` (A8) and `hb_raster_paint_t` (BGRA32) usage flows.
- **Dependencies**: Includes only `hb-raster.h`.
- **Integration role**: Central docs entrypoint for generated reference/manuals.
- **Risks**: Sample snippets appear slightly stale vs current signatures in comments (worth cross-check when publishing docs).
- **Study notes**: Emphasizes explicit extents setup for deterministic output and allocation behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster.h`

- **Purpose**: Public C API for raster images, outline rasterization, and color paint rasterization.
- **Key symbols/config**: `hb_raster_format_t`, `hb_raster_extents_t`, opaque handles (`hb_raster_image_t`, `hb_raster_draw_t`, `hb_raster_paint_t`), lifecycle/config/render/reset APIs.
- **Dependencies**: `hb.h`; interoperates with `hb_draw_funcs_t`, `hb_paint_funcs_t`, fonts/blobs/colors.
- **Integration role**: External-facing entry point for clients needing glyph raster output from HarfBuzz.
- **Risks**: Caller must manage object lifetimes and render sequencing (`set extents` + draw/paint + render); format/stride assumptions can cause misuse if ignored.
- **Study notes**: C++ vtable macros at bottom integrate these opaque objects with HarfBuzz’s C++ object model when enabled.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-raster.hh`

- **Purpose**: Shared low-level pixel math helpers for raster modules.
- **Key symbols/config**: `hb_raster_div255`, `hb_raster_pack_pixel`, `hb_raster_src_over`, `hb_raster_alpha_mul`.
- **Dependencies**: `hb.hh`.
- **Integration role**: Core premultiplied-alpha arithmetic used by painting and compositing hot paths.
- **Risks**: `hb_raster_div255` currently uses approximate `(a+255)>>8`; introduces small rounding differences versus exact divide.
- **Study notes**: Fast-path branches for `alpha=0/255` in compositing helpers reduce common-case cost.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-repacker.hh`

- **Purpose**: Overflow-resolution engine for serialized OpenType table graphs (especially GSUB/GPOS).
- **Key symbols/config**: `lookup_size_t`, `_presplit_subtables_if_needed`, `_promote_extensions_if_needed`, `_try_isolating_subgraphs`, `_resolve_shared_overflow`, `_process_overflows`, `hb_resolve_graph_overflows`, template `hb_resolve_overflows`.
- **Dependencies**: OpenType graph modules (`graph.hh`, `gsubgpos-graph.hh`, `serialize.hh`), HarfBuzz map/vector/set utilities.
- **Integration role**: Post-processing pass to reorder/transform graph serialization to avoid 16-bit offset overflows.
- **Risks**: Heuristic/iterative process may fail under complex constraints; extension promotion sizing is conservative and may overestimate; bounded by `max_rounds` and global iteration cap.
- **Study notes**: Includes GSUB/GPOS-specific specialization path (subtable splitting + extension lookup promotion) and fallback rerun with stricter options if initial pass fails.

