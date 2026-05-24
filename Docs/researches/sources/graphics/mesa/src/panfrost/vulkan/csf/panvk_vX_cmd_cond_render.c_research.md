# Research: sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_cond_render.c

Source group: `group-021753-dd398be58db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_cmd_buffer.h`
- **Purpose:** Central CSF command-buffer contract for PanVK: shared structs, register ABI, sync/barrier abstractions, conditional rendering helpers, and per-arch utility inline functions.
- **Important symbols/config:** `panvk_cmd_buffer`, `panvk_cs_subqueue_context`, `panvk_cs_deps`, `panvk_cs_regs`, `panvk_cache_flush_info`, `panvk_cond_render_state`; arch gates like `PAN_ARCH >= 14` change framebuffer-layer state and register ranges.
- **Dependencies:** `cs_builder`/genxml, Vulkan command/sync headers, PanVK draw/dispatch/desc/push-constant/queue state, `u_trace`.
- **Integration role:** Used by nearly all CSF command-recording/submit code as the ABI between CPU-recorded CS and GPU-visible context memory.
- **Risks:** Layout/offset sensitivity (`offsetof` into GPU context), macro-heavy register permission model, many arch-specific paths, assert-only validation in hot helpers.
- **Study notes:** Track `relative_sync_point` lifecycle, `cs_update_*` register permission scopes, and `vk_stages_to_subqueue_mask` mapping when auditing barrier correctness.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_event.h`
- **Purpose:** Declares Vulkan event object wrapper for CSF backend.
- **Important symbols/config:** `struct panvk_event` with `syncobjs` backing memory; note for v10: one syncobj per subqueue due missing bitwise CS ops.
- **Dependencies:** Vulkan object base + PanVK mempool/private memory.
- **Integration role:** Event signaling/waiting infrastructure shared with queue/subqueue synchronization paths.
- **Risks:** Behavior differs by architecture (v10 special-case), so event semantics depend on syncobj layout assumptions.
- **Study notes:** Read event command implementations to see how `syncobjs` is indexed per subqueue.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_instr.h`
- **Purpose:** Instrumented wrappers around CS instructions to mark begin/end of typed work units.
- **Important symbols/config:** `enum panvk_instr_work_type`, `panvk_instr_end_args` union, `panvk_instr_begin_work/end_work/end_work_async`, macro-generated `panvk_instr_sync32/64_{add,wait}` helpers.
- **Dependencies:** `panvk_cmd_buffer.h`, `panvk_queue.h`, CS builder sync op APIs.
- **Integration role:** Called by dispatch/barrier/cmd-buffer code for tracing/telemetry and consistent async/sync work annotation.
- **Risks:** Union field/work-type mismatch is easy to introduce; async path overwrites `signal_slot` by design.
- **Study notes:** Compare per-arch `panvk_instr_*` implementation to confirm what metadata is consumed (trace, debug, perf, etc.).

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_queue.h`
- **Purpose:** Declares GPU queue and sparse bind queue structures/APIs for CSF backend.
- **Important symbols/config:** `panvk_subqueue_id`, `panvk_subqueue`, `panvk_gpu_queue`, `panvk_bind_queue`, tiler heap and render desc ringbuf descriptors.
- **Dependencies:** PanVK device + Vulkan queue core + genxml macros.
- **Integration role:** Shared queue-side state for submission paths (`gpu_queue_submit`, `bind_queue_submit`) and subqueue context/resource buffers.
- **Risks:** Multiple host/dev address pairs and private-memory lifetimes must stay consistent across create/destroy/reset.
- **Study notes:** Cross-reference with queue implementation files for ownership of `syncobj_handle`, trace buffers, and subqueue register-save memory.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_bind_queue.c`
- **Purpose:** Implements sparse binding submission on a dedicated bind queue via `DRM_IOCTL_PANTHOR_VM_BIND`.
- **Important symbols/config:** submit context structs, sync-op packing (`waits/signals/all`), VM bind op buffering/merging, sparse buffer/image bind walkers, blackhole mapping fallback, create/destroy/check-status entrypoints.
- **Dependencies:** Panthor DRM UAPI, `drmSyncobj*`, Vulkan DRM syncobj wrapper, PanVK sparse/image layout helpers.
- **Integration role:** `vk_queue.driver_submit` for bind queue; processes `vk_queue_submit` sparse bind payloads separately from command-stream queue.
- **Risks:** `panvk_bind_queue_submit_map_to_blackhole()` appears to early-return on success (`if (!ret) return ret;`), likely truncating multi-chunk mappings; sparse residency currently constrained (single-plane, interleaved-64k assertion); debug `force_sync` can hard-stall.
- **Study notes:** Validate sync attachment rules (waits consumed on first bind op, signals handled at tail) and VM bind op merge assumptions.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_buffer.c`
- **Purpose:** Core command-buffer lifecycle and synchronization plumbing: begin/end/reset/destroy, barrier dependency translation, secondary execution, CS builder init/finalization.
- **Important symbols/config:** `emit_tls`, `flush_sync_points`, `finish_cs`, `finish_queries`, `add_cs_deps`, `emit_barrier`, `CmdPipelineBarrier2`, `CmdExecuteCommands`, `cmd_buffer_ops`.
- **Dependencies:** Broad PanVK stack (descriptors, push constants, meta, tracing, pools), Vulkan sync helpers, CS builder/genxml.
- **Integration role:** Main orchestrator bridging Vulkan command semantics to CSF subqueue command streams and sync objects.
- **Risks:** Correctness depends on `relative_sync_point` accounting and scoreboard wait/signaling; cache flush policy is hand-encoded from Vulkan memory model assumptions; many spec constraints enforced via assertions.
- **Study notes:** Follow two-phase image barrier flow (`FIRST` then `AFTER_LAYOUT_TRANSITION`) and conditional-render inheritance writes to `cond_render_flag` during secondary execution.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_cond_render.c`
- **Purpose:** Implements `VK_EXT_conditional_rendering` begin/end commands for command-buffer state.
- **Important symbols/config:** `CmdBeginConditionalRendering2EXT`, `CmdEndConditionalRenderingEXT`, `cond_render.enabled/addr/exec_cond`, inverted flag mapping to `MALI_CS_CONDITION_EQUAL` vs `NEQUAL`.
- **Dependencies:** Command-buffer state + entrypoint wiring.
- **Integration role:** Supplies predicate state consumed by `panvk_cond_render(...)` wrappers in draw/dispatch command emission.
- **Risks:** Begin/end pairing is assert-guarded; no local fallback if misordered in non-assert builds.
- **Study notes:** Pair with header helper (`panvk_cond_render_begin/end`) and secondary inheritance path in `CmdExecuteCommands`.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_dispatch.c`
- **Purpose:** Records compute dispatch commands (direct and indirect), including descriptor prep, TLS/WLS setup, CS register programming, and completion sync signaling.
- **Important symbols/config:** `prepare_driver_set`, `cmd_dispatch_prepare_tls`, `cmd_dispatch`, `CmdDispatchBase`, `CmdDispatchIndirect`; uses `PANVK_COMPUTE_*` register slots and `calculate_task_axis_and_increment`.
- **Dependencies:** Compute descriptor/push-constant/meta helpers, CS builder tracing, device/physical props, instrumentation API.
- **Integration role:** Primary compute-subqueue emitter that advances sync seqnos and integrates conditional rendering and tracing.
- **Risks:** Indirect path avoids `run_compute_indirect` due hangs (stability > optimal scheduling); allocation failures can short-circuit dispatch emission paths; tight scratch-register reuse requires strict ordering discipline.
- **Study notes:** Trace dirty-state transitions (`compute_state_dirty`/`clear_dirty_after_dispatch`) and sync64 add/defer behavior across `PAN_ARCH` branches.

