# Research: sources/multimedia/sof/src/idc/CMakeLists.txt

Source group: `group-025853-0f2806e0b73f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/idc/CMakeLists.txt`
- **Purpose**: Build wiring for IDC sources under Zephyr builds.
- **Important symbols/config**
  - `is_zephyr(zephyr)`: gates inclusion to Zephyr environment.
  - `add_local_sources_ifdef(CONFIG_SMP sof idc.c)`: compiles `idc.c` only when SMP is enabled.
  - `add_local_sources(sof zephyr_idc.c)`: always adds Zephyr IDC backend file (it has internal `#if` guards).
- **Dependencies**: CMake helpers/macros from SOF build system; Zephyr/SMP Kconfig symbols.
- **Integration role**: Ensures generic IDC command logic (`idc.c`) and Zephyr transport (`zephyr_idc.c`) are included consistently for multicore Zephyr targets.
- **Risks**
  - If `CONFIG_SMP` is off, only stubs from `zephyr_idc.c` are available; callers must tolerate `-ENOTSUP`.
- **Study notes**
  - Build-time and source-level feature gating are layered: CMake gate + C `#if` gate.

### FILE: `sources/multimedia/sof/src/idc/Kconfig`
- **Purpose**: Defines runtime wait timeout for blocking IDC calls.
- **Important symbols/config**
  - `CONFIG_IDC_TIMEOUT_US` (int, default `15000` us).
  - Help text explicitly notes different platform speed classes (silicon vs FPGA).
- **Dependencies**: Consumed by IDC transport code (`k_p4wq_wait(..., K_USEC(CONFIG_IDC_TIMEOUT_US))` in Zephyr path).
- **Integration role**: Tunes synchronization behavior and failure sensitivity of cross-core blocking operations.
- **Risks**
  - Too low: false timeouts on slow/loaded platforms.
  - Too high: delayed error detection, longer stalls in blocking paths.
- **Study notes**
  - Candidate per-platform tuning knob; verify against worst-case pipeline operations and power transitions.

### FILE: `sources/multimedia/sof/src/idc/idc.c`
- **Purpose**: Core IDC command dispatcher and operation handlers for cross-core component/pipeline control.
- **Important symbols/config**
  - `static_payload[CONFIG_CORE_COUNT]`: shared per-core payload storage.
  - `idc_msg_status_set/get()`: return-path status channel through payload memory.
  - `idc_cmd(struct idc_msg *msg)`: central switch over IDC message types.
  - Handlers: `idc_params`, `idc_prepare`, `idc_trigger`, `idc_reset`, `idc_comp_free`, `idc_ppl_state`, `idc_get_attribute`, IPC4 bind/unbind helpers.
  - Power/PM paths: `IDC_MSG_POWER_DOWN` (when `!CONFIG_PM`), `IDC_MSG_PREPARE_D0ix`, secondary-core crash handling.
  - Optional telemetry: `CONFIG_SOF_TELEMETRY_IO_PERFORMANCE_MEASUREMENTS`.
  - Optional AMS async processing: `CONFIG_AMS`.
- **Dependencies**
  - IPC/component/pipeline APIs (`ipc_get_comp_by_id`, `comp_*`, `ipc4_pipeline_*`).
  - CPU/PM/watchdog/notifier/platform shared memory abstractions.
  - Scheduler/task APIs (`schedule_task_init_ll`) for LL-domain task allocation on remote core.
- **Integration role**
  - Acts as execution side of IDC messages irrespective of transport, mutating component/pipeline state and writing status for sender.
  - `idc_init()` binds shared payload and starts IDC thread backend via `idc_init_thread()` (implemented per platform).
- **Risks**
  - Payload casting is type-punned across message kinds; correctness depends on sender/receiver layout agreement.
  - `idc_prepare()` allocates LL task for shared components; allocation/init failures propagate and can block pipeline bring-up.
  - Crash-reason switch is sparse (watchdog path guarded by config), so unhandled reasons may be silently ignored.
  - `idc_msg_status_set()` always writes `uint32_t`; assumes status representation compatibility.
- **Study notes**
  - `idc.c` is transport-agnostic command logic; transport-specific delivery/wait semantics are in `zephyr_idc.c`.
  - Good tracepoints/UUID context exist for instrumentation and failure triage.

### FILE: `sources/multimedia/sof/src/idc/zephyr_idc.c`
- **Purpose**: Zephyr-specific IDC transport using per-core P4 work queues; delivers IDC messages to target CPU threads.
- **Important symbols/config**
  - Non-multicore/stub mode: `idc_send_msg()` returns `-ENOTSUP`.
  - `K_P4WQ_ARRAY_DEFINE(q_zephyr_idc, CONFIG_CORE_COUNT, SOF_STACK_SIZE, K_P4WQ_USER_CPU_MASK)`: one queue/thread per core.
  - `struct zephyr_idc_msg { k_p4wq_work; idc_msg; }`: queued unit.
  - `idc_work[CONFIG_CORE_COUNT * 2]` + `idc_mutex`: dual-slot per target core to avoid re-submit assertion race.
  - `idc_handler()`: receives work, copies payload, dispatches `idc_cmd()`, special-cases `IDC_MSG_POWER_UP` and `IDC_MSG_IPC` completion signaling.
  - Blocking wait path: `k_p4wq_wait(..., K_USEC(CONFIG_IDC_TIMEOUT_US))`, then `idc_msg_status_get()`.
  - Cache management: `sys_cache_data_flush_range()` before remote consumption.
- **Dependencies**
  - Zephyr kernel/P4WQ/cache APIs, spinlocks/mutexes.
  - SOF CPU/core state and IPC completion path.
  - Shared IDC payload buffer (`idc_payload_get`) from common IDC core.
- **Integration role**
  - Provides concrete `idc_send_msg()` and `idc_init_thread()` backend called by common IDC code.
  - Bridges SOF synchronous IDC semantics to Zephyr threading/workqueue primitives.
- **Risks**
  - Lock leak bug candidate: early return on disabled target core (`-EACCES`) occurs before `k_mutex_unlock(&idc_mutex)`.
  - Thread-name formatting assumes single-digit core index (`"idc_p4wq0"` char replacement).
  - Payload copy size relies on `msg->size` correctness; defensive `memcpy_s` + asserts help but may assert-crash on bad input.
  - Blocking timeout sensitivity is directly tied to `CONFIG_IDC_TIMEOUT_US`.
- **Study notes**
  - Core design explicitly assumes mostly synchronous IDC; the two-slot workaround indicates subtle P4WQ lifecycle timing.
  - IPC case includes host completion signaling, making IDC transport part of end-to-end IPC latency/ordering behavior.

