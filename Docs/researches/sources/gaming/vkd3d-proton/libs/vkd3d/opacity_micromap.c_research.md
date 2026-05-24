# Research: sources/gaming/vkd3d-proton/libs/vkd3d/opacity_micromap.c

Source group: `group-018328-cb73144de3b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/meta.c`

- **Purpose**
  - Central “meta pipeline” subsystem for vkd3d-proton: creates, caches, and destroys internal Vulkan compute/graphics pipelines used to implement D3D12 operations (UAV clear, copy/resolve image, swapchain blit, queries, predicates, execute-indirect patching, DirectStorage helpers, sampler feedback, workgraph helpers).

- **Important symbols / configuration**
  - Generic builders: `vkd3d_meta_create_shader_module`, `vkd3d_meta_create_descriptor_set_layout`, `vkd3d_meta_create_pipeline_layout`, `vkd3d_meta_create_compute_pipeline`, `vkd3d_meta_create_graphics_pipeline`.
  - Descriptor-heap vs legacy split is pervasive (`use_heap`, `d3d12_device_use_descriptor_heap`), with descriptor-buffer flags (`VK_*_DESCRIPTOR_BUFFER_BIT_EXT`) when compatible.
  - Uses push-descriptor / heap mapping path (`vkd3d_meta_init_heap_mappings`) when pipeline layout is `VK_NULL_HANDLE`.
  - Per-feature init/cleanup blocks:
    - `clear_uav`, `copy_image`, `resolve_image`, `swapchain`, `query`, `predicate`, `execute_indirect`, `multi_dispatch_indirect`, `dstorage`, `sampler_feedback`, `workgraph`.
  - Pipeline creation is timeline-profiled via `vkd3d_queue_timeline_trace_register_pso_compile` / `...complete_pso_compile`.

- **Dependencies and integration role**
  - Depends on Vulkan device procs (`vk_procs`), SPIR-V blobs from `vkd3d_shaders.h`, device feature flags/extensions, pthread mutexes, and vkd3d dynamic array helpers.
  - Exposes “get pipeline” APIs used by command recording codepaths to retrieve/create cached pipelines keyed by format/aspect/view/sample/mode.
  - `vkd3d_meta_ops_init()` wires the entire subsystem during device init; `vkd3d_meta_ops_cleanup()` tears it down.

- **Risks / notable issues**
  - Mutex-leak risk on OOM in cache growth paths: `vkd3d_meta_get_copy_image_pipeline`, `vkd3d_meta_get_resolve_image_pipeline`, `vkd3d_meta_get_swapchain_pipeline` return `E_OUTOFMEMORY` without unlocking the held mutex.
  - `vkd3d_meta_get_execute_indirect_pipeline` does not check `vkd3d_array_reserve()` result before writing new entry.
  - Cache key comparisons use `memcmp` on full key structs; if caller leaves padding/uninitialized bits, cache misses or nondeterminism are possible.
  - Many fast paths rely on optional Vulkan features/extensions (stencil export, subgroup size control, descriptor buffer, NV decompression); behavior diverges across drivers.

- **Study notes**
  - Read in this order: generic pipeline builders -> one feature block (copy/resolve) -> global init/fail-label unwind.
  - Track dual-path design (heap vs legacy) and where `layout == VK_NULL_HANDLE` triggers descriptor-heap mapping behavior.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/meta_commands.c`

- **Purpose**
  - Implements D3D12 `ID3D12MetaCommand` support, currently for one meta command: DirectStorage (`IID_META_COMMAND_DSTORAGE`).
  - Handles enumeration of supported meta commands/parameters, COM object lifetime, creation-time validation, and execution dispatch.

- **Important symbols / configuration**
  - Static metadata table: `d3d12_meta_command_infos[]` with name, dirty states, parameter descriptors, create proc.
  - DirectStorage parameter schemas:
    - creation args: version/format/max_streams/flags.
    - execution args: input/output/control/scratch/status GPU VAs and sizes, stream count.
  - Support gate: `vkd3d_check_meta_command_support()` requires prebuilt dstorage pipelines from `meta_ops` and either NV decompression path or software gdeflate path.
  - Exec implementation: `d3d12_meta_command_exec_dstorage()` emits compute/indirect dispatch + barriers, with two branches:
    - `vkCmdDecompressMemoryIndirectCountNV` path.
    - fallback gdeflate compute path.

- **Dependencies and integration role**
  - Depends on `meta_ops.dstorage` pipelines created in `meta.c`, VA map lookup, command-list push-data helper, Vulkan sync/barrier calls.
  - Integrates into D3D12 command list execution via `meta_command->exec_proc`.

- **Risks / notable issues**
  - `GetRequiredParameterResourceSize` is stubbed (`returns 0`), which can diverge from app expectations.
  - Execution function trusts `parameter_data` layout; no size check there (assumed validated by higher layer).
  - Contains a documented “nonsense barrier” workaround for driver behavior; fragile across vendors/driver revisions.
  - `stream_count` is 64-bit but loops use `unsigned int i`; very large counts could misbehave.

- **Study notes**
  - Compare parameter descriptors with execution code to verify exact field usage and required UAV states.
  - Useful entry points for debugging support issues: `vkd3d_check_meta_command_support`, `d3d12_meta_command_create_dstorage`, `d3d12_meta_command_exec_dstorage`.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/opacity_micromap.c`

