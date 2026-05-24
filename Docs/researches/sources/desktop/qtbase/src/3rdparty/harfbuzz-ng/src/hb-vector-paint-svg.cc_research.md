# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-paint-svg.cc

Source group: `group-013978-580427914632`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-unicode.h`
- Purpose: Public C API for Unicode property access in HarfBuzz via pluggable `hb_unicode_funcs_t`.
- Important symbols/configuration: `HB_UNICODE_MAX`; `hb_unicode_general_category_t`; `hb_unicode_combining_class_t` (explicit numeric CCC values, `INVALID=255`); callback typedefs and setter/getter APIs; immutability/user-data APIs.
- Dependencies: `hb-common.h` types/macros (`hb_codepoint_t`, `hb_script_t`, `hb_bool_t`, user-data/destroy hooks).
- Integration role: Core shaping code queries this interface for category/script/mirroring/compose/decompose; clients can override behavior by installing custom callbacks.
- Risks: API warns future Unicode may add CCC values (0..254), so switch statements must not assume enum-closed sets.
- Study notes: Include-guard enforces including via `<hb.h>`; this file is API contract, implementation details live in `.hh/.cc`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-unicode.hh`
- Purpose: Internal C++ implementation details for `hb_unicode_funcs_t` and Unicode helper logic used during shaping.
- Important symbols/configuration: callback-table macros (`HB_UNICODE_FUNCS_IMPLEMENT_CALLBACKS*`), `modified_combining_class()`, `is_default_ignorable()`, `space_fallback_type()`, `vertical_char_for()`, modified CCC constants for Hebrew/Arabic/Indic/Thai/Tibetan behavior.
- Dependencies: `hb.hh`; external `_hb_modified_combining_class[256]`; internal UCD provider `hb_ucd_get_unicode_funcs()`.
- Integration role: Normalizes/adjusts Unicode properties into shaping-friendly behavior (ordering tweaks, ignorable detection, vertical substitution hints).
- Risks: Hardcoded Unicode-property ranges/comments can drift from newer Unicode versions; multiple script-specific reorder hacks are behavior-critical and fragile.
- Study notes: Compare with generated UCD tables to verify update policy; deprecated callback paths are gated by `HB_DISABLE_DEPRECATED`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-uniscribe.cc`
- Purpose: Windows Uniscribe shaper backend (`HAVE_UNISCRIBE`) implementing HarfBuzz shaping through `usp10.dll`.
- Important symbols/configuration: dynamic function pointers (`Script*OpenType`) with fallback wrappers to classic `ScriptItemize/Shape/Place`; face/font data structs; `_hb_rename_font()` name-table rewrite; `_hb_uniscribe_shape()` end-to-end shaping pipeline.
- Dependencies: Windows APIs (`windows.h`, `usp10.h`, `rpc.h`), HarfBuzz internals (`hb-ms-feature-ranges.hh`, `hb-open-file.hh`, `hb-ot-name-table.hh`, `hb-ot-layout.h`).
- Integration role: Optional platform shaper path; builds UTF-16 input, itemizes by script/bidi, applies OT features, maps clusters/advances/offsets back to HB buffer.
- Risks: Many manual low-level operations (scratch allocation math, pointer casts, TTC table mutation, retry/grow loops); fixed `MAX_ITEMS` cap; TODO for vertical positioning; platform/thread lifetime concerns around `SCRIPT_CACHE` and GDI objects.
- Study notes: The fallback path keeps old Uniscribe compatibility; inspect error/retry branches (`USP_E_SCRIPT_NOT_IN_FONT`, `E_NOT_SUFFICIENT_BUFFER`) when debugging missing glyph runs.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-uniscribe.h`
- Purpose: Public Windows integration header exposing Uniscribe-related font handles from `hb_font_t`.
- Important symbols/configuration: `hb_uniscribe_font_get_logfontw()`, `hb_uniscribe_font_get_hfont()`.
- Dependencies: `hb.h`, `windows.h`.
- Integration role: Lets embedding apps reuse HarfBuzz-created Windows font objects in adjacent Windows text/render APIs.
- Risks: Windows-only surface; consumers must respect lifetime of returned pointers/handles.
- Study notes: Minimal API by design; shaping logic is entirely in `hb-uniscribe.cc`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-utf.hh`
- Purpose: Internal UTF codec utilities for UTF-8/16/32, Latin-1, ASCII decode/encode/iteration.
- Important symbols/configuration: `hb_utf8_t`, `hb_utf16_xe_t`, `hb_utf32_xe_t<validate>`, `hb_latin1_t`, `hb_ascii_t`, `hb_utf_offset_to_pointer`.
- Dependencies: `hb.hh`, `hb-open-type.hh` (for big-endian UTF-16 type).
- Integration role: Shared text ingestion/offset conversion helpers used by buffer/text APIs and parsers.
- Risks: Invalid sequences map to replacement codepoint; behavior is strict well-formed parsing (important for caller expectations); pointer arithmetic correctness is critical.
- Study notes: UTF-8 decoder intentionally emits one replacement per ill-formed byte; UTF-32 has opt-out validation variant for trusted inputs.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-buf.hh`
- Purpose: Specialized growable char buffer for vector backends (SVG/PDF), with numeric/color/base64 serializers.
- Important symbols/configuration: `hb_vector_buf_t` (`precision`, `scale_precision()`, `append_num()`, `append_svg_color()`, `append_base64()`), locale-aware decimal normalization.
- Dependencies: `hb-vector.hh`, `hb.hh`, libc math/string/stdio.
- Integration role: Fundamental output builder used by draw/paint/path/vector renderers.
- Risks: `append_svg_color(..., with_alpha=true)` appends partial attribute fragment (`" fill-opacity="...`) and requires caller context correctness; formatting uses float and locale-sensitive conversion path.
- Study notes: Numeric output trims trailing zeros; NaN/inf become `0`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-draw.cc`
- Purpose: Implements `hb_vector_draw_t` API for monochrome glyph-outline conversion to SVG/PDF.
- Important symbols/configuration: format-specific draw callbacks; lazy loaders for immutable `hb_draw_funcs_t`; renderers `hb_vector_draw_render_svg/pdf`; lifecycle/user-data/transform/extents/color/precision APIs.
- Dependencies: `hb-vector-draw.hh`, `hb-vector-path.hh`, `hb.hh`.
- Integration role: “Draw” path (outline only) parallel to color “paint” pipeline; emits standalone SVG/PDF blobs.
- Risks: Manual PDF object/xref assembly; no compression; format-specific state handling must stay in sync with clear/reset semantics.
- Study notes: `hb_vector_draw_glyph_or_fail()` optionally expands extents from `hb_font_get_glyph_extents()` and delegates actual outline extraction to `hb_font_draw_glyph_or_fail()`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-draw.hh`
- Purpose: Internal state container for vector draw contexts.
- Important symbols/configuration: `hb_vector_draw_t` fields (`transform`, scale factors, extents, fg/bg, `defs/body/path`, PDF ExtGState dictionary/counter, recycled blob); `flush_path_svg/pdf()`; coordinate transform helpers.
- Dependencies: `hb-vector.h`, `hb-geometry.hh`, `hb-machinery.hh`, `hb-vector-buf.hh`, `hb-vector-internal.hh`.
- Integration role: Shared mutable state manipulated by draw C API in `.cc`.
- Risks: PDF-specific fields (`pdf_extgstate_*`) are easy to mishandle if clear/reset paths miss them; foreground alpha maps to ExtGState emissions.
- Study notes: Path coordinates are transformed/scaled before serialization; format switch happens in `flush_path()`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-internal.hh`
- Purpose: Shared internal helpers for vector draw/paint: blob recycling metadata, coordinate transforms, extents union.
- Important symbols/configuration: `hb_vector_blob_meta_t`; `hb_buf_blob_from()` / `hb_buf_recover_recycled()`; `hb_vector_transform_point()`; `hb_vector_set_glyph_extents_common()`; SVG instance transform emitter.
- Dependencies: `hb-vector.h`.
- Integration role: Avoids repeated allocations across renders and centralizes transform/extents math used by both draw and paint backends.
- Risks: Complex ownership transitions (`transferred`, `in_replace`) are subtle; misuse can leak or double-free; helper key is translation-unit static (intentional but requires consistent usage path).
- Study notes: Extents are computed from transformed glyph-box corners, not analytic curves.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-paint-pdf.cc`
- Purpose: PDF paint backend for COLRv0/v1-style color glyph rendering.
- Important symbols/configuration: `hb_pdf_resources_t` object collector; paint callbacks (clip/transform/group/color/image/gradients); PNG parsing; gradient function builders (Type 2/3); sweep mesh shading (Type 6); blend mode mapping; optional zlib path for indexed-alpha mask.
- Dependencies: `hb-vector-paint.hh`, `hb-vector-draw.hh`, `hb-paint.hh`, optional `zlib` (`HAVE_ZLIB`).
- Integration role: Implements `hb_vector_paint_pdf_funcs_get()` and `hb_vector_paint_render_pdf()` used via generic `hb_vector_paint_*` API.
- Risks: Significant approximation logic (sweep gradients, Porter-Duff fallback to blend modes); PNG support is constrained (8-bit paths, manual chunk parsing); resource/object bookkeeping is manual and error-prone.
- Study notes: Uses soft masks (`/SMask`) for gradient/image alpha; content/resources are emitted as handcrafted minimal PDF 1.4.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-paint-svg.cc`
- Purpose: SVG paint backend for color glyph paint graph emission.
- Important symbols/configuration: paint callback table; `<defs>` management for clips/gradients; sweep-gradient tessellation into path wedges; composite mode mapping to `mix-blend-mode`; custom palette callback support.
- Dependencies: `hb-vector-paint.hh`, `hb-paint.hh`, `hb-vector-path.hh`.
- Integration role: Implements `hb_vector_paint_svg_funcs_get()` and `hb_vector_paint_render_svg()`.
- Risks: SVG output size can explode for sweep gradients and deep paint trees; many composite modes are approximations/not exact Porter-Duff; transform-group depth hard-limited (overflow tracked/skipped).
- Study notes: ID prefixing is essential to avoid cross-document collisions when combining multiple generated SVG fragments.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-paint.cc`
- Purpose: Format-agnostic `hb_vector_paint_t` API implementation and lifecycle/state management.
- Important symbols/configuration: create/reference/destroy; transform/scale/extents/palette/custom-color setters; glyph paint helpers (`_impl`, fallible vs fallback); clear/reset/render dispatch.
- Dependencies: `hb-vector-paint.hh`, `hb-vector-path.hh`, `hb-font.hh`.
- Integration role: Main public entrypoint for color vector output; delegates backend specifics to SVG/PDF modules.
- Risks: State persistence semantics are nuanced (clear keeps user config/custom palette, reset reinitializes most but not all caller expectations); failure behavior differs between `*_glyph` and `*_glyph_or_fail`.
- Study notes: Per-glyph transform push/pop is done through backend paint funcs; extents expansion uses shared helper.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-paint.hh`
- Purpose: Internal definition of `hb_vector_paint_t` state and helpers.
- Important symbols/configuration: group stack, clip/gradient counters, recursion guard (`color_glyph_depth`, `active_color_glyphs`), scratch buffers (`color_stops_scratch`, `captured_scratch`), `ensure_initialized()`, scale helpers `sx/sy`.
- Dependencies: `hb-vector.h`, `hb-geometry.hh`, `hb-map.hh`, `hb-vector-path.hh`, `hb-vector-internal.hh`.
- Integration role: Shared runtime state consumed by both paint backends and generic API layer.
- Risks: Lazy initialization/group-stack assumptions can fail under allocation pressure; recursion guard must stay correct to prevent cyclic color-glyph painting loops.
- Study notes: `defs` is repurposed by PDF backend to stash resource pointer metadata.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-path.cc`
- Purpose: Converts `hb_draw_*` callback streams into serialized SVG path data or PDF path operators.
- Important symbols/configuration: `hb_vector_{svg,pdf}_path_*` callbacks; format-specific lazy-loaded draw-func tables; sink writes with configurable precision and scale.
- Dependencies: `hb-vector-path.hh`, `hb-vector-buf.hh`, `hb-vector-internal.hh`.
- Integration role: Reused by draw backend and paint backend for glyph outlines and arbitrary clip paths.
- Risks: Serialization correctness is critical for downstream parsers/renderers; PDF quadratic commands rely on fallback-to-cubic behavior.
- Study notes: SVG uses compact `M/L/Q/C/Z`; PDF uses operator form (`m/l/c/h`) with line breaks for readability.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector-path.hh`
- Purpose: Declares lightweight path sink and accessor APIs for SVG/PDF draw-function sets.
- Important symbols/configuration: `hb_vector_path_sink_t` (`path`, `precision`, `x_scale`, `y_scale`), getters for SVG/PDF/general path draw funcs.
- Dependencies: `hb-draw.h`, `hb-vector-buf.hh`, `hb-vector.h`, `hb-vector.hh`.
- Integration role: Shared interface contract between path serialization producers and vector backends.
- Risks: Sink is non-owning; caller must guarantee buffer lifetime and initialized precision/scales.
- Study notes: Explicitly designed as low-overhead bridge, not a geometry model.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector.cc`
- Purpose: Vector module top-level docs and locale-decimal-point helper implementation.
- Important symbols/configuration: lazy loader for decimal separator (`hb_vector_decimal_point_get()`), optional locale probing (`HB_NO_SETLOCALE`, `HAVE_LOCALECONV_L`).
- Dependencies: `hb-machinery.hh`, `hb-vector-buf.hh`.
- Integration role: Supports stable numeric serialization across locales for SVG/PDF outputs.
- Risks: Locale-dependent decimal separator handling adds global/runtime variability; fallback logic must always normalize to `.` in emitted formats.
- Study notes: Documentation clarifies split between outline (`hb_vector_draw_t`) and color paint (`hb_vector_paint_t`) workflows.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector.h`
- Purpose: Public C API for HarfBuzz vector conversion (SVG/PDF), both draw and paint contexts.
- Important symbols/configuration: `hb_vector_format_t`, `hb_vector_extents_t`, `hb_vector_extents_mode_t`; full API surface for `hb_vector_draw_t` and `hb_vector_paint_t`.
- Dependencies: `hb.h`; optional C++ vtable helpers gated by `HB_CPLUSPLUS_HH`.
- Integration role: External entrypoint for applications/tools (`hb-vector`-style output generation) and bindings.
- Risks: API consumers must manage extents/update modes and object lifetimes correctly; render calls clear accumulated content by design.
- Study notes: “Since” tags indicate rapid API evolution (13.0.0+ core, 14.2.0 convenience/state additions).

