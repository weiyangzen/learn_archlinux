# Research: sources/multimedia/sof/src/ipc/notification_pool.c

Source group: `group-025905-4c29e6916dac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/ipc/CMakeLists.txt`

- **Purpose**: Build-time routing for IPC implementation (`ipc3` vs `ipc4`) plus common IPC core sources.
- **Important symbols/config**:
  - `CONFIG_IPC_MAJOR_3` / `CONFIG_IPC_MAJOR_4` choose subdirectory.
  - `is_zephyr(zephyr)` gates Zephyr-specific source wiring.
  - `CONFIG_TRACE` controls inclusion of `dma-copy.c`.
  - Zephyr path additionally gates `ipc-zephyr.c` on `CONFIG_SOC_SERIES_INTEL_CAVS_V25 || CONFIG_SOC_SERIES_INTEL_ADSP_ACE`.
- **Dependencies**: SOF build macros (`add_local_sources`, `is_zephyr`, `zephyr_library_sources*`) and Kconfig symbols.
- **Integration role**: Central composition point for IPC source set shared across Zephyr and non-Zephyr builds.
- **Risks**:
  - `IPC_MAJOR_4` source inclusion relies on this + Kconfig; misaligned config can silently omit expected handlers.
  - Platform gating for `ipc-zephyr.c` is narrow (specific Intel SOC families).
- **Study notes**: Cross-check with `src/ipc/Kconfig` to confirm reachable build combinations.

---

## `sources/multimedia/sof/src/ipc/Kconfig`

- **Purpose**: Defines selectable IPC ABI major version.
- **Important symbols/config**:
  - Choice menu: `IPC_MAJOR_3` (default) vs `IPC_MAJOR_4`.
  - `IPC_MAJOR_4` depends on `ZEPHYR_NATIVE_DRIVERS || LIBRARY`.
- **Dependencies**: Kconfig environment and downstream `CONFIG_IPC_MAJOR_*` checks in build/code.
- **Integration role**: ABI-selection root that drives CMake subdirectory inclusion and behavior.
- **Risks**:
  - `IPC_MAJOR_4` explicitly warns limited platform compatibility (bit-field ABI sensitivity).
  - Defaulting to v3 means v4 paths are easy to under-test.
- **Study notes**: Treat this as ABI contract switch, not a runtime toggle.

---

## `sources/multimedia/sof/src/ipc/README.md`

- **Purpose**: Architectural overview of IPC core layer and message flow.
- **Important symbols/config**:
  - Core responsibilities: state, IRQ bridging, queueing, ack.
  - Mentions `ipc_schedule_process()`, `ipc_work_handler`, `ipc_msg_send*`, and IPC3/IPC4 handler split.
- **Dependencies**: Platform mailbox/IRQ drivers and version-specific handlers.
- **Integration role**: Explains why `ipc-common.c` remains payload-agnostic while dispatching to IPC3/IPC4.
- **Risks**:
  - Doc-level risk of drift from implementation (especially PM/D3 and Zephyr backend specifics).
- **Study notes**: Use as map first, then verify behavior in `ipc-common.c` + platform file (`ipc-zephyr.c` here).

---

## `sources/multimedia/sof/src/ipc/dma-copy.c`

- **Purpose**: DMA-backed copy helper from DSP local memory to host memory, mainly trace-related.
- **Important symbols/config**:
  - `dma_copy_to_host_flags()` is core worker; wrappers:
    - `dma_copy_to_host()` (blocking one-shot),
    - `dma_copy_to_host_nowait()` (non-blocking one-shot).
  - `dma_copy_new()` acquires host DMA and channel (`CONFIG_TRACE_CHANNEL`).
  - `dma_copy_set_stream_tag()` rebinds channel by stream tag (`stream_tag - 1`).
- **Dependencies**: DMA subsystem (`dma_get`, `dma_set_config_legacy`, `dma_copy_legacy`), SG descriptors, host page sizing.
- **Integration role**: Low-level transport utility used when trace/host-copy paths are enabled.
- **Risks**:
  - Copy is capped to current host page fragment per call; caller must loop for full transfer.
  - `stream_tag - 1` requires valid nonzero tag.
  - Failure paths return negative errno; callers must handle partial/zero-copy semantics.
- **Study notes**: `sg_get_elem_at()` is key for host SG offset mapping; check callers for offset progression logic.

---

## `sources/multimedia/sof/src/ipc/ipc-common.c`

- **Purpose**: Core IPC runtime: command scheduling, cross-core dispatch, TX queueing, init, completion synchronization.
- **Important symbols/config**:
  - Cross-core: `ipc_process_on_core()`, `IDC_MSG_IPC`, `IPC_TASK_SECONDARY_CORE`.
  - Object lookup: `ipc_get_comp_dev()`, `ipc_get_ppl_comp()`.
  - TX path: `ipc_msg_send()`, `ipc_msg_send_direct()`, `ipc_send_queued_msg()`.
  - Tasking: `ipc_schedule_process()`, `ipc_task_ops` (`run=ipc_do_cmd`, `complete=ipc_complete_task`).
  - Completion gating: `ipc->task_mask` and `ipc_complete_cmd()`.
  - Zephyr-only worker queue: `ipc_work_handler`, `k_work_schedule_for_queue`.
