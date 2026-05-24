# Research: sources/graphics/mesa/src/amd/vulkan/radv_pipeline_binary.c

Source group: `group-020772-61f5d3e207c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/radv_physical_device.c`
- **Purpose:** Core RADV physical-device bring-up and capability surfacing. It decides queue families, memory heaps/types, supported extensions/features/properties, UUIDs/cache identity, DRM/winsys initialization, and device lifetime.
- **Important symbols/configuration:**
  - Feature gates: `radv_enable_rt`, `radv_emulate_rt`, `radv_taskmesh_enabled`, `radv_tmz_enabled`, `radv_sparse_enabled`, queue enable helpers (`radv_compute_queue_enabled`, `radv_transfer_queue_enabled`, video queue helpers).
  - Memory setup: `radv_physical_device_init_mem_types`, `radv_find_memory_index`, heap enum (`RADV_HEAP_VRAM/GTT/VRAM_VIS`), protected/L2-uncached variants.
  - Capability export: `radv_physical_device_get_supported_extensions`, `radv_physical_device_get_features`, `radv_get_physical_device_properties`.
  - Creation/destruction: `radv_physical_device_try_create`, `create_drm_physical_device`, `create_null_physical_device`, `radv_physical_device_destroy`.
  - Runtime queries: queue family APIs, memory budget API, shading rates, tooling info, cooperative matrix property enumeration.
- **Dependencies:** Strongly tied to Mesa Vulkan common (`vk_*`), AMD common (`ac_*`), winsys/DRM (`radv_amdgpu_winsys`, `drm`), shader/compiler backends (LLVM/ACO toggles), video probing, WSI.
- **Integration role:** This file is the “truth source” for what Vulkan advertises on RADV; downstream pipeline creation, memory allocation, queue creation, WSI, and extension behavior all depend on this computed state.
- **Risks/edge cases:**
  - Very dense feature gating matrix (`gfx_level`, family quirks, debug/perftest/drirc flags) can drift from real HW behavior.
  - Memory budget logic has multiple APU/dGPU/rebar branches; accounting mismatches are easy.
  - Queue-family mapping depends on many toggles; ordering/count must stay aligned with Vulkan query APIs.
  - Cache UUID derivation and compiler backend toggles affect pipeline cache compatibility.
- **Study notes:** Track three planes together: `pdev->info` (HW facts), instance flags (`debug/perftest/experimental/drirc`), and exported Vulkan structs. Most regressions appear where these intersect.

## `sources/graphics/mesa/src/amd/vulkan/radv_physical_device.h`
- **Purpose:** Defines `struct radv_physical_device` state and inline helpers used across RADV for capability decisions and descriptor sizing.
- **Important symbols/configuration:**
  - `struct radv_physical_device`: hardware info, UUIDs, cache/addrlib/winsys handles, feature toggles (`use_ngg`, `use_fmask`, `use_llvm`, etc.), memory tables/bitmasks, queue mapping, video state.
  - GFX12 HiZ workaround enum: `radv_gfx12_hiz_wa`.
  - Inline capability helpers: `radv_dedicated_sparse_queue_enabled`, `radv_has_shader_buffer_float_minmax`, `radv_has_pops`, `vk_queue_to_radv`.
  - Descriptor size helpers: `radv_get_sampled_image_desc_size`, `radv_get_combined_image_sampler_desc_size`.
- **Dependencies:** Pulls in AC GPU/perfcounter/video-encode headers, RADV queue/instance/winsys constants, Vulkan physical-device base type.
- **Integration role:** Shared contract between physical-device init and pipeline/shader/resource subsystems.
- **Risks:** Struct growth and many booleans increase coupling; changing semantics in helpers can silently alter feature exposure or descriptor ABI assumptions.
- **Study notes:** Use this header as the map of persistent per-GPU state; pair each field with where it is initialized in `radv_physical_device.c`.

