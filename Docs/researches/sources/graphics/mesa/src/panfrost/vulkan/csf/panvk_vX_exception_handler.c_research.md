# Research: sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_exception_handler.c

Source group: `group-021754-1a5b0d6add38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_draw.c`

- **Purpose**: Core CSF graphics draw path for PanVK: prepares per-draw state (VS/FS resources, descriptors, DCD/DS/blend/viewport), emits IDVS/RUN_FRAGMENT jobs, manages render context (tiler + FBDs), and closes render passes.
- **Important symbols/configuration**:
  - Draw context init/cleanup for `PAN_ARCH < 14`: generated helper CS function to patch provoking-vertex bits in FBDs.
  - State prep chain: `prepare_draw()` -> `prepare_{blend,push_uniforms,vs,fs,ds,dcd,oq,vp}`.
  - Render descriptors: `get_tiler_desc()`, `get_fb_descs()`, ring-buffer path for `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT`.
  - Provoking vertex late patching: `set_provoking_vertex_mode()`, `maybe_set_tds_provoking_vertex`, `maybe_set_fbds_provoking_vertex`.
  - Arch forks: large `#if PAN_ARCH >= 12/13/14` differences (viewport registers, fragment state model, IR TODO on v14, SPD selection).
- **Dependencies**:
  - Heavy use of CS builder (`cs_*`), descriptor packing (`pan_pack`, `pan_emit_fb_desc`), shader metadata (`panvk_shader_variant`), render layout (`pan_fb_layout`), and query/meta/precomp helpers.
  - Uses subqueue context fields extensively (`render.desc_ringbuf`, `render.oq_chain`, syncobjs, tiler OOM context).
- **Integration role**:
  - Central bridge between Vulkan dynamic state and Mali CSF register programming.
  - Coordinates VT/fragment/compute subqueues via explicit sync and scoreboard usage.
  - Couples with query/event/exception-handler code via OQ chains, timestamp deferrals, and OOM handler setup.
- **Risks**:
  - Very high complexity with many dirty-bit conditions; easy regression in partial-state updates.
  - Arch-conditional divergence can hide bugs (notably v14 TODO paths and different fragment programming model).
  - Simultaneous-use descriptor ring logic is correctness-critical (reserve/move/release accounting).
  - Late provoking-vertex patching relies on “maybe patch” sites being present/consistent.
- **Study notes**:
  - Trace call order from `CmdDraw*` -> `panvk_cmd_draw(_indirect)` -> `prepare_draw()` -> submit loops.
  - Map state dirtiness predicates to register writes to reason about missing updates.
  - Read together with exception handler and query files to understand end-of-render synchronization/cleanup.

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_event.c`

- **Purpose**: Implements Vulkan event commands (`CmdSetEvent2`, `CmdResetEvent2`, `CmdWaitEvents2`) using CS sync objects per subqueue.
- **Important symbols/configuration**:
  - Reuses barrier dependency analysis via `add_cs_deps()`.
  - Event state is `panvk_cs_sync32.seqno` per subqueue (`0` reset, `1` set).
  - `cmd_wait_event()` optionally performs image layout transitions then emits post-transition barriers.
- **Dependencies**:
  - `panvk_event` memory (`event->syncobjs`), CS builder sync ops (`cs_sync32_set`, `panvk_instr_sync32_wait`), barrier emission (`emit_barrier`), and layout transition helper.
- **Integration role**:
  - Converts Vulkan stage/access dependency semantics into per-subqueue scoreboard/cache/sync operations.
  - Ensures waits and transitions compose with command-buffer barrier model.
- **Risks**:
  - Correctness depends on accurate `add_cs_deps()` mapping of stages to subqueues/scoreboards.
  - Reset/set paths branch on current seqno with `cs_match`; stale visibility would break event semantics.
- **Study notes**:
  - Compare event semantics here with query sync semantics (`seqno` protocol is similar but usage differs).
  - Pay attention to `needs_fb_barrier` assertions (illegal mid-render behavior constraints).

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_precomp.c`

- **Purpose**: Dispatches precompiled compute kernels (panlib programs) from command buffers, including push uniform/sysval setup and optional CSF sync/wait barriers.
- **Important symbols/configuration**:
  - Entry: `dispatch_precomp(...)`.
  - Pulls shader variant from precomp cache by `libpan_shaders_program`.
  - Builds push-uniform block with `bifrost_precompiled_kernel_sysvals`.
  - Supports `PANLIB_BARRIER_CSF_SYNC` or `PANLIB_BARRIER_CSF_WAIT` (mutually exclusive).
  - Dynamic grid mode patches `num_work_groups` sysvals directly into FAU memory.
- **Dependencies**:
  - Precomp cache, TLS prep (`cmd_dispatch_prepare_tls`), compute tracing/run op, task axis/increment helpers.
  - Hardware generation differences for sync/wait implementation (`PAN_ARCH >= 11` vs older scoreboard iteration).
