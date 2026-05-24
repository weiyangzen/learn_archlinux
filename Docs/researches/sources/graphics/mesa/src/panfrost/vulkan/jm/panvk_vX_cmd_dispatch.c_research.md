# Research: sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_dispatch.c

Source group: `group-021757-ee1125c4db69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_cmd_buffer.h`
- **Purpose**: Core JM command-buffer data model and per-arch entrypoint declarations.
- **Important symbols/config**:
  - `struct panvk_batch`: per-batch job chains (`vtc_jc`, `frag_jc`), framebuffer descriptor state, tiler context/template, TLS/WLS bookkeeping, event ops, issued flag.
  - `struct panvk_cmd_buffer`: Vulkan base object + descriptor/varying/TLS pools + batch list + push descriptor-set list + graphics/compute/push-constant state.
  - `panvk_cmd_buffer_obj_list_*` macros: move per-cmdbuf object lists back to command-pool-owned lists on reset/destroy.
  - `panvk_cmd_get_desc_state()`: bind-point switch for graphics vs compute descriptor state.
- **Dependencies**: Vulkan runtime `vk_command_buffer`, Panfrost job-chain/types (`pan_jc.h`), memory pools, descriptor state, shader objects, util list/dynarray.
- **Integration role**: Contract shared by draw/dispatch/event/query/queue submission code; central lifetime/state carrier.
- **Risks**: Strong reliance on `assert` for unsupported bind points and invariants; fixed-size BO slots in batch FB state (`MAX_RTS + 2`) requires correct upstream accounting.
- **Study notes**: Track how `cur_batch`, `batches`, and pool allocators interplay with queue submission and reset paths.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_event.h`
- **Purpose**: Vulkan event wrapper for JM backend.
- **Important symbols/config**:
  - `struct panvk_event { vk_object_base base; uint32_t syncobj; }`
  - Handle-cast macro for `VkEvent`.
- **Dependencies**: Vulkan object framework (`vk_object.h`), DRM syncobj handle storage.
- **Integration role**: Used by command-event recording (`event_ops`) and queue/event ioctl paths.
- **Risks**: Thin wrapper; correctness depends entirely on external syncobj lifecycle and queue logic.
- **Study notes**: Pair with `panvk_vX_event.c` and queue submit event signaling/wait flow.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_queue.h`
- **Purpose**: Queue object definition and queue backend API split (GPU queue vs bind queue).
- **Important symbols/config**:
  - `struct panvk_gpu_queue { vk_queue vk; uint32_t sync; }`
  - Per-arch create/destroy/submit/status prototypes for both GPU and bind queues.
- **Dependencies**: `panvk_device`, Vulkan queue runtime.
- **Integration role**: Public JM queue interface consumed by device initialization and queue entrypoints.
- **Risks**: Bind queue API exists but may be backend-incomplete (see stub file).
- **Study notes**: Distinguish “execution queue” (implemented) from “bind queue” (currently stubbed).

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_bind_queue.c`
- **Purpose**: Placeholder bind-queue backend.
- **Important symbols/config**:
  - `create_bind_queue()` returns `VK_ERROR_INITIALIZATION_FAILED`.
  - `destroy_bind_queue()`, `bind_queue_submit()`, `bind_queue_check_status()` are `UNREACHABLE`.
- **Dependencies**: Queue API header only.
- **Integration role**: Explicitly marks bind-queue path as unsupported/unimplemented on this backend.
- **Risks**: Any accidental runtime route into bind queue will hard-fail/assert.
- **Study notes**: Treat as feature gap; search callsites to ensure bind queue is not exposed unintentionally.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_buffer.c`
- **Purpose**: Command buffer lifecycle, batch open/close, framebuffer/TLS/tiler allocation, command-buffer ops.
- **Important symbols/config**:
  - `cmd_close_batch()`: drops empty batches, inserts null job for sync-only batches, allocates TLS/WLS memory, emits FB descriptors + fragment jobs per layer/view mask.
  - `cmd_alloc_fb_desc()`, `cmd_alloc_tls_desc()`, `cmd_prepare_tiler_context()`.
  - Vulkan entrypoints: `BeginCommandBuffer`, `EndCommandBuffer`, `CmdPipelineBarrier2`.
  - Pool init defaults: desc WB mmap prealloc, TLS/varying NO_MMAP non-prealloc, slab 64 KiB.
