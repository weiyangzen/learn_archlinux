# Research: sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_gpu_queue.c

Source group: `group-021755-da28d6f87767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_gpu_queue.c`

**Purpose**
- Core CSF GPU queue lifecycle and submit path for PanVK: create/destroy queue, create scheduling group/tiler heap, initialize subqueues, build submit batches, wire waits/signals, debug/trace processing, and device-lost checks.

**Important symbols / configuration**
- Buffer sizing/debug knobs:
  - `PANVK_DESC_TRACEBUF_SIZE`, `PANVK_CS_TRACEBUF_SIZE`
  - minimum/default constants (`MIN_*`, `DEFAULT_*`)
- Lifecycle:
  - `init_tiler` / `cleanup_tiler`
  - `create_group` / `destroy_group`
  - `init_queue` / `cleanup_queue`
  - `init_subqueue`, `finish_subqueue`, tracing init/finish helpers
- Submit orchestration:
  - `struct panvk_queue_submit` + stack storage struct
  - `panvk_queue_submit_init_*` stages (storage, utrace, req_resource, waits, cmdbufs, signals)
  - `panvk_queue_submit_ioctl`, `process_signals`, `process_debug`
  - exported `panvk_per_arch(gpu_queue_submit)`
- Queue entrypoints:
  - `panvk_per_arch(create_gpu_queue)`, `destroy_gpu_queue`, `gpu_queue_check_status`
- Priority mapping:
  - `get_panthor_group_priority()` maps Vulkan global priority to Panthor group priority.

**Dependencies**
- Kernel/DRM Panthor UAPI (`drm-uapi/panthor_drm.h`, `DRM_IOCTL_PANTHOR_*`, syncobj ioctls).
- CS builder/decode (`genxml/cs_builder.h`, `genxml/decode.h`), pandecode tracing.
- PanVK internals: command buffers, pools/private memory, tiler heap, utrace, queue/device structs.
- Vulkan sync abstraction (`vk_sync`, `vk_drm_syncobj`), util bit helpers.

**Integration role**
- Sits between Vulkan queue submit API and Panthor kernel submissions.
- Converts per-command-buffer CS streams into per-subqueue kernel `queue_submit` arrays.
- Injects synchronization submit nodes for waits/signals and optional force-sync debug behavior.
- Integrates u_trace timestamp/copy workflow into submission timeline and completion processing.
- Handles debug decode, trace dump, and fault detection by reading back CS context + group state.

**Risks / edge cases**
- Heavy reliance on `assert` for invariants (sizes, resource masks, trace bounds); production behavior depends on build mode.
- Manual resource cleanup across many failure paths; easy to leak or double-free if future edits break ordering.
- Trace/ringbuf guard-region assumptions are subtle (double-map vs guard page behavior differs by mode).
- Sync correctness depends on stage-mask→subqueue-mask conversion and synthetic sync-only submits.
- `force_sync` mode changes behavior (wait-all timeline sync + status checks), can hide timing-sensitive issues.
- Potential OOB trace writes are only caught via assertions and debug checks.