- **Integration role**:
  - Shared utility path used by higher-level features (e.g., query helper kernels).
  - Standardizes compute-job emission in CSF style.
- **Risks**:
  - Dynamic-count path mutates push uniforms after allocation; ordering/flush correctness is critical.
  - Barrier misuse would create subtle cross-subqueue hazards.
- **Study notes**:
  - Track register conventions (`PANVK_PRECOMP_*`) and how they map to compute staging registers.
  - Cross-check with callers in query code to understand synchronization assumptions.

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_cmd_query.c`

- **Purpose**: Implements query lifecycle for occlusion, primitives-generated, and timestamps: reset, begin/end/write, and result copy.
- **Important symbols/configuration**:
  - Query availability encoded via `panvk_cs_sync32` (seqno protocol documented in-file).
  - Subqueue routing: occlusion -> fragment, prims-generated -> compute; timestamp spans subqueues.
  - Batch helpers: `reset_queries_batch()`, `copy_result_batch()`.
  - Timestamp path has two-phase copy via intermediate buffer + precompiled kernel (`panlib_copy_ts_query_result_struct`).
  - Deferred timestamp handling for in-renderpass fragment-stage writes (`ts_chain` / `ts_done_chain`).
- **Dependencies**:
  - Draw path hooks (`update_prims_generated_query`, end-render deferred handling), precomp dispatch, barrier emission, queue/stage mapping utilities.
- **Integration role**:
  - Connects Vulkan query semantics with CSF asynchronous execution model and per-subqueue timestamps.
  - Ensures availability/result visibility through explicit cache flush and deferred sync signaling.
- **Risks**:
  - Timestamp logic is intricate (stage->subqueue mask, deferred writes, multiview expansion).
  - Copy/reset batching relies on scratch register sizing and stride limits; edge conditions are easy to miss.
  - Consistency between direct draw updates and indirect/precomp updates for primitives-generated queries is delicate.
- **Study notes**:
  - Start with documented state machine comment; then trace each API command against it.
  - Verify how `SB_ID(LS)/DEFERRED_SYNC/DEFERRED_FLUSH` are used to enforce ordering.

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_event.c`

- **Purpose**: Event object lifecycle and host-side event state operations (`Create/Destroy/Get/Set/ResetEvent`).
- **Important symbols/configuration**:
  - Event stores an array of `panvk_cs_sync32` for all subqueues, allocated from RW non-cached mempool.
  - `GetEventStatus` returns set only if all subqueue seqnos are non-zero.
- **Dependencies**:
  - Device mempool allocator, private memory read/write helpers, Vulkan object allocation/free helpers.
- **Integration role**:
  - Provides storage/backend used by `CmdSetEvent2/CmdResetEvent2/CmdWaitEvents2`.
- **Risks**:
  - Coherency/readback correctness depends on `panvk_priv_mem_*` helpers.
  - Semantics require all subqueues participating; partial updates must not leak.
- **Study notes**:
  - Read alongside `cmd_event.c` to see host and command-buffer event paths share the same syncobj format.

---

## `sources/graphics/mesa/src/panfrost/vulkan/csf/panvk_vX_exception_handler.c`

- **Purpose**: Builds and initializes CS exception handlers for tiler OOM recovery, including incremental-rendering fallback behavior.
- **Important symbols/configuration**:
  - Register permission policy: `tiler_oom_reg_perm_cb()`.
  - Handler generator: `generate_tiler_oom_handler(...)` emits CS function into BO.
  - `copy_fbd()` reconstructs FBDs by mixing preserved tiler pointer with IR-pass descriptor data.
  - Init path allocates handler BO and prebuilds variants keyed by `{has_zs_ext, rt_count}`.
- **Dependencies**:
  - CS builder/function framework, framebuffer descriptor layout helpers (`get_fbd_size`, packed structs), device tracing/debug config, OOM context fields in subqueue context.
- **Integration role**:
  - Consumed by draw/end-render fragment submission path (`setup_tiler_oom_ctx`, exception handler install/remove).
  - Critical resilience mechanism for tiler memory exhaustion.
- **Risks**:
  - Binary handler size/stride assumptions (`TILER_OOM_HANDLER_MAX_SIZE`) must remain valid as logic evolves.
  - Descriptor-copy correctness is arch/layout sensitive; mismatch can corrupt recovery rendering.
  - Synchronization inside handler (`wait_slot`, cache invalidation) is subtle and failure-prone.
- **Study notes**:
  - Study with `issue_fragment_jobs()` and `setup_tiler_oom_ctx()` to understand full control flow.
  - Confirm IR-pass descriptor selection and final regular-FBD patching logic across first vs subsequent OOM hits.

