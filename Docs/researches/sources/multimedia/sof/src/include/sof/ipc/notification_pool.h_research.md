# Research: sources/multimedia/sof/src/include/sof/ipc/notification_pool.h

Source group: `group-025895-954944c55e76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/ipc/common.h`
- **Purpose:** Core IPC framework contract for SOF firmware: global IPC context (`struct ipc`), lifecycle APIs, command processing entry points, message preparation/validation, host-buffer processing, and key notifications.
- **Important symbols/config:**
  - Size guards: `IPC_IS_SIZE_INVALID`, `IPC_TAIL_IS_SIZE_INVALID`, `IPC_SIZE_ERROR_TRACE`.
  - IPC context: `struct ipc` with lock, message queue (`msg_list`), component registry (`comp_list`), task state (`task_mask`), core ownership, and optional telemetry/Zephyr workqueue fields.
  - Task flags: `IPC_TASK_INLINE`, `IPC_TASK_IN_THREAD`, `IPC_TASK_SECONDARY_CORE`, `IPC_TASK_POWERDOWN`.
  - Key APIs: `ipc_init/free`, `ipc_cmd`, `ipc_process_on_core`, `ipc_msg_reply`, `ipc_complete_cmd`, `mailbox_validate`, compact message R/W, panic/power/trace notifications.
  - Conditional API: `ipc_send_failed_power_transition_response()` only under `CONFIG_PM_DEVICE && CONFIG_INTEL_ADSP_IPC`.
- **Dependencies:** RTOS primitives (`k_spinlock`, task), SOF global context (`sof_get()->ipc`), IPC ABI headers (`ipc/header.h`, `ipc/stream.h`), trace infra, platform-specific IPC driver hooks (via `ipc_complete_cmd` path).
- **Integration role:** Central boundary between host IPC transport, firmware command dispatcher, topology/runtime state, and platform transport implementation.
- **Risks:** Header-size validation correctness is safety-critical; mixed compile-time variants (`CONFIG_TWB_IPC_TASK`, Zephyr/non-Zephyr, PM paths) can drift; lock discipline around `msg_list`/notification flags is concurrency-sensitive.
- **Study notes:** Trace `ipc_cmd()` call chain into platform `do_cmd` implementation and verify where `task_mask` bits are set/cleared; inspect mailbox validation and compact IPC paths for ABI/version assumptions.

---

### `sources/multimedia/sof/src/include/sof/ipc/driver.h`
- **Purpose:** Platform abstraction layer for IPC transport/hardware behavior.
- **Important symbols/config:**
  - Mandatory platform hooks: `platform_ipc_init`, `ipc_platform_do_cmd`, `ipc_platform_complete_cmd`, `ipc_platform_send_msg`, `ipc_platform_send_msg_direct`.
  - Host page-table support hook: `ipc_platform_get_host_buffer`.
  - Compact IPC hooks: `ipc_platform_compact_read_msg`, `ipc_platform_compact_write_msg`.
  - Polling-mode hooks: `ipc_platform_poll_*` family and `ipc_platform_wait_ack`.
- **Dependencies:** Depends on common IPC state (`struct ipc`, `struct ipc_msg`) and RTOS task state enum.
- **Integration role:** Decouples generic IPC logic from architecture-specific mailbox/register/protocol details.
- **Risks:** Incomplete/incorrect platform implementation can silently break command completion, host ACK flow, or message ordering; poll-mode and interrupt-mode behavior must stay coherent.
- **Study notes:** For each target platform, map which hooks are actually implemented and whether direct-send bypass preserves ordering/locking guarantees.

---

### `sources/multimedia/sof/src/include/sof/ipc/msg.h`
- **Purpose:** IPC message object definition and queue/send helper API for outbound DSP-to-host messaging.
- **Important symbols/config:**
  - `struct ipc_msg` fields: platform header/extension, payload pointer/size, queue link, completion callback.
  - Alloc helpers: `ipc_msg_w_ext_init`, `ipc_msg_init` allocate coherent/user memory.
  - Free helper: `ipc_msg_free` removes from list under `ipc->lock`, then frees payload/object.
  - Send/build APIs: `ipc_msg_send`, `ipc_msg_send_direct`, `ipc_send_queued_msg`, plus builders for stream/component/trace notifications.
