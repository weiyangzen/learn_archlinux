# Research: sources/graphics/mesa/src/broadcom/vulkan/v3dv_pipeline_cache.c

Source group: `group-020830-dab085fb7d3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/vulkan/v3dv_pipeline.c`

- **Purpose:** Core Vulkan pipeline implementation for V3DV: graphics/compute pipeline creation, NIR ingestion/lowering, shader linking/compilation to QPU, pipeline cache interaction, executable introspection, and runtime pipeline metadata (EZ, VPM, spill BOs, descriptor maps).
- **Important symbols/configuration:**
  - NIR/SPIR-V path: `shader_module_compile_to_nir`, `preprocess_nir`, `pipeline_lower_nir`, `lower_compute`.
  - Descriptor/resource lowering: `descriptor_map_add`, `lower_pipeline_layout_info`, `lower_vulkan_resource_index`, `lower_sampler`, `lower_image_deref`.
  - Stage/key plumbing: `pipeline_populate_v3d_{vs,gs,fs}_key`, `pipeline_populate_graphics_key`, `pipeline_populate_compute_key`.
  - Cache hashing: `pipeline_hash_graphics`, `pipeline_hash_compute` (layout hash + per-stage shader hash + pipeline key).
  - Compilation orchestration: `pipeline_compile_graphics`, `pipeline_compile_compute`, `upload_assembly`, `pipeline_check_spill_size`.
  - Runtime/query APIs: `v3dv_CreateGraphicsPipelines`, `v3dv_CreateComputePipelines`, executable KHR query entrypoints.
  - Limits/behavior: compute WG lowering if `wg_size > 256`, inline UBO index reservation via `MAX_INLINE_UNIFORM_BUFFERS`, optional QPU retention via capture flags.
- **Dependencies:**
  - Mesa Vulkan helpers (`vk_pipeline_*`, `vk_graphics_state`, robust state helpers, outarray helpers).
  - NIR stack and many lowering/optimization passes.
  - V3D compiler interface (`v3d_compile`, `v3d_compute_vpm_config`, `v3d_prog_data`).
  - V3DV objects: device/layout/cache/BO/descriptors/rendering state.
- **Integration role:** This is the central glue between Vulkan pipeline state and hardware-ready shader/program artifacts; cache files and command buffer execution paths depend on the emitted `shared_data`, variants, descriptor maps, assembly BO, and packed state.
- **Risks/hotspots:**
  - Very pass-order-sensitive NIR pipeline; small ordering changes can silently alter ABI/linking.
  - `compute_vpm_config` appears to fetch `vs_bin_variant` from `BROADCOM_SHADER_VERTEX` instead of `BROADCOM_SHADER_VERTEX_BIN` (suspicious correctness risk).
  - `lower_image_deref` computes clamped `nir_umin(...)` without reassigning to `index` (possible missed clamp).
  - Complex cache-hit vs compile-required behavior and feedback flags can regress app expectations if altered.
  - Shared ownership (`pipeline` + cache) is refcounted; lifetime bugs are high-impact.
- **Study notes:**
  - Read in order: stage object creation -> NIR cache lookup -> linking/lowering -> variant compile -> assembly upload.
  - Track dual-stage model (render/binning) carefully; many tables alias binning to render maps.
  - For feature work, first locate where `v3dv_pipeline_key` fields are set and where hashes are computed.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dv_pipeline.h`

- **Purpose:** Public/internal contract for pipeline subsystem types, stage taxonomy, cache objects, shared data ownership, and helper APIs.
- **Important symbols/configuration:**
  - Stage model: `enum broadcom_shader_stage` includes render + binning stages.
  - Pipeline key schema: `struct v3dv_pipeline_key` drives cache identity and compile variants.
  - Artifact containers: `v3dv_shader_variant`, `v3dv_pipeline_stage`, `v3dv_pipeline_shared_data`.
  - Runtime pipeline object: `struct v3dv_pipeline` (dynamic state, packed packets, spill/default attrib BO, blend metadata, executable dump storage).
  - Refcount helpers: `v3dv_pipeline_layout_{ref,unref}`, `v3dv_pipeline_shared_data_{ref,unref}`.
- **Dependencies:** Pulls in V3DV common limits/BO/descriptor definitions, Vulkan pipeline state structs, compiler prog-data structs, dynarray/hash infra.
- **Integration role:** Canonical ABI between `v3dv_pipeline.c`, `v3dv_pipeline_cache.c`, command buffer code, and shader compiler integration.
- **Risks/hotspots:**
  - Struct layout/versioning is effectively serialization ABI for cache blobs; field changes require coordinated cache format handling.
  - Binning/render stage mapping helpers are correctness-critical for map/variant indexing.
  - `V3DV_CMD_DIRTY_ALL` excludes bit 10 by construction (`(1<<10)-1`) while bit 10 exists; worth double-checking intended mask semantics.
- **Study notes:**
  - Keep a mental map: `stages[]` hold transient compile-time objects, `shared_data->variants[]` hold reusable compiled artifacts.
  - Use this header to decode most cross-file field usage quickly.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dv_pipeline_cache.c`

