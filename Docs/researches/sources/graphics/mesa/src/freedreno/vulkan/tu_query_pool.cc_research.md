# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_query_pool.cc

Source group: `group-020961-85f09ca723d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_query_pool.cc`

- **Purpose**
  - Full Vulkan query-pool implementation for Turnip: create/destroy/reset pools, begin/end queries, timestamp writes, CPU/GPU result readback, performance query enumeration/pass-count, and AS property query writes.
- **Important symbols/config**
  - Slot layouts: `query_slot`, `occlusion_query_slot`, `pipeline_stat_query_slot`, `primitive_query_slot`, `perf_query_raw_slot`, `primitives_generated_query_slot`, `accel_struct_slot`.
  - Addressing macros (`query_iova`, `query_result_iova`, `perf_query_*_iova/addr`) define on-BO ABI for every query type.
  - Perf mode split: `TU_PERF_QUERY_TYPE_RAW` vs `TU_PERF_QUERY_TYPE_DERIVED` (`is_perf_query_raw/derived`), selected in `tu_CreateQueryPool` based on `TU_DEBUG(PERFCRAW)`.
  - Chip-specialized templates (`template <chip CHIP>`) drive packet differences (A6xx/A7xx/A8xx behavior, barriers, predicates).
  - `STAT_COUNT` and `statistics_index()` map Vulkan pipeline-stat bits to RBBM pipestat register offsets.
- **Dependencies**
  - Uses Freedreno perf-counter metadata (`fd_perfcntrs`, `fd_derived_counters`, `fd_generate_derived_counter_collection`) and counter derivation callbacks.
  - Deeply tied to command-stream emit layer (`tu_cs_emit_pkt*`, `CP_*` packets, `tu_emit_event_write`, `tu_emit_cache_flush`).
  - Uses device/cmd buffer state tracking (`cmdbuf->state.*`) for renderpass, multiview, primitive-counter nesting, predicates.
  - Integrates with RMV via `TU_RMV(query_pool_create, ...)`.
- **Integration role**
  - Core query backend consumed by Vulkan entrypoints: `tu_GetQueryPoolResults`, `tu_CmdCopyQueryPoolResults`, `tu_CmdResetQueryPool`, `tu_ResetQueryPool`, `tu_CmdBegin/EndQueryIndexedEXT`, `tu_CmdWriteTimestamp2`, `tu_CmdWriteAccelerationStructuresPropertiesKHR`.
  - Perf raw queries rely on queue submit-time pass-selection CS prepended by queue code (`perfcntrs_pass_cs_entries` path in `tu_queue.cc`).
- **Risks / edge cases**
  - CPU wait path is busy-poll with fixed timeout (`WAIT_TIMEOUT`), explicitly TODO to use scheduler-friendly wait ioctl.
  - Raw perf counter reservation for CP group is heuristic (`perfcntr_reserved_counters` TODO robustness).
  - Multiple hardware-specific workarounds (ZPASS_DONE pairing, A7xx preemption scope, CCU invalidation); regressions likely if state tracking diverges.
  - Performance query copy is disallowed (`allowCommandBufferQueryCopies is false`), so callers must use host read path.
- **Study notes**
  - First read these flows end-to-end: `tu_CreateQueryPool` -> `emit_begin_*`/`emit_end_*` -> `get_query_pool_results`.
  - Pay attention to nested primitive-counter logic (`emit_stop_primitive_ctrs`) and multiview behavior (`handle_multiview_queries`) for spec compliance.
  - Derived perf path stores per-enabled-hw-counter deltas, then computes requested counters at host read time.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_query_pool.h`

- **Purpose**
  - Declares Turnip query-pool object model and perf-query mode metadata.
- **Important symbols/config**
  - `enum tu_perf_query_type`: `NONE`, `RAW`, `DERIVED`.
  - `tu_perf_query_raw_data`: maps app counter index to `(gid,cid,cntr_reg,pass,app_idx)`.
  - `tu_perf_query_raw` and `tu_perf_query_derived` use flexible-array tails (`data[0]`, `collection[0]`) allocated via extra pool size.
  - `struct tu_query_pool`: embeds `vk_query_pool`, BO pointer, query stride/size, and perf union.
- **Dependencies**
  - Depends on Vulkan common/query headers and Freedreno perf-counter types referenced from C++ implementation.
- **Integration role**
  - Shared ABI between query creation, CS emission, and result collection code.
- **Risks / edge cases**
  - Flexible-array lifetime/size correctness depends on exact allocation math in `tu_CreateQueryPool`.
- **Study notes**
  - Correlate fields here with slot-size/pool-size arithmetic in `tu_query_pool.cc`.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_queue.cc`