- **Dependencies:** Memory allocators (`rzalloc`, `rfree`), list infra, global IPC singleton (`ipc_get()`), spinlock, IPC trace/stream structs.
- **Integration role:** Standard outbound message container used by IPC core, trace transfer, and event reporting paths.
- **Risks:** `ipc_msg_free` assumes valid global IPC context and lock availability; callback lifetime/order must align with queue handling; coherent memory requirement for `tx_data` is easy to violate if bypassed.
- **Study notes:** Verify all send paths eventually free messages (or return to pool) and that callback invocation timing is consistent across direct vs queued send.

---

### `sources/multimedia/sof/src/include/sof/ipc/notification_pool.h`
- **Purpose:** Small API for pooled allocation of IPC notification messages to reduce allocation overhead/failures.
- **Important symbols/config:**
  - `ipc_notification_pool_get(size_t size)` acquires pooled `ipc_msg`.
  - `ipc_notification_pool_free()` exists only for `CONFIG_LIBRARY` (testbench/library cleanup).
- **Dependencies:** Built on `struct ipc_msg` from `msg.h`.
- **Integration role:** Supports notification-heavy paths with reusable message objects rather than per-notification heap churn.
- **Risks:** Pool sizing and max message size constraints can cause NULL returns under burst load; pool/free-list correctness affects long-running stability.
- **Study notes:** Inspect implementation for pool depth limits, thread safety, and fallback behavior when requested size exceeds pooled capacity.

---

### `sources/multimedia/sof/src/include/sof/ipc/schedule.h`
- **Purpose:** IPC task scheduling policy surface.
- **Important symbols/config:**
  - `IPC_PERIOD_USEC` set to `100`.
  - `ipc_task_deadline()` currently returns `SOF_TASK_DEADLINE_NOW` (explicit workaround/TODO).
  - `ipc_schedule_process(struct ipc *ipc)` schedules host-command processing.
- **Dependencies:** RTOS task scheduler interfaces and global SOF task deadline constants.
- **Integration role:** Connects IPC command arrival with RTOS scheduling semantics.
- **Risks:** “Run ASAP” deadline policy may starve lower-priority work or hide true budget issues; future cycle-budget model is unimplemented.
- **Study notes:** Correlate with task priority/class configuration and measure IPC latency vs system load to validate current workaround impact.

---

### `sources/multimedia/sof/src/include/sof/ipc/topology.h`
- **Purpose:** IPC-facing topology control API: create/free/connect pipelines, components, buffers, plus IPC-major abstraction glue (IPC3 vs IPC4).
- **Important symbols/config:**
  - ABI abstraction typedefs: `ipc_pipe_new`, `ipc_pipe_comp_connect`, `ipc_comp` (32-bit aligned generic handles).
  - IPC-major switches:
    - `CONFIG_IPC_MAJOR_3`: maps to legacy `sof_ipc_*` structs.
    - `CONFIG_IPC_MAJOR_4`: maps to `ipc4_*` structs and declares IPC4-specific helpers (module driver lookup, chain DMA, pipeline state/trigger/prepare, config search).
    - Invalid config triggers compile-time `#error`.
  - Generic topology object: `struct ipc_comp_dev` with type/core/id and union (`comp_dev`, `comp_buffer`, `pipeline`).
  - Core APIs: `ipc_comp_new/free`, `ipc_buffer_new/free`, `ipc_pipeline_new/free/complete`, `ipc_comp_connect/disconnect`, lookup helpers (`ipc_get_*`), DAI config.
- **Dependencies:** Audio core objects (components, buffers, pipelines), IPC config structs, RTOS/memory/list/trace infrastructure, IPC common state.
- **Integration role:** Primary bridge from host topology commands to runtime graph objects and inter-component wiring.
- **Risks:** ABI-major bifurcation increases maintenance burden; type-erased generic handles can mask struct mismatch bugs; duplicate declaration warning (`comp_verify_params`) hints at header ownership debt.
- **Study notes:** Follow one full create/connect/prepare/trigger/free lifecycle per IPC major; validate cross-core lookup behavior (`IPC_COMP_IGNORE_REMOTE`) and pipeline source/sink helpers against multi-core topologies.

