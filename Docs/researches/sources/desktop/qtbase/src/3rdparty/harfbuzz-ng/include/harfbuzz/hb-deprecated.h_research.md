# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/include/harfbuzz/hb-deprecated.h

Source group: `group-013958-0d18d9659a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `hb-blob.h`
- **Purpose**: Public include shim; forwards to `../../src/hb-blob.h`.
- **Important symbols/config**: `hb_blob_t`, blob lifecycle/data APIs like `hb_blob_create`, `hb_blob_destroy`, `hb_blob_get_data`.
- **Dependencies**: Relative path to vendored `src` tree; relies on HarfBuzz base types/macros from `hb-common.h`.
- **Integration role**: Keeps consumer include path stable at `include/harfbuzz/*` while actual API lives in `src/*`.
- **Risks**: Breaks if include-tree layout changes; wrapper itself has no guards/comments beyond forwarded file behavior.
- **Study notes**: Real API contract is entirely in `src/hb-blob.h`.

## `hb-buffer.h`
- **Purpose**: Shim to `../../src/hb-buffer.h`.
- **Important symbols/config**: `hb_buffer_t`, `hb_glyph_info_t`, `hb_glyph_position_t`, `hb_segment_properties_t`, cluster/replacement macros.
- **Dependencies**: Core HarfBuzz types from `hb-common.h`; shaping pipeline types.
- **Integration role**: Entry point for text/glyph buffer handling in shaping clients.
- **Risks**: Same path-coupling risk; wrapper hides no compatibility logic.
- **Study notes**: Inspect `src/hb-buffer.h` for buffer flags, serialization, and cluster-level semantics.

## `hb-common.h`
- **Purpose**: Shim to `../../src/hb-common.h`.
- **Important symbols/config**: `HB_EXTERN`, `HB_DEPRECATED*`, `hb_bool_t`, `hb_codepoint_t`, `HB_TAG`, direction/language/script APIs.
- **Dependencies**: Standard integer types/compiler attributes.
- **Integration role**: Foundational ABI/API macros and scalar types used by almost all HarfBuzz headers.
- **Risks**: Macro-level ABI differences if upstream/downstream headers diverge.
- **Study notes**: Treat this as the base contract for all other forwarded headers.

## `hb-deprecated.h`
- **Purpose**: Shim to `../../src/hb-deprecated.h`.
- **Important symbols/config**: Deprecated aliases/macros and legacy callbacks/functions.
- **Dependencies**: Pulls from multiple modern HarfBuzz domains (font/unicode/layout).
- **Integration role**: Backward-compatibility surface for older call sites.
- **Risks**: Easy to accidentally retain deprecated API usage in new code.
- **Study notes**: Use only for compatibility audits; prefer non-deprecated replacements in current headers.

## `hb-face.h`
- **Purpose**: Shim to `../../src/hb-face.h`.
- **Important symbols/config**: `hb_face_t`, `hb_reference_table_func_t`, face creation/reference APIs (`hb_face_create*`).
- **Dependencies**: `hb_blob_t`, tag types, table-loader callbacks.
- **Integration role**: Font-face/table access layer feeding shaping/layout.
- **Risks**: Callback-based table access can be misused if blob lifetimes are mishandled.
- **Study notes**: Check ownership/lifetime docs in `src/hb-face.h`.

## `hb-font.h`
- **Purpose**: Shim to `../../src/hb-font.h`.
- **Important symbols/config**: `hb_font_funcs_t`, `hb_font_extents_t`, glyph metric/callback function types.
- **Dependencies**: Face/object model and HarfBuzz scalar types.
- **Integration role**: Font metrics and glyph mapping abstraction consumed by shaping.
- **Risks**: Callback contract mistakes can produce subtle shaping/metric bugs.
- **Study notes**: Review function-pointer API carefully before custom font backend integration.

## `hb-ot-font.h`
- **Purpose**: Shim to `../../src/hb-ot-font.h`.
- **Important symbols/config**: `hb_ot_font_set_funcs`.
- **Dependencies**: Core font object APIs.
- **Integration role**: Bridges generic `hb_font_t` with OpenType-specific font funcs.
- **Risks**: Misordered setup can leave fonts with wrong func tables.
- **Study notes**: Pair with `hb-font.h` init flow.

## `hb-ot-layout.h`
- **Purpose**: Shim to `../../src/hb-ot-layout.h`.
- **Important symbols/config**: OT table tags (`HB_OT_TAG_GSUB/GPOS/...`), script/language tag helpers, layout query APIs.
- **Dependencies**: OT tag macros (`HB_TAG`), face/font/layout types.
- **Integration role**: OpenType GSUB/GPOS/GDEF/etc. inspection/query surface.
- **Risks**: Tag/index constants (`NO_*_INDEX`) must be handled exactly to avoid bad feature selection.
- **Study notes**: Good anchor for understanding OT feature/script/language resolution.

## `hb-ot-math.h`
- **Purpose**: Shim to `../../src/hb-ot-math.h`.
- **Important symbols/config**: `HB_OT_TAG_MATH`, math glyph variant/part structs, `hb_ot_math_*` APIs.
- **Dependencies**: OT tables + font/face APIs.
- **Integration role**: Specialized OpenType MATH access used in math layout.
- **Risks**: Easy to call on fonts without MATH table unless checked (`hb_ot_math_has_data`).
- **Study notes**: Read alongside MATH table semantics for constants/assembly behavior.

## `hb-ot-shape.h`
- **Purpose**: Shim to `../../src/hb-ot-shape.h`.
- **Important symbols/config**: `hb_ot_shape_glyphs_closure`, shape-plan lookup collectors, `HB_OT_SHAPE_BUFFER_FORMAT_SERIAL`.
- **Dependencies**: Shape plans, sets, OT features.
- **Integration role**: OT-specific shaping support utilities around the general shaping pipeline.
- **Risks**: Feature lookup collection can be misinterpreted if script/lang/features differ from runtime shaping.
- **Study notes**: Useful for tooling/introspection more than basic shaping calls.

## `hb-ot-tag.h`
- **Purpose**: Intended shim to `../../src/hb-ot-tag.h`.
- **Important symbols/config**: None visible here; only forwarding include.
- **Dependencies**: Declared dependency appears missing in this vendored tree.
- **Integration role**: Supposed OT tag API exposure from `include/harfbuzz`.
- **Risks**: **High**: `src/hb-ot-tag.h` is absent in this snapshot, so direct include of this wrapper likely fails.
- **Study notes**: Verify whether this header is stale, generated in another step, or should forward elsewhere.

## `hb-ot-var.h`
- **Purpose**: Shim to `../../src/hb-ot-var.h`.
- **Important symbols/config**: Variation axis tags (`wght`, `wdth`, `opsz`, etc.), `hb_ot_var_axis_info_t`, normalize/query APIs.
- **Dependencies**: OT variation tables + face/font types.
- **Integration role**: Variable-font axis metadata and coordinate normalization API.
- **Risks**: Confusing design coords vs normalized coords can cause incorrect instance behavior.
- **Study notes**: Track named-instance and axis-count contracts closely.

## `hb-ot.h`
- **Purpose**: Shim to `../../src/hb-ot.h` (aggregate OT include).
- **Important symbols/config**: Includes OT subheaders (`hb-ot-color.h`, `hb-ot-layout.h`, `hb-ot-shape.h`, `hb-ot-var.h`, etc.).
- **Dependencies**: Depends on `hb.h` and multiple OT module headers.
- **Integration role**: Convenience top-level include for OpenType-specific HarfBuzz APIs.
- **Risks**: Aggregator can increase compile coupling; missing subheader propagates broadly.
- **Study notes**: Use for broad OT consumers; use granular headers for tighter dependencies.

## `hb-set.h`
- **Purpose**: Shim to `../../src/hb-set.h`.
- **Important symbols/config**: `hb_set_t`, `HB_SET_VALUE_INVALID`, set operations (`hb_set_add`, `hb_set_has`, etc.).
- **Dependencies**: Common scalar/codepoint types.
- **Integration role**: Generic set container used by shaping/layout query APIs.
- **Risks**: Inverted-set semantics need careful handling.
- **Study notes**: Review iterator/add-range APIs in target header for performance-sensitive usage.

## `hb-shape-plan.h`
- **Purpose**: Shim to `../../src/hb-shape-plan.h`.
- **Important symbols/config**: `hb_shape_plan_t`, create/cached-create/execute APIs.
- **Dependencies**: Face/font/buffer/features plus shaper selection.
- **Integration role**: Reusable compiled shaping plan to amortize shaping setup costs.
- **Risks**: Cache key mismatches (script/lang/features/coords) can produce wrong plan reuse.
- **Study notes**: Study `create` vs `create_cached*` behavior.

## `hb-shape.h`
- **Purpose**: Shim to `../../src/hb-shape.h`.
- **Important symbols/config**: `hb_shape`, `hb_shape_full`, `hb_shape_justify`, `hb_shape_list_shapers`.
- **Dependencies**: Core font/buffer/feature types.
- **Integration role**: Primary public shaping entry points.
- **Risks**: Incorrect buffer segment properties can silently degrade shaping output.
- **Study notes**: Pair with `hb-buffer.h` and `hb-shape-plan.h` for full pipeline understanding.

## `hb-unicode.h`
- **Purpose**: Shim to `../../src/hb-unicode.h`.
- **Important symbols/config**: `hb_unicode_funcs_t`, Unicode callback typedefs, `HB_UNICODE_MAX`.
- **Dependencies**: Common types and script/category enums.
- **Integration role**: Unicode property/normalization hooks used by shaping logic.
- **Risks**: Custom unicode funcs must satisfy composition/decomposition contracts.
- **Study notes**: Validate fallback/default func behavior before overriding callbacks.

## `hb-version.h`
- **Purpose**: Shim to `../../src/hb-version.h`.
- **Important symbols/config**: `HB_VERSION_MAJOR/MINOR/MICRO` (`14.2.0` in this tree), `HB_VERSION_ATLEAST`, runtime version APIs.
- **Dependencies**: None beyond base macros/types.
- **Integration role**: Compile-time/runtime version gating.
- **Risks**: Compile-time macro checks may not match runtime linked library in mixed environments.
- **Study notes**: Use both macro and runtime checks when ABI compatibility matters.

## `hb.h`
- **Purpose**: Shim to `../../src/hb.h` (core aggregate include).
- **Important symbols/config**: Pulls major core headers (`hb-blob`, `hb-buffer`, `hb-face`, `hb-font`, `hb-shape`, etc.).
- **Dependencies**: Entire core HarfBuzz public API surface.
- **Integration role**: Canonical one-stop include for non-OT-specific HarfBuzz usage.
- **Risks**: Broad include expands compile dependency surface; missing forwarded dependency affects many consumers.
- **Study notes**: For source research, start here for module map, then drill into specific forwarded headers.

