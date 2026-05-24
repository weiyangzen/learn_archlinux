# Research: sources/graphics/mesa/src/intel/vulkan/anv_nir_push_descriptor_analysis.c

Source group: `group-021557-db89f1da7cf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_push_descriptor_analysis.c`
- **Purpose**: NIR-side analysis utilities for push descriptor sets: which push descriptors are used, whether shader loads the push descriptor buffer, and which push-UBO bindings are fully promoted to push constants.
- **Important symbols/config**:
  - `anv_pipeline_layout_get_push_set(...)`: finds the first set with `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`.
  - `anv_nir_compute_used_push_descriptors(...)`: returns `uint32_t` bitmask of used push descriptors (must run before pipeline layout application).
  - `anv_nir_loads_push_desc_buffer(...)`: detects `load_ubo` that targets push descriptor backing buffer.
  - `anv_nir_push_desc_ubo_fully_promoted(...)`: computes push-UBO bindings that never need binding-table access.
- **Dependencies**: `anv_nir.h`, `brw_nir.h`, NIR intrinsic iteration helpers, `anv_pipeline_bind_map`, descriptor layout metadata (`descriptor_index`, `push_ranges`).
- **Integration role**: feeds descriptor binding/plumbing decisions and push-constant promotion safety in the Vulkan pipeline compilation flow.
- **Risks/edge cases**:
  - Assumes first push-descriptor set is the one to track.
  - Bitmask capacity is limited by `MAX_PUSH_DESCRIPTORS`.
  - Promotion logic is conservative: indirect binding index or dynamic load offset disables full-promotion bits.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_realign_cbv.c`
- **Purpose**: NIR pass to raise alignment for specific read-only deref loads recognized as CBV-style pointers sourced from push constants.
- **Important symbols/config**:
  - `realign_cbv(...)`: callback for `nir_shader_intrinsics_pass`.
  - Recognition criteria: `nir_intrinsic_load_deref`, `ACCESS_NON_WRITEABLE`, deref root cast explicit size `64 * 1024`, value path from `nir_intrinsic_load_push_constant` (optionally through `nir_op_pack_64_2x32_split`).
  - Action: set `deref->cast.align_mul = 256`.
- **Dependencies**: `anv_nir.h`, `nir_builder.h`, NIR deref/intrinsic/scalar utilities.
- **Integration role**: prepares IR so later lowering/promotion can treat CBV pointers as sufficiently aligned for push-buffer style usage.
- **Risks/edge cases**:
  - Uses a “magic” 64KiB marker convention (vkd3d-proton specific); non-matching producer patterns won’t benefit.
  - Only handles specific value-shape patterns; unusual pointer construction may be missed.

## `sources/graphics/mesa/src/intel/vulkan/anv_perf.c`
- **Purpose**: Intel performance query implementation for `VK_INTEL_performance_query` and `VK_KHR_performance_query`.
- **Important symbols/config**:
  - Device/physical init/teardown: `anv_physical_device_init_perf`, `anv_device_perf_init`, `anv_device_perf_close`.
  - Stream handling: `anv_device_perf_open`, queue/context selection by KMD (`I915` vs `XE`).
  - API entry points: acquire/release configuration, set queue config, enumerate counters, profiling lock, pass count, marker.
  - Counter mapping tables: Intel units/data types -> Vulkan enums.
- **Dependencies**: `intel_perf` core/MDAPI helpers, timeline sync (`intel_bind_timeline`), Vulkan outarray helpers, BLAKE3 for stable counter UUID derivation.
- **Integration role**: connects kernel perf streams and Intel metric sets to Vulkan query pool behavior and extension exposure.
- **Risks/edge cases**:
  - Requires hold-preemption support unless debug override disables OA config checks.
  - Perf is effectively tied to supported queue families (render/perf-capable queue selection).
  - Some unit conversions are special-cased (`US` -> `ns`).

## `sources/graphics/mesa/src/intel/vulkan/anv_physical_device.c`
- **Purpose**: Core physical-device bring-up and capability reporting: open DRM node, detect hardware/KMD traits, configure memory/queues/extensions/features/properties, initialize compiler/perf/WSI, and expose Vulkan `GetPhysicalDevice*` behavior.
- **Important symbols/config**:
  - Capability tables/builders: `get_device_extensions`, `get_features`, `get_properties` (+ `get_properties_1_1/_1_2/_1_3`).
  - Device creation path: `anv_physical_device_try_create(...)`.
  - Memory policy: `anv_restrict_sys_heap_size` (`ANV_SYS_MEM_LIMIT` env), heap/type init, fake-nonlocal and dynamic-visible type replication.
  - Queue policy: `anv_physical_device_init_queue_families`, `anv_override_engine_counts` (`ANV_QUEUE_OVERRIDE` env), KMD/gen-dependent engine exposure.
  - UUID/cache identity: `anv_physical_device_init_uuids`, disk cache init.
- **Dependencies**: `anv_private.h`, i915/xe backends, Intel common/device info, perf, WSI, BLAKE3, Vulkan utility/outarray infrastructure.
- **Integration role**: central contract point between kernel/hardware facts and Vulkan-visible behavior; almost every high-level feature gate originates here.
- **Risks/edge cases**:
  - Large matrix of generation/KMD/debug-flag conditionals is regression-prone.
  - Contains deliberate app/workaround behavior (non-spec-ish memory-type duplication for compatibility).
  - Many reported limits are heuristic/policy-based (descriptor counts, memory budgets, sparse mode selection), requiring careful cross-file consistency.

## `sources/graphics/mesa/src/intel/vulkan/anv_pipeline_cache.c`
- **Purpose**: Internal shader object caching/serialization layer for ANV pipeline cache, plus NIR cache lookup/upload wrappers.
- **Important symbols/config**:
  - Object ops: `anv_shader_internal_{serialize,deserialize,destroy}` and `anv_cache_import_ops`.
  - Creation path: `anv_shader_internal_create(...)` builds cache object, copies prog-data + relocs + stats, applies optional printf relocations, uploads kernel to shader heap.
  - Lookup/upload APIs: `anv_device_search_for_kernel`, `anv_device_upload_kernel`, `anv_device_search_for_nir`, `anv_device_upload_nir`.
- **Dependencies**: `vk_pipeline_cache` object framework, `util/blob`, `disk_cache`, NIR serialization/cache helpers, shader heap management, BRW reloc writing.
- **Integration role**: deduplicates compiled kernels by key and persists/restores internal shader binaries across pipeline compilations and cache imports.
- **Risks/edge cases**:
  - Binary layout compatibility depends on serialized struct expectations.
  - Deserialization robustness depends on blob bounds checks; code does explicit `blob->overrun` handling.
  - Default fallback to `device->vk.mem_cache` means behavior differs when user-provided cache is absent.