## `sources/graphics/mesa/src/amd/vulkan/radv_pipeline.c`
- **Purpose:** Common pipeline utilities: lifecycle, shader-stage keying/init, NIR postprocessing pipeline, executable introspection (properties/stats/IR dumps), stage-create-info deep-copy helpers, and PSO history logging.
- **Important symbols/configuration:**
  - Cache/capture policy: `radv_pipeline_capture_shaders`, `radv_pipeline_capture_shader_stats`, `radv_pipeline_skip_shaders_cache`.
  - Lifecycle: `radv_pipeline_init`, `radv_pipeline_destroy`, `radv_DestroyPipeline`.
  - Shader keying: `radv_pipeline_get_shader_key` (robustness, subgroup requirements, override shader version, descriptor heap/indirect flags).
  - NIR lowering pipeline: `radv_postprocess_nir` (large ordered pass pipeline; LLVM vs ACO forks; NGG/legacy lowering; late cleanups).
  - Introspection: `radv_GetPipelineExecutablePropertiesKHR`, `...StatisticsKHR`, `...InternalRepresentationsKHR`.
  - Utility copying/hash: `radv_copy_shader_stage_create_info`, `radv_copy_descriptor_heap_mapping_info`, `radv_pipeline_hash*`.
- **Dependencies:** NIR/AC lowering passes, RADV shader info/config, pipeline layout and RT types, Vulkan pipeline cache/object utilities.
- **Integration role:** Sits between Vulkan pipeline create inputs and backend shader objects; also provides debug/introspection surfaces for tooling and apps.
- **Risks/edge cases:**
  - Pass ordering in `radv_postprocess_nir` is fragile; reordering can break correctness/perf.
  - Executable stats depend on stage-merging assumptions (VS/GS/TES interactions, GS copy shader special-casing).
  - Deep-copy path for stage structs/spec constants/pNext needs strict ownership correctness.
- **Study notes:** For changes, trace one shader stage end-to-end: stage key -> stage init -> NIR postprocess -> shader object -> executable query output.

## `sources/graphics/mesa/src/amd/vulkan/radv_pipeline.h`
- **Purpose:** Public declarations for RADV pipeline core and definition of base `struct radv_pipeline`.
- **Important symbols/configuration:**
  - `enum radv_pipeline_type` and `struct radv_pipeline` (hashes, flags, shader slots, cache object, dynamic descriptor metadata).
  - Downcast macro `RADV_DECL_PIPELINE_DOWNCAST`.
  - Prototypes for stage init/finish, NIR postprocess, cache/capture decisions, hashing, PSO history, executable index mapping.
- **Dependencies:** Vulkan pipeline/cache infra and BLAKE3 hashing types.
- **Integration role:** Central API surface used by graphics/compute/RT pipeline implementations.
- **Risks:** Base struct fields are consumed by many subsystems; ABI/layout assumptions matter for casts and shared helpers.
- **Study notes:** This is the minimal “pipeline spine”; specialized pipeline files extend this struct behaviorally.

## `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_binary.c`
- **Purpose:** Implements Vulkan pipeline binary extension plumbing: key generation, pipeline-binary object creation/destruction, export/import of binary payloads, and cache-backed retrieval.
- **Important symbols/configuration:**
  - Keying: `radv_get_pipeline_key`, `radv_GetPipelineKeyKHR` (global key path and per-create-info path).
  - Binary creation sources:
    - from raw key/data (`radv_create_pipeline_binary_from_data`)
    - from compiled shaders (`radv_create_pipeline_binary_from_shader`)
    - from RT stage bundles (`radv_create_pipeline_binary_from_rt_shader`, custom header with stage info/NIR presence/stack size)
    - from existing pipeline or internal cache.
  - API entrypoints: `radv_CreatePipelineBinariesKHR`, `radv_DestroyPipelineBinaryKHR`, `radv_GetPipelineBinaryDataKHR`, `radv_ReleaseCapturedPipelineDataKHR`.
