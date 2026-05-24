# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-plan-member-list.hh

Source group: `group-013977-91177cb2aa0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff2.cc`
- **Purpose:** Implements CFF2 subsetting, optional desubroutinization, variation pinning behavior, and CFF2→CFF1 downgrade path for instanced variable fonts.
- **Key symbols/config:** `cff2_subset_plan`, `cff2_cs_opset_flatten_t`, `cff2_subr_subsetter_t`, `cff2_private_dict_op_serializer_t`, `serialize_cff2_to_cff1`, `HB_SUBSET_FLAGS_DOWNGRADE_CFF2`, `HB_SUBSET_FLAGS_NO_HINTING`, `HB_SUBSET_FLAGS_DESUBROUTINIZE`.
- **Dependencies:** CFF/CFF2 OT table types, charstring interpreters, subset plan/serializer infra, width optimizer + command specializer (`hb-cff-width-optimizer.hh`, `hb-cff-specializer.hh`).
- **Integration role:** Called from `OT::cff2::accelerator_subset_t::subset()`; may emit CFF table instead of CFF2 table when pinned + downgrade flag is set.
- **Risks:** Complex stack/charstring logic (blend flattening, hint dropping, subr calls) has many silent failure paths; conversion writes synthetic FDSelect/Charset and assumes CID-keyed CFF1 layout correctness.
- **Study notes:** Focus on `create()` path in `cff2_subset_plan` (decision tree), then `serialize_cff2_to_cff1()` ordering/links, then private dict blend instancing behavior when `pinned=true`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-input.cc`
- **Purpose:** Public-facing construction and mutation of `hb_subset_input_t` (defaults, flags, sets, variation-axis settings, preprocess helper).
- **Key symbols/config:** `hb_subset_input_keep_everything`, default drop/no-subset/layout-feature tables, axis pin/range APIs, `hb_subset_axis_range_from_string`, `hb_subset_preprocess`.
- **Dependencies:** `hb_set`, variation APIs (`hb_ot_var_*`), UTF parsing (`hb_utf8_t`) for name overrides.
- **Integration role:** Produces input object consumed by plan creation (`hb_subset_plan_t`), including flags and selection sets.
- **Risks:** Default table policies are opinionated; wrong flag/set combinations can unintentionally remove shaping/hinting data. Axis parsing accepts partial/NaN semantics that callers can misuse.
- **Study notes:** Read constructor defaults first, then `keep_everything`, then axis APIs to understand instancing configuration surface.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-input.hh`
- **Purpose:** Internal structure/layout for subset input object.
- **Key symbols/config:** `hb_subset_input_t::sets_t`, `flags`, `axes_location`, `glyph_map`, experimental `name_table_overrides`, `hb_ot_name_record_ids_t`.
- **Dependencies:** core containers (`hb_set`, `hb_map`, `hb_hashmap`), `Triple` from instancer solver.
- **Integration role:** Shared state carrier between API layer and subset plan creation.
- **Risks:** Union-based storage (`sets` vs `set_ptrs`) relies on stable layout assumptions; manual destructor cleanup for experimental name overrides.
- **Study notes:** Verify how `sets_iter()`/`num_sets()` map enum order to internal set pointers.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-instancer-iup.cc`
- **Purpose:** Optimizes gvar referenced points via IUP interpolation tolerance (port of fontTools logic).
- **Key symbols/config:** `iup_delta_optimize`, `_iup_contour_optimize`, DP chain/costs, `MAX_LOOKBACK=8`, `iup_scratch_t`.
- **Dependencies:** contour points from subset plan, bit-page set (`hb_bit_page_t`), vector utilities.
- **Integration role:** Used during variable-font partial instancing to reduce stored explicit deltas.
- **Risks:** Many geometric edge cases (single point, equal deltas, wraparound contours, phantom points); tolerance handling can alter compression/accuracy tradeoff.
- **Study notes:** Trace flow: contour split → forced-set detection → DP optimization → rotation logic.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-instancer-iup.hh`
- **Purpose:** Declares IUP optimization entrypoint and scratch workspace.
- **Key symbols/config:** `iup_scratch_t`, `iup_delta_optimize(...)`.
- **Dependencies:** `hb-subset-plan.hh` for contour types.
- **Integration role:** Lightweight interface consumed by variation subsetting codepaths.
- **Risks:** Caller must reuse/reset scratch correctly and align lengths between points and deltas.
- **Study notes:** Confirm ownership/lifetime of scratch vectors for performance-sensitive loops.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-instancer-solver.cc`
- **Purpose:** Solves “rebase tent” math for variation-region remapping when axis ranges are restricted/pinned (port of fontTools solver).
- **Key symbols/config:** `renormalizeValue`, `rebase_tent`, internal `_solve`, `supportScalar`, constants `EPSILON`, `MAX_F2DOT14`.
- **Dependencies:** `Triple`, `TripleDistances`, HarfBuzz vector/hash primitives.
- **Integration role:** Core math used during normalization and var-index remapping decisions in subset planning.
- **Risks:** Numerically delicate branch logic; tiny floating-point differences can affect emitted tents/scalars and compatibility.
- **Study notes:** Read case comments in `_solve` (1/2/3/4 + negative side); they encode the intended geometric invariants.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-instancer-solver.hh`
- **Purpose:** Declares variation-axis triple data types and solver APIs.
- **Key symbols/config:** `Triple`, `TripleDistances`, `rebase_tent_result_t`, `renormalizeValue`, `rebase_tent`.
- **Dependencies:** `hb.hh`.
- **Integration role:** Shared contract between planner/instancer code.
- **Risks:** Equality/hash on raw doubles can be brittle if values are computed rather than canonicalized.
- **Study notes:** Track where `Triple{}` sentinel is interpreted as “always-enabled gain”.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-plan-layout.cc`
- **Purpose:** Builds GSUB/GPOS/GDEF-related closure and remapping data in subset plan.
- **Key symbols/config:** `_collect_layout_indices`, `_closure_glyphs_lookups_features`, `_GSUBGPOS_find_duplicate_features`, `remap_used_mark_sets`, `collect_layout_variation_indices`.
- **Dependencies:** OT layout tables (GSUB/GPOS/GDEF), var-feature substitution collectors.
- **Integration role:** Determines retained lookups/features/langsys, mark-set maps, and layout varidx maps.
- **Risks:** Duplicate-feature collapse and catch-all feature-variation handling are subtle; wrong mapping can break shaping behavior.
- **Study notes:** Follow sequence: tag filters → feature lookup closure → prune/remap → variation index collection.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-plan-member-list.hh`
- **Purpose:** Macro-driven canonical list of `hb_subset_plan_t` members.
- **Key symbols/config:** `HB_SUBSET_PLAN_MEMBER(...)` entries for glyph sets/maps, layout maps, var maps, metrics caches, contour caches, overrides.
- **Dependencies:** Included by `hb-subset-plan.hh` and constructor validation in `hb-subset-plan.cc`.
- **Integration role:** Single source of truth for plan state fields and error-check sweep.
- **Risks:** Macro list ordering/typing errors propagate widely; hard to refactor safely.
- **Study notes:** Treat as schema; cross-check which fields are planning outputs vs serialization inputs.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-plan-var.cc`
- **Purpose:** Variation-specific planning helpers: axis normalization, varidx remapping, metric updates for instancing, contour extraction.
- **Key symbols/config:** `normalize_axes_location`, `remap_variation_indices`, `update_instance_metrics_map_from_cff2`, `get_instance_glyphs_contour_points`.
- **Dependencies:** fvar/avar/gvar/hvar/vvar/cff2/base tables, solver `Triple` semantics.
- **Integration role:** Populates `plan->normalized_coords`, axis maps, varstore remaps, metrics/geometry needed by downstream table subsetters.
- **Risks:** avar2 partial-instancing unsupported (explicit fail), 2.14 rounding compatibility behavior can diverge from spec nuances.
- **Study notes:** Start with `normalize_axes_location`, then inspect how normalized coords flow into varidx remap and CFF2 metric updates.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-plan.cc`
- **Purpose:** Main subset planning pipeline (Unicode/glyph closure, mapping creation, auxiliary caches).
- **Key symbols/config:** `_populate_unicodes_to_retain`, `_populate_gids_to_retain`, `_create_old_gid_to_new_gid_map`, constructor `hb_subset_plan_t(...)`.
- **Dependencies:** cmap/glyf/CFF/layout/color/math/var helpers, accelerator cache.
- **Integration role:** Produces complete execution plan consumed by table subset stage.
- **Risks:** Many mode combinations (retain gids, custom map, no-bidi-closure, axis pinning); mapping inconsistencies can break downstream table references.
- **Study notes:** Constructor order matters; read top-to-bottom and map each phase to member fields it initializes.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-plan.hh`
- **Purpose:** Defines subset-plan object, metadata structs, helper methods, and cross-file helper declarations.
- **Key symbols/config:** `hb_subset_plan_t`, `head_maxp_info_t`, `contour_point_t`, `source_table_loader`, `add_table`, mapping query helpers.
- **Dependencies:** input/accelerator/map/set/bimap infra and many OT helper declarations.
- **Integration role:** Central internal contract for planning + execution + table-specific subsetters.
- **Risks:** Large mutable state object; invalid partial initialization is guarded only by `successful`/`check_success`.
- **Study notes:** Use together with member-list header to understand full state surface.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-serialize.cc`
- **Purpose:** Public utility to serialize/repack an object graph with overflow resolution.
- **Key symbols/config:** `hb_subset_serialize_or_fail`, call to `hb_resolve_overflows(..., 20, true)`.
- **Dependencies:** `hb-repacker`.
- **Integration role:** Standalone API used by clients/tools needing graph-based table packing.
- **Risks:** Caller must provide valid object graph; malformed links can fail or mispack.
- **Study notes:** Minimal wrapper; behavior is mostly in repacker implementation.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-serialize.h`
- **Purpose:** C API definitions for subset object-graph serialization.
- **Key symbols/config:** `hb_subset_serialize_link_t`, `hb_subset_serialize_object_t`, `hb_subset_serialize_or_fail`.
- **Dependencies:** `hb.h`.
- **Integration role:** External ABI surface for low-level table serialization/repacking.
- **Risks:** Raw pointers/indices require strict caller correctness.
- **Study notes:** Understand `real_links` vs `virtual_links` semantics before constructing graphs.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-table-cff.cc`
- **Purpose:** Dispatches CFF/CFF2/VORG table subsetting and exposes experimental raw charstring extraction APIs.
- **Key symbols/config:** `_hb_subset_table_cff`, `source_table_loader` specializations for `cff1/cff2`, `hb_subset_cff*_get_charstring*`.
- **Dependencies:** CFF table accelerators, subset-table framework.
- **Integration role:** CFF-specific branch in per-table execution pipeline.
- **Risks:** Experimental raw blob slicing relies on pointer-offset arithmetic; invalid offsets return empty blobs.
- **Study notes:** Separate the dispatch path from optional experimental introspection helpers.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-table-color.cc`
- **Purpose:** Color-table dispatch (`sbix`, `COLR`, `CPAL`, `CBLC`; `CBDT` skipped).
- **Key symbols/config:** `_hb_subset_table_color`.
- **Dependencies:** color OT table headers.
- **Integration role:** Routes color tags in main `_subset_table` flow.
- **Risks:** `CBDT` handled indirectly by `CBLC`; dependency assumptions must remain valid.
- **Study notes:** Simple switch; useful for understanding which color formats are actively subsetted.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-table-layout.cc`
- **Purpose:** Layout-table dispatch (`GDEF`, `GSUB`, `GPOS`, `BASE`, `MATH`).
- **Key symbols/config:** `_hb_subset_table_layout`.
- **Dependencies:** OT layout table subset implementations.
- **Integration role:** Entry point for layout-specific table subset calls.
- **Risks:** Compile-time `HB_NO_SUBSET_LAYOUT` fully disables these paths.
- **Study notes:** Serves as routing only; logic lives in table implementations and plan-layout helpers.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-table-other.cc`
- **Purpose:** Dispatches core non-layout/non-var/non-color tables (glyf/hmtx/cmap/name/maxp/OS2/post/etc).
- **Key symbols/config:** `_hb_subset_table_other`, skip rules for `hhea/vhea/loca`.
- **Dependencies:** corresponding OT table subsetters.
- **Integration role:** Covers most classic outline/text-metrics table subsetting.
- **Risks:** Skip assumptions (eg `loca` by glyf) couple table ordering and side effects.
- **Study notes:** Good map of “handled elsewhere” relationships.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-table-var.cc`
- **Purpose:** Dispatches variable-font tables with passthrough-vs-subset decisions based on axis input.
- **Key symbols/config:** `_hb_subset_table_var`, special handling for `fvar/avar/cvar/MVAR` when `user_axes_location` empty.
- **Dependencies:** var table subsetters.
- **Integration role:** Variation table gate in the table execution loop.
- **Risks:** Incorrect `user_axes_location` state can accidentally passthrough/drop required variation data.
- **Study notes:** Pair with `_should_drop_table` in `hb-subset.cc` to understand final var-table decisions.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-table.hh`
- **Purpose:** Generic table-subsetting template machinery (serialize/retry/repack/add-table).
- **Key symbols/config:** `_hb_subset_table_try`, `_hb_subset_estimate_table_size`, `_hb_subset_repack`, `_hb_subset_table`, `_hb_subset_table_passthrough`.
- **Dependencies:** serializer, repacker, subset context/plan.
- **Integration role:** Core executor invoked by tag dispatchers.
- **Risks:** Recursive retry on OOM depends on growth limits; wrong table `needed` semantics can silently drop/add tables.
- **Study notes:** Understand buffer sizing heuristic and overflow repack fallback, since they affect robustness/perf.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset.cc`
- **Purpose:** Top-level subset orchestration: plan creation, table iteration, drop policy, dependency scheduling, execution.
- **Key symbols/config:** `hb_subset_or_fail`, `hb_subset_plan_execute_or_fail`, `_should_drop_table`, `_dependencies_satisfied`, `_subset_table`, accelerator attach.
- **Dependencies:** plan, table dispatchers, OT table presence checks.
- **Integration role:** Main runtime pipeline from `face + input` to output `hb_face_t`.
- **Risks:** Dependency scheduler can deadlock/fail if rules are incomplete; drop policy interacts with compile-time feature macros.
- **Study notes:** Read `_should_drop_table` and pending/subsetted loop to see final table inclusion logic.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset.h`
- **Purpose:** Public C API for subsetting (input/plan lifecycle, flags, sets, axis APIs, execution APIs).
- **Key symbols/config:** `hb_subset_flags_t`, `hb_subset_sets_t`, creation/destroy and mapping accessors, experimental CFF and name-override APIs.
- **Dependencies:** `hb.h`, `hb-ot.h`.
- **Integration role:** External contract consumed by applications and bindings.
- **Risks:** Flag combinations can be invalid/conflicting (eg retain gids + custom mapping restrictions documented in implementation).
- **Study notes:** Use as authoritative feature matrix; check “Since” tags for versioned behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset.hh`
- **Purpose:** Internal subset dispatch context and glue between plan and table subset methods.
- **Key symbols/config:** `hb_subset_context_t` with `source_blob`, `plan`, `serializer`, `table_tag`; dispatch fallback to `subset`/`dispatch`.
- **Dependencies:** machinery/serialize/input/plan headers.
- **Integration role:** Context object passed into each table’s `subset` implementation.
- **Risks:** Lightweight but central; incorrect context fields propagate to all table subsetters.
- **Study notes:** Useful to understand call signatures for OT table `subset()` methods.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd.cc`
- **Purpose:** Built-in Unicode property/composition/decomposition backend using generated UCD tables.
- **Key symbols/config:** `hb_ucd_*` callbacks, Hangul algorithmic compose/decompose, compact decomposition map lookups, lazy singleton loader.
- **Dependencies:** generated `hb-ucd-table.hh`, unicode function framework.
- **Integration role:** Default Unicode engine when UCD backend enabled; feeds shaping/subsetting bidi-closure and normalization behaviors.
- **Risks:** Table encoding assumptions (`_hb_ucd_dm*`) are compact and error-prone if generation changes; composition search relies on encoded key ordering.
- **Study notes:** Distinguish algorithmic Hangul path from data-table path; both are active.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-unicode-emoji-table.hh`
- **Purpose:** Generated compressed lookup table for Emoji `Extended_Pictographic` property.
- **Key symbols/config:** `_hb_emoji_u8` packed data, `_hb_emoji_is_Extended_Pictographic`.
- **Dependencies:** generated from Unicode emoji data (header says Emoji 17.0, dated 2025-07-25).
- **Integration role:** Queried by Unicode layer for emoji-sequence shaping logic.
- **Risks:** Generated artifact; stale or mismatched generator/table version can change shaping behavior subtly.
- **Study notes:** Not hand-maintained; verify via generation scripts rather than manual edits.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-unicode.cc`
- **Purpose:** Core Unicode function object lifecycle, callback plumbing, defaults, and modified combining-class table.
- **Key symbols/config:** `hb_unicode_funcs_*` API, nil fallbacks, `hb_unicode_funcs_get_default`, `_hb_modified_combining_class`, emoji property bridge.
- **Dependencies:** optional backends (`hb_ucd`, GLib, ICU), generated emoji table when enabled.
- **Integration role:** Central Unicode abstraction used throughout shaping and indirectly by subsetting closure behavior.
- **Risks:** Backend selection at compile-time/runtime affects behavior consistency; immutable parent/override callback model can be misused by embedders.
- **Study notes:** Read default-selection logic (`HB_NO_UNICODE_FUNCS`, `HB_NO_UCD`, GLib/ICU macros) to understand deployment variability.

