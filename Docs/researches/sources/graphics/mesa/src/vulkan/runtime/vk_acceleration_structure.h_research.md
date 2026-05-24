# Research: sources/graphics/mesa/src/vulkan/runtime/vk_acceleration_structure.h

Source group: `group-021826-a86fe54e831b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/vulkan/runtime/meson.build`
- **Purpose:** Defines Mesa Vulkan runtime build graph: source sets, generated code targets, and static libs for `vulkan_lite_runtime`/`vulkan_runtime` plus instance variants.
- **Key symbols/config:** `vulkan_lite_runtime_files`, `vulkan_runtime_files`, custom generators (`vk_common_entrypoints`, `vk_cmd_queue`, `vk_dispatch_trampolines`, physical-device generators), backend-specific `link_whole` vs `link_with`, feature gates (`with_platform_android`, `dep_libdrm`, `with_bvh`, `prog_glslang`).
- **Dependencies/integration:** Pulls in `idep_mesautil`, `idep_nir[_headers]`, `idep_vulkan_util`, WSI deps, optional Android/libdrm; exports `idep_vulkan_lite_runtime[_headers]` and `idep_vulkan_runtime[_headers]` used by drivers.
- **Risks/study notes:** Header-generation order is explicitly managed via `declare_dependency(sources: ...)`; VS backend workaround suggests backend fragility. Start here when tracing “why is runtime symbol/header missing”.

### `sources/graphics/mesa/src/vulkan/runtime/vk_acceleration_structure.c`
- **Purpose:** Common implementation for KHR acceleration-structure object lifecycle and GPU build pipeline orchestration (leaf generation, Morton generation/sort, LBVH/PLOC/HPLOC internal build, encode/update passes).
- **Key symbols/config:** `vk_acceleration_structure_build_state_init`, `vk_get_bvh_build_pipeline_spv`, stage callbacks (`build_leaves`, `morton_generate`, `morton_sort`, `lbvh_build_internal`, `ploc_build_internal`, `hploc_build_internal`), `vk_cmd_build_acceleration_structures`, `vk_get_as_build_sizes`, build-flag macros.
- **Dependencies/integration:** Uses runtime abstractions (`vk_device`, `vk_meta`, dispatch table), embedded SPIR-V blobs from `bvh/*.spv.h`, radix-sort library, and driver hook table `device->as_build_ops` for HW/driver-specific encode/update logic.
- **Risks:** Complex scratch aliasing + barrier sequencing; optional callbacks must be coherent. Two notable review points: `calloc(infoCount, ...)` is not null-checked; `vk_build_stage(morton_sort, ...)` return is not checked. Also encode-marker node accumulation appears to use `states[i]` inside a `j` loop.
- **Study notes:** Central file for RT build behavior/perf tuning; follow `as_build_ops` implementations in each driver next.

### `sources/graphics/mesa/src/vulkan/runtime/vk_acceleration_structure.h`
- **Purpose:** Public runtime contract for acceleration-structure state, scratch layout, batching metadata, and driver callbacks.
- **Key symbols/config:** `vk_acceleration_structure`, `vk_acceleration_structure_build_state`, `vk_build_config`, `vk_scratch_layout`, `vk_acceleration_structure_build_ops`, `vk_acceleration_structure_build_args`, internal type enum (LBVH/PLOC/HPLOC/UPDATE).
- **Dependencies/integration:** Ties common runtime to radix-sort push structs/barrier helpers and BVH shared headers.
- **Risks/study notes:** `MAX_ENCODE_PASSES`/`MAX_UPDATE_PASSES` bound driver callback arrays; any mismatch with driver implementations can cause silent skipped passes.

### `sources/graphics/mesa/src/vulkan/runtime/vk_android.c`
- **Purpose:** Android platform glue for Vulkan HAL module entrypoints, ANB/AHB import/export, gralloc interop, swapchain gralloc usage, sync-fd acquire/release, and AHB format/usage/property translation.
- **Key symbols/config:** `HAL_MODULE_INFO_SYM`, `vk_android_import_anb[_memory]`, `vk_android_get_anb_layout`, `vk_common_AcquireImageANDROID`, `vk_common_QueueSignalReleaseImageANDROID`, `vk_common_GetAndroidHardwareBufferPropertiesANDROID`, format mappers (`vk_ahb_format_to_image_format`, reverse map), API-level `#if ANDROID_API_LEVEL >= 26`.
- **Dependencies/integration:** Depends on Android HAL headers, `u_gralloc`, DRM fourcc metadata, Vulkan fd import/export KHR calls, queue/device dispatch table.
- **Risks:** FD ownership paths are subtle; external-format support is limited to recognized DRM formats; API-level and vendor gralloc behavior can change capability outcomes.
- **Study notes:** This is the main interop boundary for Android image memory correctness and sync behavior.