- **Purpose**
  - Queue submission orchestration: sparse binds, normal command submission, pre-submit patching, trace/dump integration, and kernel submit invocation.
- **Important symbols/config**
  - `tu_get_submitqueue_priority()` maps Vulkan global priority to kernel queue priority range.
  - `resolve_vis_stream_patchpoints()` patches visibility-stream addresses per submit; supports SIMULTANEOUS_USE via GPU-side patch CS and reusable fence-backed CS pool (`get_vis_stream_patchpoint_cs`).
  - `resolve_cb_control_patchpoints()` back-patches command-buffer control points for concurrent-binning behavior across command buffers.
  - `queue_submit()` handles dynamic cmdbuf insertion, optional perf pass preamble (`perf_pass_index`), trace copy CS insertion, autotune CS append, FD_RD dumping, and final `tu_queue_submit`.
- **Dependencies**
  - Uses command buffer internals (`tu_cmd_buffer` state/patchpoint dynarrays), BO/suballoc infra, tracing (`u_trace`), autotuner, FD_RD dump, and kernel submit helpers.
- **Integration role**
  - Central execution path where per-cmdbuf recorded CS entries are assembled into one submit; also where perf query raw pass-selection CS is injected before command buffers.
- **Risks / edge cases**
  - Early return after `tu_insert_dynamic_cmdbufs` failure occurs under `submit_mutex` without visible unlock in this snippet (worth verifying surrounding code paths).
  - SIMULTANEOUS_USE patching trades simplicity for extra GPU writes/fence bookkeeping; lifetime bugs here can cause stale patchpoints.
  - CB patching intentionally treats SIMULTANEOUS_USE buffers as barriers, potentially reducing optimization.
- **Study notes**
  - Follow submission assembly order carefully: perf-pass CS -> cmdbuf CS -> optional trace copy CS -> autotune CS.
  - `render_pass_idx` drives visibility-stream slot rotation across submits; useful when debugging binning/GMEM issues.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_queue.h`

- **Purpose**
  - Declares queue type and queue object state used by submission and sync paths.
- **Important symbols/config**
  - `enum tu_queue_type`: `TU_QUEUE_GFX`, `TU_QUEUE_SPARSE`.
  - `struct tu_queue` fields: kernel queue IDs, priority, sparse/gfx syncobjs+timepoints, `render_pass_idx`, and last submission fence fd/value.
  - API surface: `tu_queue_init`, `tu_queue_finish`.
- **Dependencies**
  - Built on common Turnip/Vulkan queue base (`vk_queue`).
- **Integration role**
  - Shared state container between queue init, submit code, DRM/KGSL backend queue management, and timeline signaling.
- **Risks / edge cases**
  - Sparse/gfx dual-sync fields imply careful cross-queue synchronization requirements outside this header.
- **Study notes**
  - Pair with `tu_queue.cc` and kernel backend (`tu_knl*`) to understand fence/syncobj lifecycles.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_rmv.cc`

- **Purpose**
  - Emits RMV (Radeon Memory Visualizer-style) memory/resource trace tokens for Turnip objects and allocations.
- **Important symbols/config**
  - `tu_memory_trace_init/finish` wires RMV capture into device lifecycle; sets `device->vk.capture_trace`.
  - Token helpers (`tu_rmv_emit_*_locked`) centralize bind/map/page-table event emission under `token_mtx`.
  - Resource loggers cover heaps, BO alloc/free/map, buffers/images, cmd allocator BOs, query pools, descriptor pools, pipelines, events, internal resources, names, and destroys.
  - `tu_rmv_fill_device_info` populates coarse device memory/clock metadata and device name including chip-id.