- **Dependencies**: pan_encoder/genxml packers, render state, frame shader helper, pool/BO allocators, physical device props, command-pool integration.
- **Integration role**: Owns high-level recording boundaries and per-batch resource materialization used by draw/dispatch/query/event code.
- **Risks**:
  - Barrier strategy is coarse (batch split) and intentionally TODO for finer cache flush jobs.
  - Several hard asserts for sample-count/provoking-vertex consistency.
  - `cmd_close_batch()` is `void`; internal failures can only short-circuit locally, not return error directly.
- **Study notes**: Follow `needs_load/needs_store`, `view_mask`, and tiler context reuse to understand render-pass suspension/resume behavior.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_dispatch.c`
- **Purpose**: Compute dispatch recording for direct and indirect paths.
- **Important symbols/config**:
  - `cmd_dispatch_prepare_tls()`: computes TLS/WLS sizes/instances from shader + grid.
  - `cmd_dispatch()`: batch open/close around dispatch; prepares push descs, dyn SSBOS, sysvals/push uniforms; emits compute job and optional copy-desc helper job.
  - Indirect path uses precompiled helper (`panlib_indirect_dispatch`) and sysval address patching.
- **Dependencies**: compute shader variants, descriptor-table prep, precompiled helper context, JC dependency graph.
- **Integration role**: Converts `CmdDispatchBase`/`CmdDispatchIndirect` into Mali compute jobs with descriptor-copy and indirect-helper synchronization.
- **Risks**:
  - Heavy state-dirty dependency; wrong dirty tracking could skip required descriptor updates.
  - OOM/failure handling returns early, potentially leaving partially prepared batch state.
- **Study notes**: Job dependency order is critical: indirect-helper and copy-desc jobs gate the final compute start.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_draw.c`
- **Purpose**: Full graphics draw path (direct + indirect), state preparation, descriptor/varying setup, and vertex/tiler/IDVS job emission.
- **Important symbols/config**:
  - `struct panvk_draw_data`: per-draw assembled payload (invocation, descriptor addresses, jobs, indirect helper metadata).
  - FS RSD synthesis in `panvk_draw_prepare_fs_rsd()` from many dynamic/static dirty flags.
  - Attribute/varying descriptor emission includes indirect-patching metadata (`libpan_draw_helper_*`).
  - Job builders: vertex job, tiler job, IDVS job, copy-desc jobs, per-layer loop with `view_mask`.
  - Indirect draws use precompiled helper kernels and index min/max prepass; drawCount hard-asserted to `1`.
- **Dependencies**: shader variants/linking, render state, precomp helpers, pan encoder/job-chain, descriptor state, meta helpers.
- **Integration role**: Main bridge from Vulkan draw commands to Mali JM job streams and per-layer render execution.
- **Risks**:
  - Large complexity + many asserts (topology/index/drawCount assumptions).
  - `panvk_draw_prepare_attributes()` ignores `VkResult` from `panvk_draw_prepare_vs_attribs()` (potential silent OOM propagation issue).
  - Frequent batch splitting thresholds (job-id limits / indirect >~5k jobs) can affect perf and memory behavior.
- **Study notes**: Read in order: `prepare_draw()` → `panvk_cmd_draw()`/`panvk_cmd_draw_indirect()`; then inspect descriptor-copy dependency wiring.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_event.c`
- **Purpose**: Records Vulkan event set/reset/wait semantics as batch-level operations.
- **Important symbols/config**:
  - `panvk_add_set_event_operation()` and `panvk_add_wait_event_operation()` manipulate batch boundaries to preserve ordering.
  - Entry points: `CmdSetEvent2`, `CmdResetEvent2`, `CmdWaitEvents2`.
  - `CmdWaitEvents2` also executes image layout transitions from dependency infos.
- **Dependencies**: `panvk_cmd_buffer` batch/event-op storage, event object, image layout transition helper.
- **Integration role**: Defers actual syncobj waits/signals/resets to queue submission (`event_ops` consumption).
- **Risks**: Coarse batch close/open strategy may increase batch fragmentation; explicit render-pass restrictions via asserts.
- **Study notes**: Pair with `panvk_vX_gpu_queue.c` (`panvk_add_wait_event_syncobjs`/`panvk_signal_event_syncobjs`) for full behavior.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_precomp.c`
- **Purpose**: Generic launcher for precompiled helper compute shaders (panlib kernels).
- **Important symbols/config**:
  - `dispatch_precomp()`: validates supported JM barrier flags, ensures open batch, fetches cached shader by enum index, builds push-uniform/sysval blob, allocates compute job, sets TLS via dispatch helper, adds JC job with local/global deps.
