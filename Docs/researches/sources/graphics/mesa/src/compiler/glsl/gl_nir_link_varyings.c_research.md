# Research: sources/graphics/mesa/src/compiler/glsl/gl_nir_link_varyings.c

Source group: `group-020841-721e571351bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_varyings.c`

**Purpose**
- Central GLSL/NIR varying linker for Mesa: validates cross-stage IO compatibility, assigns IO locations (explicit + automatic), handles packing/unpacking, and builds transform feedback (XFB) linkage metadata.
- Covers both classic vertex pipeline (VS/TCS/TES/GS/FS) and mesh pipeline (MS/FS, SSO cases).

**Important symbols / configuration**
- Validation core:
  - `cross_validate_types_and_qualifiers()`, `gl_nir_cross_validate_outputs_to_inputs()`
  - `gl_nir_validate_first_and_last_interface_explicit_locations()`
  - `check_location_aliasing()` for explicit-location/component alias rules.
- Location assignment:
  - `assign_attribute_or_color_locations()` (VS inputs / FS outputs)
  - `assign_initial_varying_locations()` then `assign_final_varying_locations()`
  - `varying_matches_*` family (`struct varying_matches`, `struct match`) drives packing-class sort and final slot placement.
- XFB pipeline:
  - `process_xfb_layout_qualifiers()`, `parse_xfb_decls()`, `xfb_decl_*`
  - `tfeedback_candidate_generator()` + `store_tfeedback_info()`
- Limits / post-link checks:
  - `check_against_input_limit()`, `check_against_output_limit()`
  - `gl_nir_lower_optimize_varyings()` and packed-varying lowering integration.
- Driver/spec knobs used throughout:
  - `gl_constants` flags (`DisableVaryingPacking`, `DisableTransformFeedbackPacking`, `PreferPOTAlignedVaryings`, component limits)
  - extension gates (`ARB_enhanced_layouts`, `EXT_transform_feedback`, `ARB_transform_feedback3`)
  - GLSL version / ES checks for spec-conditional behavior.

**Dependencies**
- NIR core/manipulation: variable iteration, deref fixups, lowering passes, instruction passes.
- Mesa linker infrastructure: `linker_error/warning`, shader program structs, symbol/hash tables, GL enum/type utilities.
- Utility infra: bitsets/bit math, ralloc, sorting, hash maps.

**Integration role**
- Invoked by `gl_nir_link_varyings()` during program link.
- Produces stable IO locations, marks/removes unused vars, and assigns `nir->xfb_info` on last pre-FS stage.
- Bridges frontend semantics (GLSL declarations + API bindings) to backend-friendly NIR IO layout and packed varyings.

**Risks / fragile areas**
- High branching complexity by stage/version/extension; regressions likely in rare combinations (SSO + explicit locations + XFB + tess/mesh).
- Packing disable/enable exceptions (`is_varying_packing_safe`) are subtle; easy to desync producer/consumer interfaces.
- Alias checks depend on component/type/interpolation qualification details; small changes can break conformance.
- XFB handling mutates/creates varyings (`gl_nir_lower_xfb_varying`) and later remaps pointers after optimization; pointer/lifetime assumptions are delicate.

**Study notes**
- Read flow in order: `gl_nir_link_varyings()` -> `link_*_pipeline_varyings()` -> `link_varyings()` -> initial assignment -> NIR opts -> final assignment -> XFB store -> optimize/limit checks.
- Mentally separate three concerns: interface validation, location packing, XFB declaration resolution.
- Pay special attention to explicit-location paths versus name-based matching; behavior diverges intentionally.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_varyings.h`

**Purpose**
- Public/internal header for varying-link and XFB-link data contracts used by GLSL NIR linker implementation.

**Important symbols / configuration**
- `struct tfeedback_candidate`: flattened candidate view of capture-eligible varyings, plus offsets and temporary location tracking for post-opt remap.
- `enum lowered_builtin_array_var`: special handling markers for lowered builtins (`gl_ClipDistance`, `gl_CullDistance`).
- `struct xfb_decl`: parsed transform-feedback declaration state (name parsing, array subscripting, resolved candidate, location/type/stream/buffer/offset metadata).
- Inline helper: `xfb_decl_is_varying()`.
- Declares cross-file APIs:
  - `resize_tes_inputs()`, `set_geom_shader_input_array_size()`
  - `gl_assign_attribute_or_color_locations()`
  - `gl_nir_validate_first_and_last_interface_explicit_locations()`
  - `gl_nir_cross_validate_outputs_to_inputs()`.

**Dependencies**
- GL/NIR core types and bitset headers (`glheader.h`, `prog_parameter.h`, `nir_defines.h`, `bitset.h`).

**Integration role**
- Defines shared structs used by `gl_nir_link_varyings.c` and XFB conversion/link logic.
- Provides the interface boundary for other linker units to call varying-validation/location assignment helpers.

**Risks / fragile areas**
- Struct fields (especially offsets/location fields) are tightly coupled to implementation assumptions; reordering/semantic drift can silently break linker behavior.
- `initial_location` tracking in `tfeedback_candidate` is critical for post-optimization rebind logic.

**Study notes**
- Treat this header as the schema for the linker’s XFB pipeline; pair each field with where it is set/consumed in `.c` for correctness review.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_xfb.c`

**Purpose**
- NIR-side transform feedback linker bridge:
  - Build legacy GL `LinkedTransformFeedback` structures from NIR XFB metadata (notably SPIR-V path).
  - Convert GL linked XFB metadata back into `nir_xfb_info` (`gl_to_nir_xfb_info`).

**Important symbols / configuration**
- `gl_nir_link_assign_xfb_resources()`:
  - Reads last pre-FS stage NIR XFB info via `nir_gather_xfb_info_with_varyings`.
  - Rebuilds `prog->TransformFeedback` names/strides and `gl_transform_feedback_info`.
  - Handles ARB_gl_spirv nuance: varying names may be absent; implementation stores `NULL` names.
- `gl_to_nir_xfb_info()`:
  - Converts `gl_transform_feedback_info` outputs/buffers into compact `nir_xfb_info`.
  - Computes component masks and written buffer/stream bitfields.

**Dependencies**
- NIR XFB APIs (`nir_xfb_info.h`, gather helpers), Mesa shader/linker structs, math/bitfield utilities.

**Integration role**
- Serves as compatibility/translation layer between Mesa GL linker state and NIR-native XFB representation.
- Used after varying link to keep both representations synchronized for downstream compilation and API queries.

**Risks / fragile areas**
- Buffer stride and offset unit conversions (bytes vs dwords) are easy to mis-handle; code mixes `/4` and `*4` conversions.
- Name-less SPIR-V varyings intentionally supported; external code must tolerate null names.
- Active-buffer bitmask assumes `MaxTransformFeedbackBuffers <= 32`.

**Study notes**
- Verify all unit conversions when debugging XFB mismatches.
- For SPIR-V cases, expect functional capture without stable reflection names; this is intentional per comments/spec handling.

