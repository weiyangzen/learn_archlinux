# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-face-table-list.hh

Source group: `group-013967-0824493b98ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cff1-table.hh`
- Purpose: Implements OpenType `CFF ` (CFF1) table parsing, sanitization, serialization/subsetting helpers, and runtime accelerators for glyph mapping, names, extents, and outlines.
- Important symbols/configuration: `HB_OT_TAG_CFF1`; `Encoding`/`Charset` format structs; dict interpreters (`cff1_top_dict_interpreter_t`, `cff1_font_dict_interpreter_t`); `accelerator_templ_t` and concrete `accelerator_t` / `accelerator_subset_t`; predefined encoding/charset IDs; CFF standard string table hookup.
- Dependencies: `hb-ot-cff-common.hh`, `hb-subset-cff-common.hh`, `hb-draw.hh`, `hb-paint.hh`, plus shared HarfBuzz sanitize/serialize primitives and CFF charstring/dict interpreter machinery.
- Integration role: Core CFF1 backend used by OT face/font layers for glyph lookup (`glyph<->sid<->code`), glyph name APIs, path/extents extraction, and subset serialization plans.
- Risks: Many offset-driven `StructAtOffsetOrNull` reads and format-dependent unions require strict sanitize correctness; CID vs non-CID branches are complex; supplement/predefined encoding logic can be error-prone if assumptions drift.
- Study notes: Focus on `accelerator_templ_t` constructor flow (top dict parse → charset/encoding/FD parse → private dict/subrs wiring) and on `Encoding`/`Charset` format switching logic.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cff2-table.cc`
- Purpose: Implements CFF2 runtime geometry operations: glyph extents calculation and path emission from CFF2 charstrings.
- Important symbols/configuration: `cff2_extents_param_t`, `cff2_path_param_t`, path processor specializations (`cff2_path_procs_extents_t`, `cff2_path_procs_path_t`), and `OT::cff2::accelerator_t::{get_extents[_at],get_path[_at]}`.
- Dependencies: `hb-ot-cff2-table.hh`, `hb-cff2-interp-cs.hh`, `hb-draw.hh`; uses charstring interpreter templates and font variation coordinates.
- Integration role: Supplies shape/render-adjacent callbacks used by the OT font backend when outline data comes from CFF2.
- Risks: Extents are based on control-point bounds (not exact curve extrema); coordinate scaling/rounding and variation coord propagation are precision-sensitive.
- Study notes: Compare extents interpreter vs path interpreter; both share charstring traversal but differ only in side effects.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cff2-table.hh`
- Purpose: Declares CFF2 table model, FDSelect/variation-store structures, dict interpreters, and accelerator scaffolding for parse/subset workflows.
- Important symbols/configuration: `HB_OT_TAG_CFF2`; `CFF2FDSelect`; `CFF2ItemVariationStore`; dict value/opset types (`cff2_top_dict_values_t`, `cff2_private_dict_values_t`, etc.); `cff2::accelerator_templ_t` and derived accelerators.
- Dependencies: same CFF common/subset headers plus draw/paint headers; relies on shared dict interpreter and variation-store types.
- Integration role: Structural counterpart to `hb-ot-cff2-table.cc`; parsed state is consumed by extents/path code and by subsetting pipelines.
- Risks: Multiple offset-bearing dict ops (`vstore`, `FDSelect`, `Subrs`) and per-FD private-dict parsing paths raise malformed-font edge cases.
- Study notes: Track how top-dict offsets are resolved and how per-FD private dict `ivs`/`Subrs` state is captured for charstring execution.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cmap-table.hh`
- Purpose: Full `cmap` implementation: decode/serialize/sanitize multiple formats (0/4/6/10/12/13/14), variation selector handling, subsetting, and lookup acceleration/caching.
- Important symbols/configuration: `CmapSubtable*` format structs; format-4 `accelerator_t`; `VariationSelectorRecord` + `CmapSubtableFormat14`; `SubtableUnicodesCache`; `cmap::accelerator_t` subtable selection policy.
- Dependencies: `hb-open-type.hh`, OS/2 + Arabic PUA helpers, `hb-set`, `hb-map`, caches, serializer/sanitizer framework.
- Integration role: Primary Unicode→glyph and UVS mapping backend used by `hb_ot_font` nominal/variation glyph callbacks and by subsetting closure logic.
- Risks: Format-4 range math and index arithmetic are delicate; subtable-size dependent lookups must stay bounds-safe; subset dedup/drop decisions can affect compatibility.
- Study notes: Read `find_best_subtable()` selection order and format-4 fast path; then follow `subset()` + `serialize()` handling for format 4/12/14.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-color.cc`
- Purpose: Public OT color API implementations for CPAL/COLR/SVG/CBDT/sbix queries and blob retrieval.
- Important symbols/configuration: exported `hb_ot_color_*` functions; compile gates `HB_NO_COLOR`, `HB_NO_SVG`; COLRv0 (`has_layers`) vs COLRv1 (`has_paint`) split.
- Dependencies: `hb-ot.h` and color table implementations under `OT/Color/*`.
- Integration role: Thin stable C API forwarding into face table accelerators; consumed by clients needing palette/layer/vector/bitmap color glyph data.
- Risks: Behavior depends on build flags and table presence; PNG retrieval preference (`sbix` then `CBDT`) may matter for caller expectations.
- Study notes: This file is intentionally mostly delegation; table-specific behavior lives in `OT/Color/...` implementations.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-color.h`
- Purpose: Declares public HarfBuzz OpenType color API and data types.
- Important symbols/configuration: palette flag enum `hb_ot_color_palette_flags_t`, `hb_ot_color_layer_t`, and color/SVG/PNG query function declarations.
- Dependencies: `hb.h`, `hb-ot-name.h`; include guard enforces inclusion via `hb-ot.h`.
- Integration role: C-facing ABI contract paired with implementations in `hb-ot-color.cc`.
- Risks: ABI-sensitive surface; enum/struct stability is critical.
- Study notes: Map declarations directly to cc implementations to understand capability coverage.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-deprecated.h`
- Purpose: Houses deprecated OT macros/types/functions and compatibility aliases.
- Important symbols/configuration: legacy macros (`HB_OT_MATH_SCRIPT`, `HB_OT_VAR_NO_AXIS_INDEX`), deprecated var-axis type/API, deprecated layout helpers.
- Dependencies: `hb.h`, `hb-ot-name.h`; gated by `HB_DISABLE_DEPRECATED`.
- Integration role: Source compatibility bridge for older consumers while steering toward replacement APIs via `HB_DEPRECATED_FOR`.
- Risks: Legacy APIs can persist in downstream code; semantic mismatch with newer behavior is possible.
- Study notes: Useful mainly during migration audits; not core runtime logic.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-face-table-list.hh`
- Purpose: Central table registry macro list defining which OT/AAT/color/var tables are lazily loaded on `hb_face_t`.
- Important symbols/configuration: `HB_OT_CORE_TABLE`, `HB_OT_ACCELERATOR`, feature-gated table entries (`HB_NO_*`).
- Dependencies: consumed by multiple compile units via macro redefinition pattern.
- Integration role: Single source of truth for face table members/init/fini/order generation.
- Risks: Adding/removing entries affects object layout, lazy-loader order, and compile-time feature matrix.
- Study notes: Track this file first when investigating “why table X not loaded” issues.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-face.cc`
- Purpose: Implements `hb_ot_face_t` initialization/finalization by expanding the table list macros.
- Important symbols/configuration: `hb_ot_face_t::init0`, `hb_ot_face_t::fini`.
- Dependencies: includes concrete table headers so lazy loaders can instantiate.
- Integration role: Lifecycle glue for all OT table loader members attached to a face.
- Risks: Macro-driven init/fini ordering must stay consistent with declarations.
- Study notes: Very small file; behavior is mostly defined by `hb-ot-face-table-list.hh`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-face.hh`
- Purpose: Declares `hb_ot_face_t`, the per-face container of lazy-loaded OT tables/accelerators.
- Important symbols/configuration: table forward declarations via macros; `order_t` enum; member template instantiations (`hb_table_lazy_loader_t`, `hb_face_lazy_loader_t`).
- Dependencies: `hb-machinery.hh` and the table-list macro file.
- Integration role: Core face-side cache/loader hub used by virtually all OT operations.
- Risks: Macro expansion dictates ABI/layout; mistakes can break lazy loader semantics.
- Study notes: Understand the distinction between core table loaders and accelerator loaders.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-font.cc`
- Purpose: Implements HarfBuzz’s OpenType font funcs (glyph mapping, advances, origins, extents, names, drawing, painting) and runtime caches.
- Important symbols/configuration: `hb_ot_font_t` with cache groups (`h`, `v`, `v_origin`, `draw`), serial invalidation in `check_serial`, callback implementations, and `hb_ot_font_set_funcs`.
- Dependencies: OT face/table accelerators (`cmap`, `hmtx/vmtx`, `glyf`, `cff1/2`, `COLR`, bitmap/SVG, variations).
- Integration role: Main bridge from generic `hb_font_t` callback API to OT table-specific logic.
- Risks: Cache lifetime/concurrency with atomic swap loops is subtle; variation/no-variation fallback paths are duplicated and easy to desync; many compile-time feature gates alter behavior.
- Study notes: Follow callback chain from `hb_ot_font_set_funcs` to per-operation function, then inspect cache acquisition/release and fallback order.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-font.h`
- Purpose: Declares the public helper to attach HarfBuzz OT font funcs to an `hb_font_t`.
- Important symbols/configuration: `hb_ot_font_set_funcs`.
- Dependencies: `hb.h`; inclusion enforced through `hb-ot.h`.
- Integration role: Public entrypoint for enabling this backend explicitly (though default for created fonts).
- Risks: Minimal; API stability concern only.
- Study notes: Pair with `hb-ot-font.cc` for full behavior.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-gasp-table.hh`
- Purpose: Defines parser/sanitizer for `gasp` (grid-fitting/scan-conversion behavior by PPEM ranges).
- Important symbols/configuration: `HB_OT_TAG_gasp`, `GaspRange`, `gasp::get_gasp_range`.
- Dependencies: OT scalar/type headers.
- Integration role: Exposes table structure for consumers that consult rasterization hints.
- Risks: Simple structure; primary risk is trusting caller interpretation of `rangeGaspBehavior`.
- Study notes: Lightweight table model, mostly data access.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-glyf-table.hh`
- Purpose: Wrapper header that re-exports `OT/glyf/glyf.hh` under conventional include path.
- Important symbols/configuration: none beyond include guard.
- Dependencies: `OT/glyf/glyf.hh`.
- Integration role: Compatibility/organization shim for glyf implementation.
- Risks: None beyond include-path coupling.
- Study notes: Actual logic is in the included `OT/glyf/glyf.hh`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-hdmx-table.hh`
- Purpose: Implements `hdmx` table structures plus sanitize/serialize/subset logic for per-PPEM horizontal device metrics.
- Important symbols/configuration: `DeviceRecord`, `hdmx::serialize`, `hdmx::subset`, `sizeDeviceRecord` alignment logic.
- Dependencies: OT base types and subset plan data (`new_to_old_gid_list`).
- Integration role: Preserves/rewrites bitmap-device metrics during subsetting workflows.
- Risks: Record size math and alignment are sensitive; assumes glyph-count derivation from record size.
- Study notes: Review subset path transforming widths through new→old gid mapping.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-head-table.hh`
- Purpose: Models `head` table with sanitize, subset copy/update, and convenience style/upem helpers.
- Important symbols/configuration: `head::get_upem`, `head::subset`, style flag enum (`BOLD`, `ITALIC`, etc.), `indexToLocFormat`.
- Dependencies: OT base types and subset plan bounds info.
- Integration role: Fundamental font header used by metrics/scaling and subset metadata rewriting.
- Risks: Bounding-box updates during variable subset rely on precomputed plan values; bad `head` can destabilize many consumers.
- Study notes: `sanitize()` enforces magic number/version; `get_upem()` includes fallback guard.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-hhea-table.hh`
- Purpose: Declares shared horizontal/vertical header template `_hea` and concrete `hhea`/`vhea`.
- Important symbols/configuration: metric fields (`ascender`, `descender`, `numberOfLongMetrics`), table tags `hhea`/`vhea`.
- Dependencies: OT base types.
- Integration role: Header metadata source for `hmtx/vmtx` parsing and font extents behavior.
- Risks: If `numberOfLongMetrics` is inconsistent with metric table size, downstream code must clamp safely.
- Study notes: Simple validated structure; heavy use occurs in `hmtx/vmtx` accelerator init.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-hmtx-table.hh`
- Purpose: Implements horizontal/vertical metrics table logic, including accelerators, variation-aware advance retrieval, and subsetting serialization.
- Important symbols/configuration: template `hmtxvmtx<T,H,V>`, `LongMetric`, `accelerator_t`, `hmtx`/`vmtx` specializations, variation tags `HVAR`/`VVAR`.
- Dependencies: `maxp`, `hhea/vhea`, `OS/2`, `HVAR/VVAR/MVAR`, subset planning and serializer utilities.
- Integration role: Primary advance/side-bearing backend used by `hb-ot-font.cc`; also rewrites metrics tables + header fields during subset.
- Risks: Multiple count domains (`num_long_metrics`, `num_bearings`, `num_advances`, `num_glyphs`) must remain consistent; variable-font adjustment paths are complex.
- Study notes: Start with accelerator constructor clamping logic, then compare non-var vs var advance paths and subset header update logic.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-kern-table.hh`
- Purpose: Unified parser/dispatcher for OpenType/AAT `kern` subtables, with apply-time acceleration and kerning lookup support.
- Important symbols/configuration: `KernSubTableFormat3`; generic `KernSubTable`; OT vs AAT headers (`KernOTSubTableHeader`, `KernAATSubTableHeader`); top-level `kern` union+dispatcher; `kern::accelerator_t`.
- Dependencies: AAT common/`kerx` machinery (`hb-aat-layout-common.hh`, `hb-aat-layout-kerx-table.hh`), sanitize/apply contexts.
- Integration role: Kerning source for shaping engine (especially legacy `kern`, including state-machine cases through shared AAT machinery).
- Risks: Format dispatch and coverage flag semantics differ between OT and AAT; unsupported/obsolete subtable combinations can be tricky.
- Study notes: Trace `kern::dispatch()` and `apply()` pathways; note that direct `get_h_kerning()` only meaningfully supports subset of formats.