- **Dependencies**: SOF scheduler/task framework, spinlocks/lists, platform IPC hooks (`ipc_platform_*`), IDC, telemetry, optional GDB stub.
- **Integration role**: ABI-agnostic IPC orchestrator between platform transport and version-specific command logic.
- **Risks**:
  - Concurrency-sensitive: multiple contexts (EDF/IDC/LL) coordinated only via `task_mask` and lock discipline.
  - Zephyr/non-Zephyr high-priority send behavior differs by design.
  - PM interaction (`pm_prepare_D3`) suppresses queue sends; incorrect state handling can stall notifications.
- **Study notes**: Follow lock boundaries around `msg_list` and `task_mask`; they define correctness.

---

## `sources/multimedia/sof/src/ipc/ipc-helper.c`

- **Purpose**: Helper layer for IPC-managed graph objects (buffers/components/pipelines) and stream parameter propagation.
- **Important symbols/config**:
  - Validation/allocation: `valid_ipc_buffer_desc()`, `buffer_new()`.
  - Type-aware pipeline ID: `ipc_comp_pipe_id()`.
  - Param propagation: `comp_verify_params()` + `comp_update_params()`.
  - Cross-core connection: `comp_buffer_connect()` (shared-buffer handling under `CONFIG_INCOHERENT`).
  - Pipeline finalization: `ipc_pipeline_complete()`.
  - Safe teardown: `ipc_comp_free()`.
- **Dependencies**: Audio component/pipeline APIs, list traversal helpers, CPU/core routing, IRQ critical sections, optional performance telemetry.
- **Integration role**: Bridges IPC control-plane commands to concrete pipeline graph mutations and lifecycle operations.
- **Risks**:
  - Component free requires strict state (`COMP_STATE_READY`) and initialized buffer lists.
  - Pipeline completion may offload to another core; caller must expect async behavior.
  - Deprecated `desc->caps` still accepted and translated, which can hide older client usage.
- **Study notes**: `comp_verify_params()` behavior depends heavily on topology shape (endpoint vs in-graph component).

---

## `sources/multimedia/sof/src/ipc/ipc-zephyr.c`

- **Purpose**: Zephyr platform IPC backend implementation (transport, receive callback, completion, PM hooks).
- **Important symbols/config**:
  - Endpoint objects: `sof_ipc_ept`, `sof_ipc_ept_cfg`.
  - RX callback: `sof_ipc_receive_cb()` stores compact header words and schedules IPC task.
  - Platform hooks: `ipc_platform_do_cmd()`, `ipc_platform_complete_cmd()`, `ipc_platform_send_msg*()`, `ipc_platform_poll_is_host_ready()`.
  - Init: `platform_ipc_init()` registers endpoint on `INTEL_ADSP_IPC_HOST_DEV`.
  - PM handlers (`CONFIG_PM_DEVICE`): suspend/resume validation and task reset.
  - Optional debug counters: `CONFIG_DEBUG_IPC_COUNTERS`.
- **Dependencies**: Zephyr IPC service, Intel ADSP IPC backend, SOF scheduler/task and PM/runtime layers.
- **Integration role**: Concrete transport adapter used by `ipc-common.c` platform callouts in Zephyr builds.
- **Risks**:
  - Uses global `g_last_data/g_last_ext_data` scratch state for compact command headers; correctness depends on serialized processing assumptions.
  - Hardcoded device target (`INTEL_ADSP_IPC_HOST_DEV`) limits portability.
  - D3 transition logic allows only specific queued notif type during suspend flow.
- **Study notes**: Compare powerdown path in `ipc_platform_do_cmd()` with task-mask semantics in `ipc-common.c`.

---

## `sources/multimedia/sof/src/ipc/notification_pool.c`

- **Purpose**: Bounded reusable pool of IPC notification message objects with fixed max payload.
- **Important symbols/config**:
  - Limits: `NOTIFICATION_POOL_MAX_PAYLOAD_SIZE` (40 bytes), `NOTIFICATION_POOL_MAX_DEPTH` (8).
  - Pool APIs: `ipc_notification_pool_get(size)` and callback-based recycle (`ipc_notif_free`).
  - Optional cleanup (`CONFIG_LIBRARY`): `ipc_notification_pool_free()`.
- **Dependencies**: SOF alloc/free (`rzalloc`, `rfree`), list/spinlock primitives, IPC message struct.
- **Integration role**: Avoids repeated allocations on notification send path; messages auto-return to free list via send callback.
- **Risks**:
  - Hard depth cap can drop notifications when pool exhausted.
  - Payload size ceiling is strict; larger notifications fail immediately.
  - Reuse depends on callback execution; if send path never invokes callback, pool pressure increases.
- **Study notes**: Track all callsites to confirm `msg->callback` is preserved and invoked after successful send.

