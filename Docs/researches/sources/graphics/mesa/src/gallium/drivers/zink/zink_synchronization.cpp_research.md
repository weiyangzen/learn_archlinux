# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_synchronization.cpp

Source group: `group-021169-a375c21bbd7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_screen.c`

- **Purpose**: Core screen/device bootstrap and teardown for Zink (Gallium-on-Vulkan), plus capability exposure, format support checks, queue/device selection, cache setup, and global driver workarounds.
- **Important symbols/config**:
  - Global debug/config knobs: `ZINK_DEBUG`, `ZINK_DESCRIPTORS`, `GALLIUM_THREAD`, `LIBGL_ALWAYS_SOFTWARE`, `D3D_ALWAYS_SOFTWARE`, `ZINK_HANG_ABORT`, `ZINK_INLINE_UNIFORMS`, `ZINK_RENDERDOC` (and obsolete `ZINK_USE_LAVAPIPE` warning).
  - Screen creation path: `zink_internal_create_screen()`; destruction path: `zink_destroy_screen()`.
  - Capability population: `zink_init_shader_caps()`, `zink_init_compute_caps()`, `zink_init_screen_caps()`.
  - Format and resource capability checks: `zink_is_format_supported()`, `zink_get_format()`, `zink_init_format_props()`.
  - Synchronization primitives setup: timeline semaphore init, queue selection, dispatch table loading.
  - Pipeline/shader cache handling: `disk_cache_init()`, `zink_screen_get_pipeline_cache()`, `zink_screen_update_pipeline_cache()`.
- **Dependencies**:
  - Vulkan loader/dispatch, Mesa Gallium core (`pipe_screen` hooks), util queues, disk cache, DRM/dmabuf optional paths, descriptor/layout/program/resource/query/context subsystems.
- **Integration role**:
  - Registers most `pipe_screen` callbacks used by the rest of zink (`context_create`, format checks, sparse page query, memory info, frontbuffer flush, shader cache, etc.).
  - Decides feature gating/workaround toggles that later code paths assume (descriptor mode, dynamic state support, GPL/shader-object availability, GENERAL layout policy).
- **Risks**:
  - Heavy driver-ID conditionals can drift as vendors evolve; wrong gating causes subtle rendering or perf regressions.
  - Complex teardown ordering and shared-device/instance refcounting are race-prone.
  - Capability over-advertisement risk if feature predicates miss extension/property edge cases.
  - Cache key correctness is critical; missing inputs can yield stale/incompatible shader/pipeline reuse.
- **Study notes**:
  - Read this file as the “policy layer” for zink: it translates Vulkan reality into Gallium-visible behavior.
  - Trace flow in order: instance/device selection → feature probe → workaround toggles → descriptor mode decision → caps publication.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_screen.h`

- **Purpose**: Public screen-level helpers/inlines and exported declarations used across zink modules.
- **Important symbols/config**:
  - Batch wrap-aware progress tracking: `zink_screen_update_last_finished()`, `zink_screen_check_last_finished()`.
  - Vulkan result handling with device-loss policy: `zink_screen_handle_vkresult()`.
  - Driver identification helpers: `zink_driverid()`, `zink_driver_is_venus()`.
  - Barrier retry macro: `VRAM_ALLOC_LOOP`.
  - Surface/format lazy init accessors: `zink_get_format_props()`, `zink_get_modifier_props()`.
- **Dependencies**:
  - `zink_types.h` core structs, Vulkan enums/types, Mesa util logging/timing helpers used by inline macros.
- **Integration role**:
  - Shared contract surface between screen/state/resource/sync code; centralizes small but critical semantics (driver ID source, wrap logic, vkresult behavior).
- **Risks**:
  - Inline logic changes here have broad impact and can silently alter synchronization/progress behavior.
  - `zink_driverid()` layered-driver behavior depends on `maintenance7` assumptions.
- **Study notes**:
  - Treat this as semantics glue; many “small” inlines define correctness-critical behavior relied on by larger modules.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_shader_keys.h`

- **Purpose**: Defines shader key layouts used to specialize/recompile shader variants based on pipeline and workaround state.
- **Important symbols/config**:
  - Stage key structs: `zink_vs_key`, `zink_gs_key`, `zink_fs_key`, `zink_tcs_key`, `zink_cs_key`.
  - Cross-stage/base key payload: `zink_shader_key_base` (`needs_zs_shader_swizzle`, nonseamless cube mask, inline uniforms).
  - Optimal packed key union: `zink_shader_key_optimal` and default checks/macros.
  - Accessor helpers (`zink_fs_key_base()`, `zink_vs_key()`, etc.) enforce consistent key interpretation.
- **Dependencies**:
  - `shader_info` and `MAX_INLINABLE_UNIFORMS`; consumed by zink program compilation and nir->spirv paths.
- **Integration role**:
  - Central ABI-like definition shared by compiler-facing code and runtime state binding; key size/bit layout directly affects cache hits and variant count.
- **Risks**:
  - Bitfield layout/size mismatches can poison caches or trigger wrong shader reuse.
  - Commented constraints (e.g., compute key size sync with context init) indicate easy foot-guns when extending fields.