- **Dependencies**
  - Uses Vulkan RMV common layer (`vk_rmv_*`) and many Turnip object types (`tu_bo`, `tu_buffer`, `tu_image`, `tu_query_pool`, etc.).
- **Integration role**
  - Observability layer, activated by `memory_trace_data.is_enabled`; consumed via `TU_RMV(...)` callsites in resource creation/destruction code.
- **Risks / edge cases**
  - Several TODO placeholders mean metadata fidelity is partial (VRAM characterization, image metadata, pipeline hash, sparse reporting).
  - Locking discipline is explicit and critical; missing lock around any new token path could corrupt trace stream.
- **Study notes**
  - Check which resources are intentionally filtered (e.g., only select query types logged as `QUERY_HEAP`).
  - Correlate token emission ordering with real object lifetime to debug tooling mismatches.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_rmv.h`

- **Purpose**
  - Declares RMV tracing entrypoints and the lightweight gating macro.
- **Important symbols/config**
  - `TU_RMV(func, device, ...)` macro conditionally dispatches `tu_rmv_log_*` only when tracing enabled.
  - Function declarations mirror all resource lifecycle hooks implemented in `tu_rmv.cc`.
- **Dependencies**
  - Depends on RMV common definitions (`rmv/vk_rmv_common.h`) and Turnip common types.
- **Integration role**
  - Public tracing hook surface used across driver modules without paying runtime cost when disabled.
- **Risks / edge cases**
  - Macro-based indirection requires strict naming consistency (`tu_rmv_log_<func>`).
- **Study notes**
  - Search `TU_RMV(` callsites to map current trace coverage and gaps.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_sampler.cc`

- **Purpose**
  - Vulkan sampler object creation/destruction and hardware descriptor packing for A6xx/A8xx.
- **Important symbols/config**
  - `tu_CreateSampler` allocates `tu_sampler`, resolves optional YCbCr conversion, computes anisotropy/lod/filter/wrap fields, and packs `descriptor[4]`.
  - Border color handling:
    - Custom colors allocate from `device->custom_border_color` bitset and pack into global border-color table.
    - Built-in colors can use fast-border-color path when format policy allows.
  - Chip split: A8xx uses `A8XX_TEX_SAMP_*`; older uses `A6XX_TEX_SAMP_*`; reduction/chroma bits differ placement.
  - `tu_DestroySampler` frees custom border-color slot back to bitset when needed.
- **Dependencies**
  - Uses Vulkan sampler helpers (`vk_sampler_create/destroy`, border color helpers), device global BO map, and packing helpers (`tu6_pack_border_color`, `tu6_tex_filter/wrap`).
- **Integration role**
  - Produces sampler descriptors consumed by descriptor-set/pipeline binding paths.
- **Risks / edge cases**
  - Custom border-color slot management relies on bitset correctness and lock coverage; TODO comment notes lock concern near destroy path.
  - Special-case for `VK_FORMAT_D24_UNORM_S8_UINT` with stencil sampling and `use_z24uint_s8uint` is subtle and format-dependent.
- **Study notes**
  - Verify descriptor bitfields against XML/register headers for target chip generation when debugging sampling artifacts.
  - Check interaction with `customBorderColorWithoutFormat` behavior noted in comments.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_sampler.h`

- **Purpose**
  - Declares Turnip sampler object wrapper.
- **Important symbols/config**
  - `struct tu_sampler` = `vk_sampler` base + packed hardware sampler descriptor dwords (`A6XX_TEX_SAMP_DWORDS`).
  - Non-dispatch handle cast macro for `VkSampler`.
- **Dependencies**
  - Vulkan sampler and YCbCr conversion headers.
- **Integration role**
  - Minimal data carrier between Vulkan object layer and command emission/binding logic.
- **Risks / edge cases**
  - Descriptor size constant is architecture-defined; mismatch would break ABI with emit/bind code.
- **Study notes**
  - Keep this in sync with packing logic in `tu_sampler.cc` and descriptor upload paths.

