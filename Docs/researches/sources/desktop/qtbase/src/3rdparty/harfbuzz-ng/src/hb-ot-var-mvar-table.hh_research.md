# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-mvar-table.hh

Source group: `group-013974-0e035c153b4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-common.hh`
- **Purpose:** Core OpenType-variation machinery shared by `gvar`, `cvar`, `HVAR/VVAR`, and `MVAR` paths: tuple header parsing, scalar computation, tuple decompile/recompile, instancing, and varstore optimization helpers.
- **Important symbols/configuration:** `TupleVariationHeader`, `tuple_delta_t`, `TupleVariationData<OffType>`, nested `tuple_variations_t`, `item_variations_t`, `optimize_scratch_t`; tuple flags (`EmbeddedPeakTuple`, `IntermediateRegion`, `PrivatePointNumbers`), shared-point/shared-tuple handling, IUP delta optimization hooks.
- **Dependencies:** `hb-ot-layout-common.hh`, `hb-alloc-pool.hh`, `hb-priority-queue.hh`, `hb-subset-instancer-iup.hh`; internal vector/hashmap/serialize/sanitize abstractions.
- **Integration role:** This is the central conversion layer between serialized variation table bytes and normalized in-memory tuple models, then back to compact serialized form during subsetting/instancing.
- **Risks / study notes:** Very hot/performance-sensitive code (`calculate_scalar`, tuple-size path); many pointer/offset checks and conditionals where malformed input or map mismatches can silently drop tuples; deterministic ordering is manually enforced in multiple places (sorting axis tags / rows / regions) to keep reproducible subset output.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-cvar-table.hh`
- **Purpose:** Implements `cvar` (CVT variation) table sanitize, decompile, instantiation, recompilation, and direct CVT delta application.
- **Important symbols/configuration:** `cvar::decompile_tuple_variations`, `calculate_cvt_deltas`, `subset`, `add_cvt_and_apply_deltas`; `version.major == 1` gate.
- **Dependencies:** `hb-ot-var-common.hh`, `hb-ot-var-fvar-table.hh`; reads `cvt ` table blob and uses `TupleVariationData<>`.
- **Integration role:** In subset/instancing pipelines, either emits a rebuilt `cvar` or applies deltas directly into `cvt` data.
- **Risks / study notes:** Uses empty shared tuples for `cvar`; malformed tuple data can cause early false; CVT item count is inferred from blob length / `FWORD` size, so table-size correctness is critical.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-fvar-table.hh`
- **Purpose:** Implements `fvar` axis/instance model access, normalization support, and subsetting of axes and named instances.
- **Important symbols/configuration:** `AxisRecord`, `InstanceRecord`, `fvar`; axis flags (`AXIS_FLAG_HIDDEN`), `normalize_axis_value`, `get_axis_infos`, `find_axis_info`, `collect_name_ids`, `subset`.
- **Dependencies:** `hb-open-type.hh`; consumed by public OT-var API and subset plan machinery.
- **Integration role:** Source of authoritative axis metadata/ranges for normalization, axis pinning, instance filtering, name ID retention, and downstream table instancing.
- **Risks / study notes:** Subset logic must keep axis/index remapping coherent; `instanceSize`/`axisSize` assumptions are enforced and can reject non-conformant fonts; pinned-axis filtering impacts both instance retention and serialized coordinate layout.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-gvar-table.hh`
- **Purpose:** Implements `gvar`/`GVAR` glyph variation table parsing, subsetting, full instancing, tuple sharing optimization, and runtime delta application accelerator.
- **Important symbols/configuration:** `glyph_variations_t<OffsetType>`, `gvar_GVAR<GidOffsetType, TableTag>`, `accelerator_t::apply_deltas_to_points`, shared tuple compilation/index map, short vs long glyph-var offsets.
- **Dependencies:** `hb-decycler.hh`, `hb-open-type.hh`, `hb-ot-var-common.hh`; contour point structures, subset plan maps, scalar cache.
- **Integration role:** Primary glyph-outline variation backend for both runtime shaping (delta application) and subset emission (either passthrough or instantiated/reoptimized).
- **Risks / study notes:** Complex inferred-delta and private/shared-point paths; offset-format switching and padding rules are spec-sensitive; accelerated path has multiple fast branches that are correctness-sensitive under malformed data and phantom-point-only flow.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-hvar-table.hh`
- **Purpose:** Implements `HVAR`/`VVAR` metric-variation subsetting and runtime metric delta retrieval, including index-map remapping and varstore pruning/instancing.
- **Important symbols/configuration:** `index_map_subset_plan_t`, `hvarvvar_subset_plan_t`, `HVARVVAR::_subset<T>`, `remap_after_instantiation`; index-map slots for adv/lsb/rsb/vorg.
- **Dependencies:** `hb-ot-layout-common.hh`, `hb-ot-var-common.hh`; `DeltaSetIndexMap`, `ItemVariationStore`, subset plan glyph maps/flags.
- **Integration role:** Bridges glyph-ID remapping and item-varstore remapping so metric deltas remain valid after subsetting or axis instancing.
- **Risks / study notes:** Bit-width recomputation for outer/inner indices is easy to break; special handling when `advMap` missing (identity-like fallback) is subtle; post-instantiation varidx remap must stay in sync with optimized varstore encoding.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-mvar-table.hh`
- **Purpose:** Implements `MVAR` table sanitize/subset and lookup of font-global metric deltas by tag.
- **Important symbols/configuration:** `VariationValueRecord` (`valueTag`, `varIdx`), `MVAR::subset`, `MVAR::get_var`, `HB_ADD_MVAR_VAR` macro.
- **Dependencies:** `hb-ot-var-common.hh`; `ItemVariationStore`, `item_variations_t`.
- **Integration role:** Applies or remaps variation indices for global metrics during subsetting and enables per-tag metric adjustments at runtime.
- **Risks / study notes:** `valuesZ` binary-search relies on sorted tags and correct `valueRecordSize`; remapping missing varidx to `HB_OT_LAYOUT_NO_VARIATIONS_INDEX` can suppress variation if map generation is incomplete.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-varc-table.hh`
- **Purpose:** Thin include wrapper exposing VARC support from `OT/Var/VARC/VARC.hh`.
- **Important symbols/configuration:** Header guard + include only.
- **Dependencies:** Externalized internal VARC implementation file.
- **Integration role:** Keeps var-table include surface consistent with other `hb-ot-var-*` headers.
- **Risks / study notes:** No local logic; behavior entirely delegated to included VARC module.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var.cc`
- **Purpose:** Public C API implementation for OpenType variation querying/normalization.
- **Important symbols/configuration:** `hb_ot_var_*` API functions for axis enumeration/query, named instances, coordinate normalization; deprecated wrappers retained behind `HB_DISABLE_DEPRECATED`.
- **Dependencies:** `hb-ot-var.h`, internal `fvar`/`avar` table accessors.
- **Integration role:** Stable ABI layer mapping C API calls to internal OT table objects.
- **Risks / study notes:** Normalization writes `coords` then avar-maps and rounds to 2.14; callers must pass axis-count-consistent buffers or behavior is undefined (noted in docs).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var.h`
- **Purpose:** Public header for OT variable-font APIs and axis metadata types.
- **Important symbols/configuration:** Registered axis tag macros, `hb_ot_var_axis_info_t`, axis flag enum, APIs for axis/instance queries and normalization.
- **Dependencies:** `hb.h`; intended inclusion through `hb-ot.h`.
- **Integration role:** C-facing contract for variable-font operations used by consumers and bindings.
- **Risks / study notes:** API shape depends on correct include discipline (`HB_OT_H_IN` guard); deprecated/new APIs coexist and require migration awareness.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-vorg-table.hh`
- **Purpose:** Implements `VORG` vertical-origin table access, sanitize, and subset.
- **Important symbols/configuration:** `VertOriginMetric`, `VORG::get_y_origin`, sorted metric lookup (`bfind`), `subset` remapping old->new gids.
- **Dependencies:** `hb-open-type.hh`, subset plan glyph mapping helpers.
- **Integration role:** Supplies vertical origin metrics and preserves/remaps them in subset fonts.
- **Risks / study notes:** Relies on sorted array invariant; missing glyph entries fall back to `defaultVertOriginY`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot.h`
- **Purpose:** Umbrella public OT header aggregating all OT modules.
- **Important symbols/configuration:** Includes `hb-ot-var.h` plus color/layout/name/math/etc modules.
- **Dependencies:** `hb.h` and all included OT headers.
- **Integration role:** Single include point for OpenType APIs.
- **Risks / study notes:** Minimal logic; include ordering/guard correctness is the key concern.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-outline.cc`
- **Purpose:** Implements `hb_outline_t` geometry operations and recording/replay pen functions.
- **Important symbols/configuration:** `replay`, `translate`, `slant`, `control_area`, `embolden` (FreeType-derived algorithm), lazy static recording `hb_draw_funcs_t`.
- **Dependencies:** `hb-outline.hh`, `hb-machinery.hh`, draw callback API.
- **Integration role:** Internal outline container used for geometry transforms and for recording draw-path sequences.
- **Risks / study notes:** `embolden` is numerically sensitive around degenerate segments and orientation; correctness depends on contour indexing and point-type sequence integrity.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-outline.hh`
- **Purpose:** Declares internal outline point/vector/container types and operations.
- **Important symbols/configuration:** `hb_outline_point_t` (`MOVE_TO/LINE_TO/QUADRATIC_TO/CUBIC_TO`), `hb_outline_vector_t::normalize_len`, `hb_outline_t` methods and vectors.
- **Dependencies:** `hb.hh`, `hb-draw.hh`.
- **Integration role:** Shared data model for outline recording/replay and geometric edits.
- **Risks / study notes:** No serialization/sanitize guards here; callers must maintain valid contour boundaries and path command ordering.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint-bounded.cc`
- **Purpose:** Implements paint callback set that computes COLRv1 boundedness state (bounded/unbounded) rather than geometry.
- **Important symbols/configuration:** Callback implementations for clip/group/paint/image/gradient/color; lazy singleton `hb_paint_bounded_get_funcs`.
- **Dependencies:** `hb-paint-bounded.hh`, `hb-machinery.hh`, paint callback API.
- **Integration role:** Provides a reusable evaluator for “is this paint graph bounded?” per COLRv1 compositing rules.
- **Risks / study notes:** Correctness depends on matching push/pop nesting and composite-mode semantics in context logic.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint-bounded.hh`
- **Purpose:** Boundedness state machine context used by paint-bounded callbacks.
- **Important symbols/configuration:** `hb_paint_bounded_context_t` with `clips` count, `groups` stack, `bounded` flag; `push/pop_group` mode switch implementing COLRv1 composite behavior.
- **Dependencies:** `hb.hh`, `hb-paint.h`, `hb-geometry.hh`.
- **Integration role:** Encapsulates boundedness transitions during paint traversal.
- **Risks / study notes:** Uses clip count (not clip geometry), so it tracks boundedness conservatively by clip presence; underflow-safe `pop_clip` is guarded.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint-extents.cc`
- **Purpose:** Implements paint callback set that computes transformed/clip-aware extents for COLRv1 paint graphs.
- **Important symbols/configuration:** Transform/clip/group callbacks, image extents handling, lazy singleton `hb_paint_extents_get_funcs`.
- **Dependencies:** `hb-paint-extents.hh`, `hb-draw.hh`, `hb-machinery.hh`.
- **Integration role:** Runtime extents extraction backend used when clients need geometric bounds from paint operations.
- **Risks / study notes:** SVG images without extents return false in image callback path; accurate results depend on proper push/pop ordering and transform multiplication order.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint-extents.hh`
- **Purpose:** Extents accumulation context for paint-extents traversal.
- **Important symbols/configuration:** `hb_paint_extents_context_t` stacks (`transforms`, `clips`, `groups`), methods for transform composition, clip intersection, group compositing unions/intersections, `get_extents`.
- **Dependencies:** `hb.hh`, `hb-paint.h`, `hb-geometry.hh`.
- **Integration role:** Implements the stateful geometry algebra behind extents callbacks.
- **Risks / study notes:** Bounds status transitions (`EMPTY/UNBOUNDED`) are mode-dependent; logic must stay aligned with COLRv1 blend-mode semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-paint.cc`
- **Purpose:** Core paint API implementation: callback registration/lifecycle, immutable function objects, and public paint operation dispatch helpers; also gradient utility helpers.
- **Important symbols/configuration:** `hb_paint_funcs_t` create/destroy/ref/setters, nil defaults, immutability, user-data API; operation wrappers (`hb_paint_*`); helpers `hb_paint_reduce_linear_anchors`, `hb_paint_normalize_color_line`, `hb_paint_sweep_gradient_tiles`.
- **Dependencies:** `hb-paint.hh`, common object/memory helpers.
- **Integration role:** Central abstraction layer that all paint backends (rendering, bounds, boundedness, extraction) plug into.
- **Risks / study notes:** Callback setter lifecycle must avoid leaks/double-destroy (handled via preamble/middle helpers); sweep-tiling logic has many geometric edge cases (direction reversal, degenerate spans, extend modes).