- **Purpose:** In-memory + optional disk-backed cache for serialized NIR and fully compiled pipeline shared artifacts (descriptor maps, variants, assembly).
- **Important symbols/configuration:**
  - Cache caps/stats: `V3DV_MAX_PIPELINE_CACHE_ENTRIES`, `v3dv_pipeline_cache_stats`.
  - Keying: Blake3 hash functions (`blake3_hash_func`, compare over first 20 bytes).
  - NIR cache path: `v3dv_pipeline_cache_upload_nir`, `v3dv_pipeline_cache_search_for_nir`.
  - Pipeline artifact cache path: `v3dv_pipeline_cache_search_for_pipeline`, `v3dv_pipeline_cache_upload_pipeline`.
  - Serialization: `v3dv_pipeline_shared_data_write_to_blob` / `_create_from_blob`, `shader_variant_write_to_blob`.
  - Vulkan API: `Create/DestroyPipelineCache`, `MergePipelineCaches`, `GetPipelineCacheData`.
- **Dependencies:**
  - Mesa hash tables, blob serialization, NIR serialization, optional `disk_cache`.
  - Pipeline structs/types from `v3dv_pipeline.h`.
- **Integration role:** Critical performance layer for avoiding repeated SPIR-V->NIR->QPU compilation and for persisting artifacts across runs.
- **Risks/hotspots:**
  - Serialization/deserialization is fragile to struct evolution (`v3dv_descriptor_maps`, `v3d_prog_data`, uniform list internals).
  - Concurrency relies on optional external synchronization flag; lock usage must stay consistent.
  - Disk cache path can import malformed/stale data; error handling mostly drops entries silently.
- **Study notes:**
  - Follow refcount transitions when cache returns shared data (`search_for_pipeline` refs before return).
  - Verify assumptions/assertions around variant counts (graphics 3/5, compute 1) when adding new stages/features.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dv_query.c`

- **Purpose:** Query pool lifecycle and query operations for occlusion, timestamp, and performance queries; includes CPU and GPU-assisted reset/copy paths plus internal compute meta-pipelines.
- **Important symbols/configuration:**
  - Pool setup/teardown: `v3dv_CreateQueryPool`, `v3dv_DestroyQueryPool`, `pool_create_meta_resources`.
  - Availability/wait logic: `query_wait_available`, `query_check_available`, `query_is_available`.
  - Result paths: `v3dv_get_query_pool_results_cpu`, `write_*_query_result`.
  - Command recording APIs: `CmdResetQueryPool`, `CmdCopyQueryPoolResults`, `CmdBeginQuery`, `CmdEndQuery`.
  - Meta compute shaders (NIR-built): `get_set_query_availability_cs`, `get_reset_occlusion_query_cs`, `get_copy_query_results_cs`.
  - Lazy pipeline creation for copy variants via `copy_pipeline_index_from_flags` (up to 8 specializations).
- **Dependencies:**
  - DRM ioctls for perf monitors (`DRM_IOCTL_V3D_PERFMON_*`).
  - Vulkan sync objects (`vk_sync_*`) and command/meta-state helpers.
  - Pipeline creation from NIR (`v3dv_create_compute_pipeline_from_nir`) and NIR builder APIs.
- **Integration role:** Bridges Vulkan query semantics to V3D hardware constraints; integrates with queue/job system and command buffer meta dispatches.
- **Risks/hotspots:**
  - Mixed CPU/GPU query handling is synchronization-sensitive (barriers, syncobj waits, condition variable signaling).
  - `create_storage_buffer_descriptor_pool` uses `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` while sets are allocated from a storage-buffer layout; likely descriptor pool type mismatch risk.
  - Busy wait for occlusion availability (`usleep(250)` loop) may affect latency on heavy polling workloads.
  - Performance query reset recreates kernel perfmons; failure handling logs but may degrade query reliability.
- **Study notes:**
  - Distinguish “availability known/submitted” (`maybe_available`) from “GPU work complete” (syncobj signaled).
  - For debugging query-copy issues, inspect chosen copy pipeline index from flags first.

---

## `sources/graphics/mesa/src/broadcom/vulkan/v3dv_query.h`

- **Purpose:** Type definitions for queries/events and per-query-pool resource/state layout used by `v3dv_query.c` and device/cmd subsystems.
- **Important symbols/configuration:**
  - `struct v3dv_query_pool` partitions resources by query type: occlusion BO + availability offset, timestamp BO, perf counter selection and perfmon count.
  - `struct v3dv_query` union stores per-type offsets/sync/perfmon IDs; `maybe_available` gate for CPU-side polling logic.
  - `struct v3dv_perf_query` keeps per-query perfmon IDs plus `last_job_sync`.
- **Dependencies:** Vulkan object base, device/BO/sync abstractions, perf counter limits (`V3DV_MAX_PERFMONS`, `V3D_MAX_PERFCNT`).
- **Integration role:** Shared schema for query pool creation, command recording, queue execution-time CPU jobs, and result extraction.
- **Risks/hotspots:**
  - Union-based per-type fields require strict `query_type` discipline across all call sites.
  - Perf counter limits and split-monitor logic must stay aligned with kernel limits/constants.
- **Study notes:**
  - Use this header as the map for interpreting query BO layouts and sync semantics during code tracing.

