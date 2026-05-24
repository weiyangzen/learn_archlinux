# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_device_info.py

Source group: `group-021165-2c4052199a2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_context.h`
- **Purpose:** Central Zink context-facing header for draw/dispatch synchronization, descriptor/barrier helpers, framebuffer/renderpass utilities, and major driver entrypoints.
- **Important symbols/config:** `GFX_SHADER_BITS`, `ALL_READ_ACCESS_FLAGS`, `zink_program_cache_stages()`, `zink_mesh_cache_stages()`, `zink_buffer_barrier()`, `zink_pipeline_flags_from_pipe_stage()`, `zink_update_dirty_gfx_stages()`.
- **Dependencies:** Gallium `pipe_context`/`pipe_*` types, Vulkan flags/stages/layouts, Zink core types (`zink_types.h`), threaded-context renderpass info (`tc_renderpass_info_*`).
- **Integration role:** Defines inline policy logic reused across draw, descriptors, resource sync, and batch code; exposes public function contracts implemented in other compilation units.
- **Risks:** Access-mask classification is easy to get wrong (notably `ALL_READ_ACCESS_FLAGS` includes accel-structure write bit); stage-bit mapping/default `UNREACHABLE` paths can hard-fail if new shader stages are introduced without updates.
- **Study notes:** Track how `dirty_gfx_stages` and `dirty_mesh_stages` are split, and how ZS usage/write checks influence descriptor image layout and feedback-loop behavior elsewhere.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_descriptors.c`
- **Purpose:** Full descriptor subsystem implementation: layout/key caching, pool management, per-program descriptor setup, runtime descriptor updates, bindless updates, and lifecycle for context/batch/screen.
- **Important symbols/config:** `descriptor_layout_create()`, `descriptor_util_layout_get()`, `descriptor_util_pool_key_get()`, `zink_descriptor_program_init()`, `zink_descriptors_update()`, `zink_descriptors_update_bindless()`, `zink_batch_descriptor_init/reset/deinit()`, `zink_descriptor_mode` branches (`LAZY` vs `DB`).
- **Dependencies:** Vulkan descriptor APIs (classic + `VK_EXT_descriptor_buffer` path), Zink program/shader metadata, batch state, util hash/set/dynarray/xxhash, extension capability flags from `screen->info`.
- **Integration role:** Sits between shader/program reflection data and actual Vulkan descriptor binding commands; invoked on pipeline change, descriptor invalidation hooks, batch transitions, and bindless residency changes.
- **Risks:** Complex dual-mode logic (lazy sets vs descriptor buffer) increases divergence/bug surface; OOM fallback and pool recycling are intricate; fbfetch-triggered push layout replacement can invalidate assumptions; combined-image-sampler split handling is driver-property sensitive.
- **Study notes:** Read in this order: layout/key caches → program init/deinit → per-draw update path → batch pool/db lifecycle → bindless path. Pay attention to `binding_usage`, `push_state_changed`, `compat_id` as core state-machine pivots.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_descriptors.h`
- **Purpose:** Public descriptor API and inline mapping helpers used by draw/program/context code.
- **Important symbols/config:** `ZINK_DESCRIPTOR_COMPACT`, `ZINK_BINDLESS_IS_BUFFER`, `zink_vktype_to_size_idx*()`, `zink_descriptor_type_to_size_idx*()`, `zink_descriptor_type_from_bindless_index()`, `zink_descriptor_stage_idx()`.
- **Dependencies:** Vulkan descriptor enums, Zink enum/type definitions from `zink_types.h`.
- **Integration role:** Provides canonical mappings for descriptor pool sizing and compact mode remapping; declares all descriptor init/update/invalidate/lifecycle functions.
- **Risks:** `UNREACHABLE` defaults mean enum drift can become runtime aborts; compact-mode remaps rely on consistent assumptions in `.c` implementation.
- **Study notes:** Keep this header and `zink_descriptors.c` synchronized when adding descriptor types or changing compact layout policy.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_device_info.py`
- **Purpose:** Code generator for `zink_device_info.h/.c` from Vulkan XML metadata plus a curated extension/version policy list.
- **Important symbols/config:** `EXTENSIONS`, `VERSIONS`, `REPLACEMENTS`, mako templates (`header_code`, `impl_code`), validation in `__main__` using `ExtensionRegistry`.
- **Dependencies:** `mako`, `zink_extensions.py` (`Extension`, `ExtensionRegistry`, `Version`), Vulkan `vk.xml`.
- **Integration role:** Produces runtime device capability probing code (extension/feature/property chains, required extension checks, command verification/stubs).
- **Risks:** Generated logic complexity is high (promotion, aliasing, conditional enablement, double-load properties); manual extension list mistakes can silently alter runtime feature gating.
- **Study notes:** Treat `EXTENSIONS` as policy source-of-truth; inspect generated C when changing conditions/required flags; note special handling for promoted EXT→KHR/core and layered API properties.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_draw.cpp`
- **Purpose:** Main graphics/mesh/compute command emission path with templated fast paths for dynamic-state tiers, multidraw, batch-changed state, and vertex-state variants.
- **Important symbols/config:** `zink_draw<>`, `zink_draw_mesh_tasks<>`, `zink_launch_grid<>`, `update_gfx_pipeline<>`, `update_mesh_pipeline<>`, `emit_dynamic_state<>`, `zink_descriptors_update()`, program hash/equality templates for caches.
- **Dependencies:** Nearly all runtime subsystems: batching, descriptors, program compilation/cache, barriers, queries, raster/depth/blend states, Vulkan dynamic state/mesh/task extensions.
- **Integration role:** Execution hub where resource barriers, pipeline selection, descriptor binding, push constants, streamout, and actual draw/dispatch Vulkan commands converge.
- **Risks:** Template matrix is large and behavior-sensitive; barrier/state ordering bugs can be subtle; dynamic-state feature gates and shader-object fallback paths increase combinatorial complexity.
- **Study notes:** Follow one concrete path first (non-mesh indexed draw, no indirect) then layer in conditionals (streamout, multidraw, dynamic-state3, descriptor-buffer mode). Cache hash/equality helpers are key for program/pipeline reuse correctness.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_extensions.py`
- **Purpose:** Vulkan XML parsing/model layer used by code generators to reason about extensions, promotion, commands, features/properties structs, and platform guards.
- **Important symbols/config:** `Version`, `Extension`, `ExtensionRegistry`, `ExtensionRegistryEntry`, `ExtensionPropField`, parsing of command ownership and struct aliases.
- **Dependencies:** `xml.etree.ElementTree`, regex, typed helpers from `typing`.
- **Integration role:** Supplies normalized metadata to generator scripts (notably `zink_device_info.py` and likely instance-level generators) so emitted code tracks Vulkan registry semantics.
- **Risks:** XML schema assumptions are encoded in regex and field parsing heuristics; alias/promotion handling mistakes can misclassify core-vs-extension feature/property behavior.
- **Study notes:** Focus on how promoted/aliased structs and command categories are resolved; `needs_double_load` detection directly affects generated property loading logic.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_fence.c`
- **Purpose:** Fence/semaphore synchronization implementation across Gallium, threaded-context fences, Vulkan timeline waits, fd/Win32 import-export, and server signal/sync paths.
- **Important symbols/config:** `zink_create_tc_fence*()`, `zink_fence_finish()`, `tc_fence_finish()`, `fence_wait()`, `zink_create_fence_fd()`, `zink_fence_server_signal()`, `zink_fence_server_sync()`, `zink_screen_fence_init()`.
- **Dependencies:** Zink batch/screen/context/fence types, util queue fences and timing helpers, Vulkan semaphore external-handle APIs, OS fd duplication/close.
- **Integration role:** Bridges API-thread fencing, submit-thread completion, and GPU timeline completion into Gallium fence callbacks and interop primitives.
- **Risks:** Multi-stage completion logic (TC ready fence + submit + timeline) is race-prone; deferred flush behavior and timeout accounting must stay consistent; interop import/export error handling is critical for resource leaks/hangs.
- **Study notes:** Distinguish `zink_tc_fence` wrapper semantics from underlying `zink_fence`; understand submit-count shortcut logic and when it safely bypasses explicit waits.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_fence.h`
- **Purpose:** Fence API declarations and lightweight cast helpers used by Zink fence and screen/context code.
- **Important symbols/config:** `zink_fence()`, `zink_tc_fence()`, creation/reference/import APIs, server signal/sync APIs, `zink_screen_fence_init()`.
- **Dependencies:** `zink_types.h`, Gallium fence types and platform-specific declarations (`_WIN32` guarded API).
- **Integration role:** Contract surface for fence lifecycle and interop functionality implemented in `zink_fence.c`.
- **Risks:** Minimal logic here; main risk is API mismatch with implementation, especially platform-conditional signatures and ownership expectations.
- **Study notes:** Use as the quick map of fence entrypoints before tracing implementation paths in `zink_fence.c`.

