# Research: sources/graphics/mesa/src/vulkan/runtime/vk_graphics_state.c

Source group: `group-021828-cfc70333cb29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/runtime/vk_graphics_state.c`

- **Purpose**: Runtime implementation of Vulkan graphics pipeline state normalization and dynamic-state tracking. It maps `Vk*CreateInfo` + cmd-set calls into Mesa-internal structs/bitsets used by pipeline creation, library linking, and command buffer state emission.
- **Important symbols/config**:
  - State grouping and bitset plumbing: `mesa_vk_graphics_state_groups`, `get_dynamic_state_groups`, `fully_dynamic_state_groups`, `validate_dynamic_state_groups`.
  - Dynamic-state parse: `vk_get_dynamic_graphics_states()` (maps `VkDynamicState` to `MESA_VK_DYNAMIC_*`, with feature-dependent fixes like `CB_BLEND_ADVANCED`, implicit `CB_ATTACHMENT_COUNT`).
  - Per-group init paths: `vk_*_state_init` and `vk_dynamic_graphics_state_init_*` for VI/IA/TS/VP/DR/RS/FSR/MS/DS/CB/IAL/CAL/RP/MV.
  - Pipeline assembly/libraries: `vk_graphics_pipeline_state_fill`, `vk_graphics_pipeline_state_merge`, `vk_graphics_pipeline_state_copy`, `vk_graphics_pipeline_get_state`.
  - Command-time updates: many `vk_common_CmdSet*` entrypoints plus `SET_DYN_VALUE/BOOL/ARRAY` macros controlling `set`/`dirty` bits.
- **Dependencies**: Vulkan core + extension structs, Mesa bitset/util macros, pipeline/render-pass helpers (`vk_pipeline*`, `vk_render_pass*`), standard sample location helper, command buffer/device dispatch.
- **Integration role**: Central bridge between API-facing pipeline/cmd state and driver consumption. Supports full pipelines + graphics pipeline libraries, dynamic rendering, attachment mapping, feedback-loop handling, and extension dynamic states.
- **Risks**:
  - Heavy reliance on `assert` for validation; invalid inputs in non-debug may escape early detection.
  - Subtle coupling between dynamic bits and pointer presence (`dyn->vi`, `dyn->ms.sample_locations` must be provisioned by driver).
  - Complex library-stage filtering and feedback-loop exceptions are easy regression points.
  - Stubs for some `VK_EXT_shader_object` setters are no-ops by design; future enablement requires care.
- **Study notes**:
  - Read in order: `vk_get_dynamic_graphics_states` -> `vk_graphics_pipeline_state_fill` -> `vk_dynamic_graphics_state_fill` -> `vk_dynamic_graphics_state_copy`.
  - Treat `FOREACH_STATE_GROUP` macro expansion as the “state matrix” for allocation/init/merge/copy behavior.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_graphics_state.h`

- **Purpose**: Public runtime contract for Mesa Vulkan graphics state representation and helpers.
- **Important symbols/config**:
  - Master enum: `mesa_vk_dynamic_graphics_state` (`MESA_VK_DYNAMIC_*` index space for all dynamic states).
  - Core structs: `vk_dynamic_graphics_state`, `vk_graphics_pipeline_state`, and per-domain structs (`vk_rasterization_state`, `vk_depth_stencil_state`, `vk_color_blend_state`, etc.).
  - Render-pass/attachment mapping model: `vk_rp_attachment_flags`, `vk_input_attachment_location_state`, `vk_color_attachment_location_state`.
  - Lifecycle/API: `vk_get_dynamic_graphics_states`, `vk_graphics_pipeline_state_fill/copy/merge/get_state`, dynamic-state init/clear/copy helpers.
- **Dependencies**: `vulkan_core.h`, runtime limits (`vk_limits.h`), Mesa bitset/enum operator utilities.
- **Integration role**: Defines ABI-like shared state layout used by runtime code and drivers; enables common pipeline-state preprocessing with driver-specific emission later.
- **Risks**:
  - Struct fields encode spec defaults and invariants; misuse causes silent desync between pipeline-static and command-dynamic state.
  - Some comments describe required driver ownership (e.g., `dyn->vi`, `dyn->ms.sample_locations` allocation); missing setup leads to crashes in cmd setters.
- **Study notes**:
  - Keep enum/bitset ordering stable; many paths assume exact `MESA_VK_DYNAMIC_*` indices.
  - Cross-check comment invariants with `.c` assertions when changing extension behavior.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_image.c`

- **Purpose**: Common Vulkan image/image-view runtime logic: object init/destroy, format/aspect derivation, copy-layout math, layout/usage mapping, and attachment stencil-layout helpers.
- **Important symbols/config**:
  - Object lifecycle: `vk_image_init/create/finish/destroy`, `vk_image_view_init/create/finish/destroy`.
  - Aspect/usage logic: `vk_image_usage`, `vk_image_expand_aspect_mask`, `vk_image_layout_to_usage_flags`, `vk_image_layout_is_read_only`.
  - Copy math helpers: `vk_image_buffer_copy_layout`, `vk_image_memory_copy_layout`, `vk_memory_to_image_copy_layout`, `vk_image_to_memory_copy_layout`.
  - Format compatibility lists for mutable/block-texel views: `vk_image_create_get_format_list*`.
  - Render-pass depth/stencil layout helpers: `vk_att_ref_stencil_layout`, `vk_att_desc_stencil_layout`.
- **Dependencies**: format database (`vk_format*`, `util_format_description`), device dispatch table, render-pass helpers, WSI structs, Linux DRM modifier path, Android-specific external-format/native-buffer paths.
- **Integration role**: Shared correctness layer for many drivers; normalizes Vulkan create-info semantics into consistent runtime state before backend-specific memory/surface handling.
- **Risks**:
  - Many Vulkan VUID assumptions are `assert`-based.
  - Platform-conditional branches (Android/DRM) can diverge behavior.
  - Multi-planar/depth-stencil format + view compatibility rules are subtle and easy to break.
- **Study notes**:
  - For debugging image issues, trace: `vk_image_init` (creation metadata) + `vk_image_view_init` (view reinterpretation/aspects/usage) + layout helpers used in barriers/render-pass validation.

---

## `sources/graphics/mesa/src/vulkan/runtime/vk_image.h`

- **Purpose**: Type definitions and inline helpers for Vulkan image/view runtime objects and layout/usage utilities.
- **Important symbols/config**:
  - Data models: `struct vk_image`, `struct vk_image_view`, `struct vk_image_buffer_layout`.
  - Inline geometry helpers: `vk_image_mip_level_extent`, `vk_image_subresource_layer_count`, `vk_image_subresource_level_count`, sanitize helpers.
  - Public utility APIs mirrored by `.c`: usage/aspect conversion, copy-layout calculation, layout/read-only checks, stencil-layout extraction.
  - Android helper predicates (`vk_image_is_android_*`) and Linux DRM modifier field presence behind compile-time guards.
- **Dependencies**: object base (`vk_object.h`), OS detection/util math, Vulkan core types/macros.
- **Integration role**: Shared header consumed across runtime and drivers to keep image semantics and helper behavior consistent.
- **Risks**:
  - ABI/layout sensitivity: many drivers likely access these fields directly.
  - Compile-time feature guards can hide fields/functions; cross-platform code must respect them.
- **Study notes**:
  - Pair this header with `vk_image.c` when changing semantics; many inline helpers assume invariants established during `vk_image_init`/`vk_image_view_init`.