- **Study notes**:
  - Distinguish “hashed vs not hashed” fields (`size` markers).
  - Follow how state changes in `zink_state.c` mutate these key bits.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_state.c`

- **Purpose**: Implements Gallium CSO create/bind/delete for vertex elements, blend, depth-stencil-alpha, and rasterizer; maps Gallium state to Vulkan pipeline/dynamic state.
- **Important symbols/config**:
  - Vertex setup: `zink_create_vertex_elements_state()` with format decomposition fallback for unsupported VK vertex formats.
  - Blend translation: `blend_factor()`, `blend_op()`, `logic_op()`, `zink_create_blend_state()`.
  - DSA/rasterizer translation and dynamic-state tracking: `zink_create_depth_stencil_alpha_state()`, `zink_create_rasterizer_state()`, bind functions marking dirty bits and DS3 masks.
  - Vertex-state cache integration: `zink_cache_create_vertex_state()` / `zink_cache_vertex_state_destroy()`.
- **Dependencies**:
  - `zink_context`, `zink_program`, `zink_screen`, format helpers, util blend helpers, Vulkan enums.
- **Integration role**:
  - Feeds pipeline keying and dynamic-state updates used by shader variant selection and pipeline cache reuse.
  - Bridges per-draw Gallium state churn into minimal Vulkan pipeline invalidation.
- **Risks**:
  - State-dirty logic is intricate; missed flags can cause stale pipeline state, while over-marking hurts perf.
  - Vertex format decomposition path changes attribute counts/offsets; mismatch bugs are easy.
  - Dynamic-state feature-gated branches (`EXT_extended_dynamic_state*`) create divergent behavior paths to test.
- **Study notes**:
  - Compare “create-time immutable translation” vs “bind-time dirty/key updates.”
  - Track how bind functions mutate FS/GS keys (`force_dual_color_blend`, `clip_halfz`, line mode-related lowering).

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_state.h`

- **Purpose**: Header exposing state init and vertex-state cache/create/destroy APIs.
- **Important symbols/config**:
  - `zink_context_state_init()` registers `pipe_context` function table for CSO handling.
  - Vertex-state cache entry points declared for screen-level cache integration.
- **Dependencies**:
  - `zink_types.h` and Gallium pipe types.
- **Integration role**:
  - Lightweight interface layer between context setup and `zink_state.c` implementations.
- **Risks**:
  - Minimal; mostly signature consistency risk if implementation changes.
- **Study notes**:
  - Use this as an index to locate state lifecycle functions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_surface.c`

- **Purpose**: Creates/caches Vulkan image views (`zink_surface`) for shader and framebuffer usage, including mutable-format handling and transient MSAA surfaces.
- **Important symbols/config**:
  - View construction: `create_ivci()`, `create_fb_ivci()`, `vkviewtype_from_pipe()`.
  - Cache keying: `templ_to_key()`, `hash_key()`, `get_surface_cache()`, `zink_get_surface()`.
  - Attachment usage adjustment for incompatible format features: `apply_view_usage_for_format()` via `VkImageViewUsageCreateInfo`.
  - Transient renderpass attachments: `zink_create_transient_surface()`.
- **Dependencies**:
  - `zink_resource` object metadata (image, modifier, aspect, mutable flags), swapchain/kopper integration, format props from screen.
- **Integration role**:
  - Shared image-view cache for descriptors and framebuffer attachments; crucial for reducing Vulkan object churn and preserving correct view compatibility.
- **Risks**:
  - Incorrect key construction or mutable-image transitions can return incompatible cached views.
  - Modifier/feature intersection logic is subtle; wrong usage flags can break renderpass compatibility.
  - Swapchain-acquisition state (`dt_idx`) must be valid before cache lookup.
- **Study notes**:
  - Pay attention to cube/array/layer clamping rules and emulated alpha behavior.
  - Surface cache lives either on resource object or per-swapchain-image cache branch.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_surface.h`

- **Purpose**: Surface API declarations and tiny inline helpers for key equality and cube-viewtype clamping.
- **Important symbols/config**:
  - `equals_surface_key()` uses struct memcmp.
  - `zink_surface_clamp_viewtype()` enforces Gallium cube-layer view semantics.
- **Dependencies**:
  - `zink_types.h`, Vulkan view type enums.
- **Integration role**:
  - Shared helper contract used by `zink_surface.c` and callers creating view templates.
- **Risks**:
  - `memcmp` equality assumes stable struct packing/initialization; callers must zero/init keys consistently.
- **Study notes**:
  - Small file, but `zink_surface_clamp_viewtype()` encodes an important correctness rule for partial cube views.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_synchronization.cpp`

- **Purpose**: Central barrier/synchronization engine for zink resources, supporting both legacy barriers and `KHR_synchronization2`, plus ordered/reordered/unsynchronized command-buffer paths.
- **Important symbols/config**:
  - Barrier decision helpers: `zink_resource_image_needs_barrier()`, `resource_needs_barrier()`, defer helpers for gfx/compute bind domains.
  - Template barrier emitters: `emit_memory_barrier<...>` specialized for default vs sync2 APIs.
  - Command buffer routing and reordering policy: `zink_get_cmdbuf()`, unordered execution checks.
  - Main APIs: `zink_resource_image_barrier(...)`, `zink_resource_memory_barrier(...)`, transfer dst barrier helpers, `zink_synchronization_init()`.
- **Dependencies**:
  - Batch tracking (`zink_batch`), resource usage/access metadata, screen workaround flags (`general_layout`, `broken_cache_semantics`), kopper for swapchain/dmabuf sync export.
- **Integration role**:
  - Enforces hazards/layout transitions and tracks access state used by all copies/draws/dispatches.
  - Selects function pointers at init time so rest of driver calls uniform barrier hooks.
- **Risks**:
  - Very high complexity around unordered promotion, usage matching, and deferred barriers; correctness/perf tradeoff is delicate.
  - Access-stage bookkeeping bugs can lead to data hazards or unnecessary stalls.
  - Queue-family import plus dmabuf semaphore export path is synchronization-sensitive.
- **Study notes**:
  - Read in layers: command-buffer selection policy → barrier emission backend → access-state mutation (`apply_new_access()`).
  - The `GENERAL`-layout path intentionally uses memory barriers for granularity when layout transition is unnecessary.