**Study notes**
- Follow the call chain: `create_gpu_queue` → `init_tiler/group/queue` → runtime `gpu_queue_submit` → `destroy_gpu_queue`.
- The submit builder is incremental: count first, allocate arrays, then append submit items in deterministic order.
- Resource request CS (`req_resource`) is injected only when command stream requires not-yet-requested resources.
- Utrace for reusable command buffers triggers clone CS generation; one-time submits avoid that clone path.
- `gpu_queue_check_status` combines per-subqueue CS error field + group state ioctl to declare device loss.

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_instr.c`

**Purpose**
- Thin instrumentation layer mapping high-level PanVK “work types” to u_trace begin/end tracepoints, including argument marshalling for barrier/render/dispatch/sync events.

**Important symbols / configuration**
- Public entrypoints:
  - `panvk_per_arch(panvk_instr_begin_work)`
  - `panvk_per_arch(panvk_instr_end_work)`
  - `panvk_per_arch(panvk_instr_end_work_async)`
- Work-type switch on `enum panvk_instr_work_type` with `UNREACHABLE` default.
- End helpers for structured args:
  - `panvk_instr_end_barrier`, `_cmdbuf`, `_render`, `_dispatch`, `_dispatch_indirect`, `_flush_cache`
  - sync variants `_sync32_add/_sync64_add/_sync32_wait/_sync64_wait`
- Register-capture marker:
  - uses `PANVK_UTRACE_CAPTURE_REGISTERS` sentinel in `u_trace_address.bo`.

**Dependencies**
- `panvk_instr.h` for enums/arg structs.
- `panvk_tracepoints.h` for `trace_begin_*` / `trace_end_*`.
- `panvk_utrace.h` for `panvk_utrace_cs_info` and utrace wiring.
- `cs_now()` async-op capture from CS builder domain.

**Integration role**
- Called by command emission paths to bracket GPU work units with trace events.
- Produces metadata consumed later by queue submit + utrace flush machinery (in `panvk_vX_gpu_queue.c`/`panvk_vX_utrace.c`).

**Risks / edge cases**
- Strong dependence on matching `work_type` and `args` union layout; mismatch can silently trace wrong fields.
- `assert(args->sync.val_regs.size == 1/2)` guards sync width assumptions only in assert-enabled builds.
- Caller contract matters: begin comment states dependencies should be waited before begin marker.

**Study notes**
- This file is intentionally minimal; most complexity is in downstream utrace record/capture callbacks.
- Async end variant is the functional core; sync end just forwards with `cs_now()`.

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_utrace.c`

**Purpose**
- Implements PanVK u_trace backend callbacks for CSF: timestamp writes, data/register capture, trace-buffer copying, clone-CS builder setup/teardown, and u_trace context memory management.

**Important symbols / configuration**
- Core command helpers:
  - `cmd_write_timestamp()` uses `cs_store_state(...MALI_CS_STATE_TIMESTAMP...)`
  - `cmd_copy_data()` copies GPU memory in chunks via scratch regs + LS wait
  - `cmd_store_regs()` captures register tuples to memory with scratch-register conflict avoidance
- u_trace callbacks:
  - `panvk_utrace_record_ts`
  - `panvk_utrace_capture_data`
  - `panvk_per_arch(utrace_copy_buffer)`
- Context lifecycle:
  - `panvk_per_arch(utrace_context_init/fini)`
  - clone heap size from `PANVK_UTRACE_CLONE_MEM_SIZE` (`get_utrace_clone_mem_size()`)
  - `util_vma_heap` guarded by `copy_buf_heap_lock`
- Clone CS builder helpers:
  - `panvk_per_arch(utrace_clone_init_builder)`
  - `panvk_per_arch(utrace_clone_finish_builder)` (flush + wait + `cs_end`)

**Dependencies**
- `u_trace` context/callback framework.
- CS builder ISA helpers and scoreboard slots (`SB_ID(DEFERRED_SYNC)`, `SB_ID(LS)`, `SB_ID(IMM_FLUSH)`).
- PanVK device/cmd buffer/utrace buffer allocators and private BO APIs.
- Panthor CS interface properties for builder register counts.

**Integration role**
- Provides the backend used by instrumentation events and queue-submit utrace flushing.
- Bridges abstract trace operations to concrete GPU command stream instructions.
- Supports command-buffer reuse by enabling trace cloning/copy flows.

**Risks / edge cases**
- Scratch register pressure/conflicts: comments acknowledge potential overwrite hazards without dedicated registers.
- `cmd_store_regs()` fallback asserts if no safe scratch pair exists.
- Copy loop chunking assumes alignment and bounded offsets; guarded by asserts.
- Uses sentinel pointer values (`PANVK_UTRACE_CAPTURE_REGISTERS`) to switch capture mode, so misuse would be subtle.
- Heap size is runtime-tunable; too small clone heap can cause allocation pressure/failures.

**Study notes**
- Timestamp path intentionally “abuses” deferred sync slot for ordering, then capture helpers optionally wait on it.
- Register capture and memory copy share one API (`capture_data`) differentiated by sentinel source marker.
- Clone builder finish explicitly flushes caches and waits before ending stream, important for timestamp/data visibility.

