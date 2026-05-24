# Research: sources/multimedia/sof/src/include/sof/schedule/ll_schedule_domain.h

Source group: `group-025901-1516a0963b7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/schedule/dp_schedule.h`
- Purpose: Declares the Data Processing (DP) scheduler API, where each SOF task runs in its own preemptible Zephyr thread.
- Important symbols/config:
  - `scheduler_dp_init()`, `scheduler_dp_task_init()`, `scheduler_get_task_info_dp()`.
  - Event bits: `DP_TASK_EVENT_PROCESS`, `CANCEL`, `IPC`, `IPC_DONE`.
  - `union scheduler_dp_thread_ipc_param` packs IPC command-specific args (bind data or pipeline-state payload).
  - `CONFIG_ZEPHYR_DP_SCHEDULER` gates real `scheduler_dp_thread_ipc()` vs inline no-op stub.
- Dependencies: `rtos/task.h`, IPC4 headers (`base_fw.h`, `module.h`, `pipeline.h`), tracing, forward declarations for pipeline/module graph types.
- Integration role: Bridge between SOF task model and Zephyr thread scheduling; comments define task state contract (`RESCHEDULE`, `COMPLETED`, `CANCEL`) and LL-sync execution timing.
- Risks:
  - If `CONFIG_ZEPHYR_DP_SCHEDULER` is off, IPC helper silently returns `0` (potential false-success behavior).
  - API relies on correct core affinity at init time; misuse can cause hard-to-debug scheduling issues.
  - Union-based IPC packing is compact but type-safety is weak at call sites.
- Study notes: Follow `scheduler_dp_thread_ipc()` implementation to map IPC command IDs to union branch usage and validate error propagation.

### `sources/multimedia/sof/src/include/sof/schedule/edf_schedule.h`
- Purpose: Minimal API for EDF scheduler init and EDF task initialization.
- Important symbols/config:
  - `scheduler_init_edf()`, `schedule_task_init_edf(...)`.
  - `edf_sch_set_pdata` / `edf_sch_get_pdata` macros use `task->priv_data`.
  - `struct edf_task_pdata { void *ctx; }`.
- Dependencies: generic `task` + trace headers, stdint.
- Integration role: Adapter layer for EDF task creation under the shared scheduler framework.
- Risks:
  - `priv_data` is untyped and shared conventionally across schedulers, so misuse/casts can corrupt runtime state.
  - Header exposes very little policy; behavior must be verified in implementation.
- Study notes: Compare EDF implementation with DP/TWB on Zephyr to understand deprecation/migration path mentioned elsewhere.

### `sources/multimedia/sof/src/include/sof/schedule/ll_schedule.h`
- Purpose: Low-latency (LL) scheduler interface for timer/interrupt-context work that must be short and non-blocking.
- Important symbols/config:
  - `struct ll_task_pdata` (`period`, `ratio`, `skip_cnt`).
  - Init/task APIs switch by platform:
    - non-Zephyr: `scheduler_init_ll`, `schedule_task_init_ll`.
    - Zephyr: `zephyr_ll_scheduler_init`, `zephyr_ll_task_init` with macro aliases back to generic names.
  - `scheduler_get_task_info_ll(...)`.
- Dependencies: task/trace, IPC4 base fw; uses `ll_schedule_domain`.
- Integration role: Real-time execution path for strict-latency tasks; provides compatibility naming so upper layers can call common function names.
- Risks:
  - LL runs in interrupt-like context; any blocking code in task run path is a correctness bug.
  - Macro aliasing can hide platform-specific behavior differences in review.
- Study notes: Inspect LL run loop and watchdog handling to understand how `ratio/skip_cnt` affects effective cadence.