- **Dependencies:** Pipeline hash generators (graphics/compute/RT), shader serialization, internal pipeline cache binary extraction, Vulkan object system.
- **Integration role:** Bridge between runtime pipeline artifacts and external binary interchange; also reuses internal cache content as extension-facing binaries.
- **Risks:**
  - Binary format/versioning for RT header and serialized shader blobs must remain compatible with keying strategy.
  - `pNext` dispatch in `radv_get_pipeline_key` assumes expected struct type in `VkPipelineCreateInfoKHR`.
  - Memory ownership (malloc’d payload copied into binary object) must remain balanced on all error paths.
- **Study notes:** Compare this file with `radv_pipeline_cache_get_binaries` to understand how internal cache objects are repackaged for KHR pipeline binaries.

## `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_binary.h`
- **Purpose:** Declares pipeline-binary object type and helper constructors used by cache and pipeline-binary entrypoints.
- **Important symbols/configuration:**
  - `struct radv_pipeline_binary { key, data, size }`.
  - Handle cast macro for `VkPipelineBinaryKHR`.
  - Prototypes for shader-based and RT-stage-based binary creation helpers.
- **Dependencies:** Vulkan object base and BLAKE3 hash types.
- **Integration role:** Shared interface between binary API implementation and pipeline-cache code.
- **Risks:** Duplicate includes (`mesa-blake3.h`) indicate minor hygiene issue; not functional but worth cleanup.
- **Study notes:** Small header; main behavior is in `.c`, but key/value semantics are defined here.

## `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_cache.c`
- **Purpose:** Implements RADV shader/pipeline cache object serialization, lookup, insertion, and RT-specific cache payload handling; also handles NIR cache handle conversions and pipeline-binary extraction from cache.
- **Important symbols/configuration:**
  - Shader cache ops: `radv_shader_ops` with serialize/deserialize/destroy; `radv_shader_create` fast path vs cached path.
  - Pipeline cache object type: `struct radv_pipeline_cache_object` stores shader refs + opaque `data`.
  - Pipeline cache ops: `radv_pipeline_ops`.
  - Search/insert APIs: graphics/compute/RT variants (`radv_*_pipeline_cache_search/insert`).
  - RT cache metadata structs: stage/group/pipeline cache data with stack size, stage blake3, NIR-needed flags.
  - NIR helpers: lookup/insert, handle conversion (`radv_pipeline_cache_lookup_nir_handle`, `...handle_to_nir`, `...nir_to_handle`).
  - Binary extraction: `radv_pipeline_cache_get_binaries`.
- **Dependencies:** Vulkan pipeline cache object framework, NIR serialization, shader serialization, pipeline binary helpers, device compiler settings.
- **Integration role:** Core internal cache layer used during pipeline creation and by pipeline-binary extension path.
- **Risks/edge cases:**
  - Partial RT cache completeness when library NIR handles are missing; code tracks `complete` but still emits binaries.
  - Cache disable logic spans compiler flags + app cache + mem cache; behavior can differ subtly by caller.
  - Lifetime correctness relies on ref/unref discipline for shader/cache objects.
- **Study notes:** Separate mental models: shader-object cache, pipeline-object cache, and NIR raw-data cache; RT pipelines use all three.

## `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_cache.h`
- **Purpose:** Declarations for RADV pipeline/shader/NIR cache operations and cache-to-binary extraction.
- **Important symbols/configuration:**
  - Hashing for SPIR-V->NIR key: `radv_hash_graphics_spirv_to_nir`.
  - Shader create/serialize/deserialize APIs.
  - Pipeline cache search/insert for graphics/compute/RT.
  - NIR cache lookup/insert and handle conversion helpers.
  - `radv_pipeline_cache_get_binaries` API used by pipeline binary feature.
- **Dependencies:** Vulkan pipeline cache core + RADV forward declarations.
- **Integration role:** Contract header linking pipeline compilation, cache internals, and pipeline-binary export codepaths.
- **Risks:** Broad API surface; incorrect caller assumptions about ownership/refcounts or cache-disabled behavior can cause leaks/misses.
- **Study notes:** Use this as the index of cache flows before diving into `.c` implementation details.