- **Dependencies**: precomp cache, bifrost precompiled-kernel helpers, command allocators, dispatch TLS prep.
- **Integration role**: Shared low-level path used by indirect draw/dispatch/query helper kernels.
- **Risks**: Assert-heavy (unsupported barrier, missing shader, allocation expectations) rather than graceful runtime fallback.
- **Study notes**: Understand `panlib_precomp_grid.jm` dependency fields; they map directly to JC deps here.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_cmd_query.c`
- **Purpose**: Query command support (mainly occlusion) plus query result reset/copy helpers.
- **Important symbols/config**:
  - NIR helpers for address math.
  - `panvk_emit_write_job()` for immediate write-value jobs.
  - `CmdResetQueryPool` via precompiled clear kernel.
  - `CmdBeginQueryIndexedEXT`/`CmdEndQueryIndexedEXT`: toggle occlusion mode in gfx state, clear reports, mark availability.
  - `CmdCopyQueryPoolResults` via precompiled copy kernel.
  - `CmdWriteTimestamp2` is stubbed.
- **Dependencies**: query-pool memory layout, precompiled helper kernels, command batches, gfx dirty state bits.
- **Integration role**: Blends graphics-state-side occlusion query tracking with compute/meta query memory operations.
- **Risks**:
  - Timestamp queries unimplemented (`panvk_stub`).
  - Sync handling relies on batch close/open conventions; edge cases may be subtle.
- **Study notes**: Focus on how “available” bits are written and when explicit close is used for WAIT semantics.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_event.c`
- **Purpose**: Vulkan event object API backed by DRM syncobj ioctls.
- **Important symbols/config**:
  - `CreateEvent`/`DestroyEvent`: syncobj create/destroy.
  - `GetEventStatus`: zero-timeout `DRM_IOCTL_SYNCOBJ_WAIT` with `WAIT_FOR_SUBMIT`.
  - `SetEvent`/`ResetEvent`: signal/reset syncobj directly.
- **Dependencies**: device DRM fd + pan_kmod ioctl wrapper, Vulkan object allocator.
- **Integration role**: Host-side event state operations that complement command-buffer event ops and queue-time sync transfers.
- **Risks**:
  - Error mapping is simplistic (e.g., create failure mapped to host OOM).
  - Unexpected ioctl errors hit asserts and limited recovery paths.
- **Study notes**: Compare host `SetEvent` behavior with queue-side event signaling transfer semantics.

## `sources/graphics/mesa/src/panfrost/vulkan/jm/panvk_vX_gpu_queue.c`
- **Purpose**: JM queue submission engine: submit command-buffer batches to kernel, wire semaphores/events, and manage queue syncobj.
- **Important symbols/config**:
  - `panvk_queue_submit_batch()`: optional batch re-issue reset, map-sync flush, VTC submit then FRAG submit (with dependency), debug trace/sync decode paths.
  - Event integration: `panvk_add_wait_event_syncobjs()` adds wait fences; `panvk_signal_event_syncobjs()` handles set/reset after submit.
  - `gpu_queue_submit()`: gathers BO handles from pools + FB/blit/tiler/sample position, deduplicates, builds in-fence list from queue sync + waits + event waits.
  - Queue lifecycle: `create_gpu_queue()` uses signaled syncobj; `QueueWaitIdle()` waits queue syncobj.
- **Dependencies**: DRM panfrost submit ioctls, syncobj helpers, cmd-buffer batch/job storage, BO pools, debug pandecode stack.
- **Integration role**: Final execution stage connecting recorded batches to GPU and external Vulkan sync primitives.
- **Risks**:
  - Many ioctls guarded by asserts; limited graceful failure paths.
  - Runtime-sized stack arrays (`bos`, `in_fences`) and O(n²) BO dedup may stress extreme workloads.
  - `gpu_queue_check_status()` currently always `VK_SUCCESS`.
- **Study notes**: End-to-end sync flow is: submit waits (semaphores/event waits) → batch jobs execute → queue sync updated → signals/events propagated via syncobj transfer/reset.