### `sources/multimedia/sof/src/include/sof/schedule/ll_schedule_domain.h`
- Purpose: Defines LL scheduling domains (timer/DMA-driven), lifecycle ops, synchronization primitives, and helper inlines.
- Important symbols/config:
  - Timing constants: `LL_TIMER_PERIOD_US` and `LL_WATCHDOG_TIMEOUT_US`.
  - `struct ll_schedule_domain_ops` with register/unregister/enable/disable/set/clear/pending/cancel hooks (+ optional block/unblock for cross-core streams).
  - `struct ll_schedule_domain` state: tick tracking, lock, task/core atomics, clock metadata, sync flags, ops pointer.
  - `domain_init(...)` allocates domain, sets `ticks_per_ms`, initializes lock/atomics, sentinel `next_tick = UINT64_MAX`.
  - Platform variants for Zephyr/userspace LL and DMA domain init APIs.
- Dependencies: atomics, allocators, panic/clk/cpu/memory, spinlock/mutex, topology, Zephyr object APIs under config guards.
- Integration role: Core abstraction that decouples scheduler logic from trigger source (timer vs DMA) and platform (Zephyr vs non-Zephyr).
- Risks:
  - Concurrency complexity: mixed atomic counters + lock + per-core `enabled[]` can drift if ops fail unexpectedly.
  - `domain_unregister()` decrements counters before callback (intentional for possible non-returning callbacks), but rollback only on negative return with `task` present.
  - Many compile-time branches increase test-matrix burden.
- Study notes: Trace each concrete `domain_ops` implementation to verify counter/enable invariants and pending semantics.

### `sources/multimedia/sof/src/include/sof/schedule/schedule.h`
- Purpose: Generic scheduler registry and dispatch API used by all scheduler types.
- Important symbols/config:
  - Scheduler type enum: `SOF_SCHEDULE_EDF`, `LL_TIMER`, `LL_DMA`, `DP`, `TWB`.
  - `struct scheduler_ops`: pluggable callbacks (schedule/cancel/free/reschedule/etc.).
  - Registry structures: `schedule_data`, `schedulers`, `arch_schedulers_get()`.
  - Inline dispatchers: `schedule_task*`, `reschedule_task`, `schedule_task_cancel/free`, `schedule_free`, `schedulers_restore`.
  - External init/info APIs: `schedule_task_init`, `scheduler_init`, `scheduler_get_task_info`.
- Dependencies: list utilities, task API, trace, errno/std types, IPC4 base fw.
- Integration role: Central indirection layer that maps `task->type` to the proper backend scheduler implementation.
- Risks:
  - Many paths return `-ENODEV` when scheduler type is missing; caller error handling is critical.
  - Optional callbacks often fall back silently (for example, no-op success for missing `reschedule_task` / `schedule_task_running`).
  - `schedulers_restore()` returns after first scheduler with restore hook; if multiple need restore, behavior depends on design assumption.
- Study notes: Verify registration order and uniqueness of `type` in `scheduler_init()` implementation; confirm restore semantics are intentional.

### `sources/multimedia/sof/src/include/sof/schedule/twb_schedule.h`
- Purpose: Declares Tasks-With-Budget (TWB) scheduler API for per-task Zephyr threads with per-tick CPU-cycle budgets (MCPS-style control).
- Important symbols/config:
  - `scheduler_twb_init()`, `scheduler_twb_task_init(...)`.
  - Defaults/limits: `ZEPHYR_TWB_STACK_SIZE`, `ZEPHYR_TWB_BUDGET_MAX`.
  - Conversion macros: `SYS_TICKS_TO_HW_CYCLES`, `HW_CYCLES_TO_SYS_TICKS`.
- Dependencies: task API + stdint; behavior tied to Zephyr clock config macros.
- Integration role: Budget-aware priority modulation layer (MEDIUM vs LOW priority based on consumed/granted cycles), used for tasks like IPC/IDC.
- Risks:
  - Arithmetic macros do integer math without explicit widening/casts; potential truncation/overflow depending on config ranges.
  - Budget reset each system tick drops leftover budget by design; can affect fairness/throughput assumptions.
  - API correctness depends on caller providing sensible `cycles_granted` and priority.
- Study notes: Inspect timeout callback and thread timeslice setup in implementation to confirm exact priority-switch timing and enforcement.