### `sources/graphics/mesa/src/vulkan/runtime/vk_android.h`
- **Purpose:** Platform-facing declarations for Android interop, with non-Android inline stubs.
- **Key symbols/config:** `VK_USE_PLATFORM_ANDROID_KHR` and `ANDROID_API_LEVEL` gated APIs; ANB/AHB helpers; fallback stubs returning feature-not-present/undefined values.
- **Dependencies/integration:** Included by runtime/driver code so common code compiles cross-platform without Android symbols.
- **Risks/study notes:** Behavior is heavily compile-time gated; ensure call sites tolerate stub return paths.

### `sources/graphics/mesa/src/vulkan/runtime/vk_blend.c`
- **Purpose:** Maps Vulkan blend/logic/advanced blend enums to Gallium `pipe_*` enums.
- **Key symbols/config:** `vk_logic_op_to_pipe`, `vk_blend_op_to_pipe`, `vk_blend_factor_to_pipe`, `vk_advanced_blend_op_to_pipe`, `vk_blend_overlap_to_pipe`.
- **Dependencies/integration:** Used by pipeline/state translation layers.
- **Risks/study notes:** New Vulkan enum additions must be mirrored or hit `UNREACHABLE`.

### `sources/graphics/mesa/src/vulkan/runtime/vk_blend.h`
- **Purpose:** Header for Vulkan->pipe blend conversion helpers.
- **Dependencies/integration:** Pulls `util/blend.h` and Vulkan core types; consumed by pipeline creation/state setup code.
- **Risks/study notes:** Small API surface; update with `vk_blend.c` in lockstep.

### `sources/graphics/mesa/src/vulkan/runtime/vk_buffer.c`
- **Purpose:** Common `vk_buffer` object lifecycle and compatibility entrypoints for memory requirements/bind/device address.
- **Key symbols/config:** `vk_buffer_init/create/destroy`, `vk_common_GetBufferMemoryRequirements[2]`, `vk_common_BindBufferMemory`, `vk_common_GetBufferDeviceAddress`.
- **Dependencies/integration:** Uses device dispatch table for final HW-specific requirement/bind operations; prepares inferred address/copy flags used by address-based command APIs.
- **Risks:** `address_flags` computation checks sparse bit against `buffer->usage` instead of create flags, which is suspicious because usage/create bits are different domains.
- **Study notes:** Read together with `vk_command_buffer.c` where these flags are consumed.

### `sources/graphics/mesa/src/vulkan/runtime/vk_buffer.h`
- **Purpose:** Defines `vk_buffer` runtime object and utility range/address helpers.
- **Key symbols/config:** `create_flags`, `usage` (`VkBufferUsageFlags2KHR`), `device_address`, `address_flags`, `copy_flags`; helpers `vk_buffer_address`, `vk_buffer_range`, `vk_device_address_range`, `vk_strided_device_address_range`.
- **Dependencies/integration:** Core primitive used across command encoding and memory-copy wrapper paths.
- **Risks/study notes:** Helpers assert range correctness; caller bugs surface as asserts in debug builds.

### `sources/graphics/mesa/src/vulkan/runtime/vk_buffer_view.c`
- **Purpose:** Common `vk_buffer_view` init/create/destroy.
- **Key symbols/config:** `vk_buffer_view_init` computes normalized `range` and `elements` based on `vk_format_get_blocksize`.
- **Dependencies/integration:** Depends on buffer range utilities and format block size helpers.
- **Risks/study notes:** Assumes valid format block size and non-zero view range; range normalization handles `VK_WHOLE_SIZE`.

### `sources/graphics/mesa/src/vulkan/runtime/vk_buffer_view.h`
- **Purpose:** Buffer-view object definition and lifecycle API.
- **Key symbols/config:** Stores resolved `range` and precomputed element count.
- **Dependencies/integration:** Used by descriptor/texel-buffer paths.
- **Risks/study notes:** Invariant is documented: stored `range` is always in-bounds and never `VK_WHOLE_SIZE`.

### `sources/graphics/mesa/src/vulkan/runtime/vk_cmd_copy.c`
- **Purpose:** Legacy Vulkan copy/blit/resolve commands implemented as wrappers that translate to `*2` structs and dispatch newer entrypoints.
- **Key symbols/config:** `vk_common_CmdCopyBuffer/Image/...`, stack conversion arrays (`STACK_ARRAY`) from old region structs to `Vk*2`.
- **Dependencies/integration:** Uses raw dispatch from object’s device; keeps compatibility while drivers implement only modern paths.
- **Risks/study notes:** Large `regionCount` can stress stack allocations; no extra validation beyond direct field copy.

### `sources/graphics/mesa/src/vulkan/runtime/vk_cmd_enqueue.c`
- **Purpose:** Records certain commands into runtime command-queue entries (not immediate execution), including multi-draw, beta graph dispatch, and AS build commands.
- **Key symbols/config:** `vk_cmd_enqueue_CmdDrawMulti*`, `vk_cmd_enqueue_CmdDispatchGraphAMDX` (beta), `vk_cmd_enqueue_CmdBuildAccelerationStructuresKHR` deep-copy logic.
- **Dependencies/integration:** Uses `linear_alloc_child` arena from command buffer queue and generated command union layouts from `vk_cmd_queue`.
- **Risks/study notes:** OOM paths set command-buffer error; deep-copy correctness is critical for deferred execution safety.