- **Purpose**
  - Translates D3D12 opacity micromap (OMM) build/copy/postbuild operations to Vulkan EXT/KHR micromap APIs.

- **Important symbols / configuration**
  - Flag translators:
    - `d3d12_build_flags_to_vk_ext`
    - `d3d12_build_flags_to_vk_khr`
  - Format translator: `d3d12_format_to_vk`.
  - Input conversion:
    - `vkd3d_opacity_micromap_convert_inputs_ext`
    - `vkd3d_opacity_micromap_convert_inputs_khr`
  - Postbuild emission:
    - `vkd3d_opacity_micromap_write_postbuild_info`
    - `vkd3d_opacity_micromap_emit_immediate_postbuild_info`
  - Copy path: `vkd3d_opacity_micromap_copy` with mode mapping in `convert_copy_mode`.

- **Dependencies and integration role**
  - Uses device mode switch `using_khr_opacity_micromap` to choose KHR-accel-structure query path vs EXT micromap query path.
  - Integrates with allocator query pool management and VA map resource lookup for destination buffers.
  - Emits explicit pipeline barriers to satisfy Vulkan visibility requirements where D3D12 implies looser usage.

- **Risks / notable issues**
  - Some D3D12 flags are intentionally ignored (e.g., `ALLOW_UPDATE`, `MINIMIZE_MEMORY`) due to Vulkan constraints; functional mismatch is logged only.
  - EXT path cannot provide `CURRENT_SIZE`; code writes zero.
  - Usage-array conversion assumes caller supplied sufficient `usages` storage for `NumOmmHistogramEntries`.
  - Unsupported copy/build modes fall back to `FIXME` + no-op behavior.

- **Study notes**
  - Key concept: this file is mostly semantic translation plus synchronization glue, not heavy algorithmic work.
  - Validate behavior under both EXT and KHR paths, especially postbuild info types.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/queue_timeline.c`

- **Purpose**
  - Optional queue timeline profiler that records queue submissions, waits/signals, PSO compilation, present blocking/waiting, and other events into Chrome-trace-style JSON.

- **Important symbols / configuration**
  - Enable via env `VKD3D_QUEUE_PROFILE` (output file path).
  - Optional absolute timestamps via `VKD3D_QUEUE_PROFILE_ABSOLUTE=1`.
  - Extra noisy events gated by config flag `QUEUE_PROFILE_EXTRA`.
  - Core API pattern: `register_*` returns cookie; `complete_*` writes event and frees slot.
  - Internal pool sizing: `NUM_ENTRIES (256 * 1024)` for preallocated trace state indices.

- **Dependencies and integration role**
  - Depends on pthread mutexes (`lock`, `ready_lock`), vkd3d timing/thread helpers, dynamic arrays, fence-worker timeline fields.
  - Consumed by submission/fence/present paths and by meta pipeline compilation instrumentation.

- **Risks / notable issues**
  - No obvious serialization around `fprintf()` from multiple callsites; potential interleaved/corrupted trace lines under concurrent writers.
  - `allocate_index()` increments `submit_count` even when allocation fails (index 0), so counters can drift.
  - Large runs can drop events if index pool exhausts (`ERR` + cookie 0).
  - File starts with `[` in init; closing bracket handling is not shown here (trace completeness depends on external finalize behavior).

- **Study notes**
  - Focus on lifecycle: init -> register/begin/end/complete -> flush instantaneous -> cleanup.
  - Debug timeline anomalies by checking lock-based timestamp clamping (`lock_end_cpu_ts`, `lock_end_gpu_ts`, `lock_end_event_ts`).

