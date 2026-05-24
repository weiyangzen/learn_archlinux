# Research: sources/graphics/mesa/src/intel/isl/isl_emit_depth_stencil.c

Source group: `group-021537-1aeb68508d6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/isl/isl.h`

- **Purpose**
  - Central public API for Intel Surface Layout (ISL): format taxonomy, tiling, aux compression state machine types, surface/view descriptors, and function contracts used across Intel Mesa drivers.
- **Important symbols/configuration**
  - Device/gen macros: `ISL_GFX_VER`, `ISL_GFX_VERX10`, platform predicates (`ISL_DEV_IS_*`), optional compile-time override/sanitization.
  - Core enums: `isl_format`, `isl_tiling`, `isl_aux_usage`, `isl_aux_state`, `isl_aux_op`, `isl_msaa_layout`, `isl_surf_dim`.
  - Core structs: `isl_device`, `isl_surf_init_info`, `isl_surf`, `isl_view`, `isl_format_layout`, `isl_tile_info`, state-fill info structs.
  - Capability/utility APIs: format support checks, aux transitions, DRM modifier helpers, tiling conversion/info, offset/range math, state emit entry points.
- **Dependencies**
  - Mesa/util headers (`util/macros.h`, `u_format.h`, compiler helpers), DRM UAPI (`drm_fourcc.h`), Intel device info forward declarations and gen-specific backends via function pointers in `isl_device`.
- **Integration role**
  - Defines the ABI-like contract between higher driver layers (ANV/iris/crocus/blorp) and ISL implementation files (`isl_format.c`, `isl_aux_info.c`, emitters, tiling/surface builders).
- **Risks**
  - Large enum tables and bitmask contracts are brittle; adding formats/tilings/aux modes requires synchronized updates in multiple `.c` files.
  - Many invariants are assert-only; release behavior depends on callers respecting preconditions.
  - Subtle unit systems (`px/el/sa`, row/array pitch variants) can cause silent corruption if misused.
- **Study notes**
  - Read as a map: types first, then helper inlines, then transition/surface APIs.
  - Track “format + tiling + aux_usage + state” as the core compatibility tuple.

---

## `sources/graphics/mesa/src/intel/isl/isl_aux_info.c`

- **Purpose**
  - Implements aux-surface state logic: initial-state inference, required pre-access operation, explicit op transitions, write-induced transitions, and capability predicates.
- **Important symbols/configuration**
  - Internal model: `enum write_behavior`, `struct aux_usage_info`, static `info[]` table keyed by `isl_aux_usage`.
  - Public logic functions:
    - `isl_aux_get_initial_state`
    - `isl_aux_prepare_access`
    - `isl_aux_state_transition_aux_op`
    - `isl_aux_state_transition_write`
    - `isl_aux_usage_has_fast_clears`, `isl_aux_usage_has_compression`
  - `IN_UNIT_TEST` path redefines `assert`/`UNREACHABLE` behavior to return deterministic values.
- **Dependencies**
  - `isl/isl.h` enums/contracts, `dev/intel_device_info.h` generation/platform properties.
- **Integration role**
  - Central policy engine for resolve/ambiguate/fast-clear decisions before draws, clears, blits, and layout transitions.
- **Risks**
  - Behavior is table-driven plus generation special-cases; missing a new aux mode or generation rule can introduce corruption or unnecessary resolves.
  - Some assumptions are documented as inferred from specs; mismatches with HW reality are possible.
- **Study notes**
  - Validate each transition path against `isl_aux_state` diagram in `isl.h`.
  - Pay attention to `WRITES_RESOLVE_AMBIGUATE` and Gen12+ uninitialized CCS handling.

---

## `sources/graphics/mesa/src/intel/isl/isl_drm.c`

- **Purpose**
  - Bridges ISL concepts with Linux DRM/i915 tiling and modifier ecosystem; scores/selects modifiers and computes plane counts.
- **Important symbols/configuration**
  - Tiling converters: `isl_tiling_to_i915_tiling`, `isl_tiling_from_i915_tiling`.
  - Canonical modifier table: `isl_drm_modifier_info_list` (tiling + compression/clear-color capabilities).
  - Selection helpers: `isl_drm_modifier_get_info`, `isl_drm_modifier_get_score`, `isl_drm_modifier_get_plane_count`.
  - Env override: `INTEL_MODIFIER_OVERRIDE`; debug gates (`DEBUG_NO_CCS`, `DEBUG_NO_FAST_CLEAR`, etc.).
- **Dependencies**
  - DRM UAPI headers (`drm_fourcc.h`, `i915_drm.h`), intel device capability helpers (`intel_device_info_is_*`), debug option system.
- **Integration role**
  - Used by image allocation/import/export and modifier negotiation paths (Vulkan/GBM/display interop) to decide supported/preferred memory layouts.
- **Risks**
  - Hardcoded scoring order and platform gates can become stale as new gens/modifiers appear.
  - `isl_drm_modifier_get_plane_count` asserts modifier is supported; misuse can crash debug builds.