### `sources/graphics/mesa/src/vulkan/runtime/vk_command_buffer.c`
- **Purpose:** Common command-buffer lifecycle/state machine and a large set of compatibility wrappers mapping classic commands to newer address- and struct-based APIs.
- **Key symbols/config:** lifecycle (`vk_command_buffer_init/reset/begin/end/finish/recycle`), error tracking (`record_result`), secondary command execution via `vk_cmd_queue_execute`, many `vk_common_Cmd*` wrappers using `vk_device_address_range`.
- **Dependencies/integration:** Central bridge between runtime objects (`vk_buffer`, `vk_cmd_queue`, render-pass/meta state) and per-device dispatch tables.
- **Risks:** Wrapper correctness is subtle; one visible concern is `vk_common_CmdPushDescriptorSetKHR` initializing `VkPushDescriptorSetInfoKHR` with `VK_STRUCTURE_TYPE_PUSH_CONSTANTS_INFO_KHR`.
- **Study notes:** Best file to understand Mesa’s “new API path only” strategy while preserving older Vulkan entrypoints.

### `sources/graphics/mesa/src/vulkan/runtime/vk_command_buffer.h`
- **Purpose:** Defines command-buffer object model, state enum, vtable contract, render-pass attachment tracking, debug-label tracking, and error helpers.
- **Key symbols/config:** `vk_command_buffer_ops`, `mesa_vk_command_buffer_state`, `vk_command_buffer` fields (`cmd_queue`, `meta_objects`, label stack semantics), `vk_command_buffer_set_error`.
- **Dependencies/integration:** Shared by command pool, queue execution, debug-utils integration, and runtime render-pass helpers.
- **Risks/study notes:** Label lifetime semantics are nontrivial and explicitly documented; useful for debugging debug-utils behavior.

### `sources/graphics/mesa/src/vulkan/runtime/vk_command_pool.c`
- **Purpose:** Common command-pool implementation with command-buffer allocation/free/reset/trim and optional recycling.
- **Key symbols/config:** `should_recycle_command_buffers`, `vk_command_pool_init/finish`, `vk_common_Allocate/Free/Reset/TrimCommandPool`, free-list per level (`free_command_buffers[2]`).
- **Dependencies/integration:** Coordinates with device’s command-buffer ops and common allocation path.
- **Risks/study notes:** Recycling only enabled for compatible dispatch+reset capability; otherwise destroy path is used.

### `sources/graphics/mesa/src/vulkan/runtime/vk_command_pool.h`
- **Purpose:** Command-pool base structure and common helper API declarations.
- **Key symbols/config:** pool metadata (`flags`, `queue_family_index`, allocator), recycling flags, live/free command buffer lists.
- **Dependencies/integration:** Contract for common pool code and drivers that extend/compose it.
- **Risks/study notes:** Header comment notes intended “base object” usage; drivers should still call common trim helper if they layer extra resources.

### `sources/graphics/mesa/src/vulkan/runtime/vk_debug_report.c`
- **Purpose:** Implements `VK_EXT_debug_report` callback object management and message fanout.
- **Key symbols/config:** callback object struct/list, `vk_common_Create/DestroyDebugReportCallbackEXT`, `vk_common_DebugReportMessageEXT`, internal `debug_report_message`.
- **Dependencies/integration:** Uses instance-level callback list protected by mutex; interoperates with `vk_object_base`.
- **Risks/study notes:** Callbacks invoked while mutex held; user callback reentrancy/locking interactions are important when diagnosing stalls.

### `sources/graphics/mesa/src/vulkan/runtime/vk_debug_report.h`
- **Purpose:** Defines debug-report container (`callbacks_mutex` + callback list) and common report helper declaration.
- **Dependencies/integration:** Embedded in `vk_instance`.
- **Risks/study notes:** Minimal API; mostly synchronization/data-structure glue for legacy debug extension.

### `sources/graphics/mesa/src/vulkan/runtime/vk_debug_utils.c`
- **Purpose:** Implements `VK_EXT_debug_utils` messaging, object naming/tag stubs, command/queue debug labels, address-binding and device-memory report emissions.
- **Key symbols/config:** `vk_debug_message`, `vk_debug_message_instance`, `vk_address_binding_report`, `vk_emit_device_memory_report`, create/destroy messenger entrypoints, label helpers (`vk_common_append/pop_debug_label`).
- **Dependencies/integration:** Talks to instance callback lists, device/queue/command-buffer label storage, hash table for swapchain/surface names, and optional `u_printf` status checks.
- **Risks:** Label insertion path for command buffers appears inconsistent (`CmdInsertDebugUtilsLabelEXT` appends when it likely should replace prior inserted label). Also relies on object-handle reinterpretation for naming.
- **Study notes:** Primary file for debugging metadata propagation issues across command buffers and queues.