- **Study notes**
  - Treat this file as policy, not pure mapping: debug knobs can intentionally force non-optimal paths.

---

## `sources/graphics/mesa/src/intel/isl/isl_emit_cpb.c`

- **Purpose**
  - Emits `3DSTATE_CPSIZE_CONTROL_BUFFER` command packet for coarse pixel shading control buffer (CPB) on supported gens.
- **Important symbols/configuration**
  - Gen-gated implementation (`#if GFX_VERx10 >= 125` only).
  - `isl_encode_tiling[]` maps ISL tilings (`ISL_TILING_4`, `ISL_TILING_64`, `ISL_TILING_64_XE2`) to packet enums.
  - Entry point: `isl_genX(emit_cpb_control_s)(...)`; validates usage/format/tiling and fills packet fields (dimensions, pitch, qpitch, base address, compression bits/format).
- **Dependencies**
  - Generated packet headers (`genX_pack.h`), ISL private helpers (`isl_priv.h`, `isl_genX_helpers.h`), `isl_cpb_emit_info` contract from `isl.h`.
- **Integration role**
  - Backend-specific command emission used when driver enables coarse pixel shading and binds CPB surface state.
- **Risks**
  - Strict assumptions (`R8_UINT`, non-3D, specific tilings) mean wrong caller setup leads to asserts or undefined HW programming.
  - BSpec field restrictions are partially relaxed for API practicality; could diverge from strict HW guidance in edge cases.
- **Study notes**
  - Compare with depth/stencil emitter style to understand ISL’s genX packet-fill pattern.

---

## `sources/graphics/mesa/src/intel/isl/isl_emit_depth_stencil.c`

- **Purpose**
  - Emits depth/stencil/HiZ command packets (`3DSTATE_DEPTH_BUFFER`, `3DSTATE_STENCIL_BUFFER`, `3DSTATE_HIER_DEPTH_BUFFER`, and pre-GFX20 `3DSTATE_CLEAR_PARAMS`) across many generations.
- **Important symbols/configuration**
  - Gen-conditional encoding tables:
    - `isl_encode_ds_surftype[]`
    - `isl_encode_tiling[]` (varies by gen family)
  - Main entry: `isl_genX(emit_depth_stencil_hiz_s)(...)`.
  - Handles:
    - shared vs separate stencil constraints
    - view/layer bounds checks
    - tiling/miptail/qpitch/address alignment
    - depth/stencil compression controls (`hiz_usage`, `stencil_aux_usage`)
    - HiZ write-through rules and clear value programming
- **Dependencies**
  - Gen XML pack macros, ISL helpers, aux helper predicates (`isl_aux_usage_has_*`), render compression format helper.
- **Integration role**
  - Core command emission path for depth/stencil attachments in render passes and depth operations.
- **Risks**
  - Extremely branchy gen-specific logic; regressions likely when adding new gens/modes.
  - Mixed semantics of depth/stencil formats and aux modes are easy to misprogram, especially around Gen12+/Xe2 transitions.
- **Study notes**
  - Read in passes: depth packet setup, stencil packet setup, HiZ/clear setup, final packing sequence.

---

## `sources/graphics/mesa/src/intel/isl/isl_format.c`

- **Purpose**
  - Implements format capability policy, Gallium `pipe_format` ↔ ISL format mapping, compatibility checks, and color pack/unpack conversions.
- **Important symbols/configuration**
  - `surface_format_info` + massive `format_info[]` table encode per-format minimum `verx10` support for sampling/filtering/RT/blend/typed read-write/atomics/CCS_E.
  - Conversion table: `isl_format_for_pipe_format`.
  - Capability APIs: `isl_format_supports_*` family (rendering, sampling, filtering, typed ops, multisampling, CCS_D/CCS_E).
  - Compatibility APIs: `isl_formats_are_ccs_e_compatible`, `isl_formats_have_same_bits_per_channel`.
  - Data conversion: `isl_color_value_pack` / `isl_color_value_unpack`, including special handling for `R9G9B9E5` and `R11G11B10`.
- **Dependencies**
  - ISL public/private headers, intel device info, Mesa format math/util libs (`format_utils`, sRGB, half-float, rounding, u_math).
- **Integration role**
  - Shared truth source for format legality and behavior used by surface creation, shader image paths, render target setup, and compression decisions.
- **Risks**
  - Table maintenance burden is high; stale entries can silently block supported formats or allow invalid paths.
  - Multiple generation/platform special-cases (BYT/CHV/9lp/12.5/Xe2) can drift from hardware behavior.
  - Pack/unpack path is correctness-focused, not performance-oriented.
- **Study notes**
  - Treat `format_info[]` as policy DB and helper functions as query layer.
  - For debugging format issues, inspect: mapping (`isl_format_for_pipe_format`) → support predicate → per-gen special-case branch.

