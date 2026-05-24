# Research: sources/multimedia/sof/src/schedule/zephyr_dp_schedule_application.c

Source group: `group-026089-047a4f648e4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/sof/src/schedule/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/CMakeLists.txt)
- **Purpose:** Build-time composition of scheduler sources for Zephyr vs non-Zephyr paths and for DMA-domain variants.
- **Important symbols/config:** `base_files`, `CONFIG_SCHEDULE_DMA_MULTI_CHANNEL`, `CONFIG_SCHEDULE_DMA_SINGLE_CHANNEL`, `CONFIG_DMA_DOMAIN`, `CONFIG_SOC_ACP_6_0`, `CONFIG_ZEPHYR_DP_SCHEDULER`, `CONFIG_ZEPHYR_TWB_SCHEDULER`, `CONFIG_SOF_USERSPACE_LL`, `CONFIG_SOF_USERSPACE_APPLICATION`.
- **Dependencies:** Zephyr CMake helpers (`is_zephyr`, `zephyr_library_sources`, `zephyr_library_sources_ifdef`) and Kconfig feature flags.
- **Integration role:** Selects the scheduler backend mix (`ll_schedule_xtos.c` vs `zephyr_ll.c` + domain files, plus DP/TWB/user variants) that defines runtime scheduling behavior.
- **Risks/study notes:** Feature matrix is dense; verify incompatible combinations (notably ACP 6.0 + `CONFIG_DMA_DOMAIN`) and ensure exactly one DP implementation (`thread` vs `application`) is included.

## [sources/multimedia/sof/src/schedule/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/Kconfig)
- **Purpose:** Declares scheduler feature toggles and LL logging controls.
- **Important symbols/config:** DMA mode toggles, LL stats logging window controls, `SCHEDULE_LL_NO_RESCHEDULE_TASK`, `ZEPHYR_TWB_SCHEDULER`, `TWB_IPC_TASK`.
- **Dependencies:** Zephyr scheduler/stat features (`TIMESLICE_PER_THREAD`, `THREAD_RUNTIME_STATS`, `SCHED_THREAD_USAGE`) and SOF userspace options.
- **Integration role:** Governs which code paths compile and how much runtime observability/log overhead is enabled.
- **Risks/study notes:** `SCHEDULE_LL_STATS_LOG_WINDOW_SIZE` is power-of-two semantic (not validated here); logging options can perturb timing if mis-tuned.

## [sources/multimedia/sof/src/schedule/Kconfig.threads_prio](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/Kconfig.threads_prio)
- **Purpose:** Defines thread priorities for LL, DP, TWB, EDF domains.
- **Important symbols/config:** `LL_THREAD_PRIORITY`, `TWB_THREAD_MEDIUM_PRIORITY`, `TWB_THREAD_LOW_PRIORITY`, `DP_THREAD_PRIORITY`, `EDF_THREAD_PRIORITY`.
- **Dependencies:** Zephyr cooperative/preemptive priority model.
- **Integration role:** Determines preemption and responsiveness relationships between scheduler threads.
- **Risks/study notes:** Misconfigured ranges can break real-time assumptions; LL is expected cooperative/high priority while DP/TWB are preemptible.

## [sources/multimedia/sof/src/schedule/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/README.md)
- **Purpose:** Architectural overview of LL/DP/TWB schedulers and their interactions.
- **Important symbols/config:** References files, notifier flow (`NOTIFIER_ID_LL_POST_RUN`), and budget/deadline concepts.
- **Dependencies:** Conceptual mapping to Zephyr timers, DMA IRQs, threads, EDF scheduling.
- **Integration role:** Serves as design map for understanding runtime orchestration across domains.
- **Risks/study notes:** Treat as intent-level documentation; verify against current code for divergence (especially userspace DP/LL variants added later).

## [sources/multimedia/sof/src/schedule/dma_multi_chan_domain.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/dma_multi_chan_domain.c)
- **Purpose:** LL DMA domain that registers per-channel scheduling IRQs across multiple DMACs/channels.
- **Important symbols/config:** `struct dma_domain`, `dma_multi_chan_domain_register/unregister/is_pending`, `channel_mask`, `aggregated_irq`, `dma_multi_chan_domain_ops`.
- **Dependencies:** DMA APIs (`dma_interrupt_legacy`, channel metadata), interrupt API, notifier API, LL domain framework.
- **Integration role:** Bridges DMA IRQ activity to LL task wakeup decisions for registrable pipeline tasks.
- **Risks/study notes:** Registration loop exits after first eligible channel (`goto out`), so behavior assumes one scheduling source per task path; `is_pending()` dereferences `data[i][j].task` in paths that rely on consistent registration state.

## [sources/multimedia/sof/src/schedule/dma_single_chan_domain.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/dma_single_chan_domain.c)
- **Purpose:** LL DMA domain choosing one active “best” channel (minimum period) as scheduling source, with owner-core handover.
- **Important symbols/config:** `DMA_DOMAIN_OWNER_INVALID`, `dma_chan_min_period`, owner/channel-change logic, `NOTIFIER_ID_DMA_DOMAIN_CHANGE`, domain ops including `set/enable/disable/clear`.
- **Dependencies:** DMA/interrupt/notifier frameworks, per-core ownership logic, LL domain hooks.
- **Integration role:** Provides synchronized DMA-driven tick source across cores while reacting to channel topology changes.
- **Risks/study notes:** Complex owner-change and notifier flows are race-prone; `channel_changed` and unregister paths should be stress-tested under rapid start/stop/channel migration.

## [sources/multimedia/sof/src/schedule/ll_schedule_xtos.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/ll_schedule_xtos.c)
- **Purpose:** Legacy/non-Zephyr LL scheduler implementation with explicit task list, timing, and domain management.
- **Important symbols/config:** `struct ll_schedule_data`, `schedule_ll_tasks_run`, `schedule_ll_task_common`, `reschedule_ll_task` (optional via `CONFIG_SCHEDULE_LL_NO_RESCHEDULE_TASK`), clock-change notifier handling.
- **Dependencies:** Domain ops (`domain_register/set/enable/clear`), spinlocks/IRQ control, notifier and perf counter facilities.
- **Integration role:** Core LL execution engine for timer/DMA domains in XTOS-style path; drives downstream post-run notifications.
- **Risks/study notes:** High lock/state complexity, especially with task cancellation while iterating; full-sync ratio logic assumes registrable-period ordering and can fail with inconsistent periods.

## [sources/multimedia/sof/src/schedule/schedule.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/schedule.c)
- **Purpose:** Generic scheduler registry and common task initialization/introspection helpers.
- **Important symbols/config:** `schedule_task_init`, `scheduler_init`, internal scheduler list via `arch_schedulers_get`, `scheduler_get_task_info`.
- **Dependencies:** Platform allocator, scheduler list infrastructure, task struct conventions.
- **Integration role:** Shared substrate used by LL/DP/TWB schedulers to register ops and expose task metadata.
- **Risks/study notes:** `scheduler_get_task_info()` leaves task IDs unimplemented (`task_id = 0`) due noted crash risk; telemetry consumers should not assume stable per-task IDs.

## [sources/multimedia/sof/src/schedule/zephyr_dma_domain.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_dma_domain.c)
- **Purpose:** Zephyr-specific DMA LL domain using per-core worker threads signaled by DMA IRQ handlers.
- **Important symbols/config:** `zephyr_dma_domain_irq/channel/thread` structs, `register_dma_irq`, `enable_dma_irq`, `zephyr_dma_domain_register/unregister/task_cancel`.
- **Dependencies:** Zephyr `k_thread`/`k_sem`, SOF DMA and LL domain APIs, interrupt registration.
- **Integration role:** Converts DMA IRQs into semaphore-driven LL handler execution, including shared-INTID channel grouping.
- **Risks/study notes:** Unregister path includes `TODO` for thread abortion (potential lifecycle leak); correctness depends on list integrity for IRQ/channel ownership.

## [sources/multimedia/sof/src/schedule/zephyr_domain.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_domain.c)
- **Purpose:** Zephyr timer-based LL domain implementation (kernel and userspace variants), with per-core LL threads.
- **Important symbols/config:** `zephyr_domain_register/unregister` (+ `_user` variants), `zephyr_domain_timer_fn`, optional cross-core `domain_block/unblock`.
- **Dependencies:** Zephyr timer/thread/semaphore APIs, watchdog API, domain lock abstraction, userspace object allocation helpers.
- **Integration role:** Primary LL tick source and dispatch fan-out to each core’s LL worker.
- **Risks/study notes:** Userspace unregister intentionally leaves threads allocated/dormant; race handling around timer user-data is critical and already explicitly guarded.

## [sources/multimedia/sof/src/schedule/zephyr_dp_schedule.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_dp_schedule.c)
- **Purpose:** DP scheduler core control plane: LL-tick hook, DP task lifecycle, and scheduler registration.
- **Important symbols/config:** `scheduler_dp_ll_tick`, `scheduler_dp_task_shedule`, `scheduler_dp_task_stop/free`, per-core `dp_lock[]`, `ll_tick_src`.
- **Dependencies:** LL notifier (`NOTIFIER_ID_LL_POST_RUN`), Zephyr thread/event primitives, DP helper functions from companion files.
- **Integration role:** Connects LL completion events to DP deadline recalculation and task wakeup model.
- **Risks/study notes:** `CONFIG_SOF_USERSPACE_APPLICATION` cancel path panics if called; stop/free logic waits on thread join and can stall if worker fails to terminate.

## [sources/multimedia/sof/src/schedule/zephyr_dp_schedule.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_dp_schedule.h)
- **Purpose:** Shared DP scheduler data structures and function contracts for thread/application implementations.
- **Important symbols/config:** `scheduler_dp_data`, `task_dp_pdata`, `SOF_DP_PART_*`, APIs for lock/recalculate/task init/free.
- **Dependencies:** Zephyr threading/mem-domain types, SOF module/task abstractions.
- **Integration role:** ABI-like internal contract between DP control plane and DP execution backends.
- **Risks/study notes:** Struct shape is compile-option sensitive (`CONFIG_SOF_USERSPACE_APPLICATION`, IPC-by-DP-thread); callers must match the selected backend.

## [sources/multimedia/sof/src/schedule/zephyr_dp_schedule_application.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_dp_schedule_application.c)
- **Purpose:** DP backend specialized for userspace application mode, including IPC marshaling and memory-domain isolation.
- **Important symbols/config:** `ipc4_flat`, `scheduler_dp_thread_ipc`, `scheduler_dp_recalculate`, `dp_thread_fn`, `scheduler_dp_task_init`, domain partition setup/cleanup.
- **Dependencies:** IPC4 module ops (`bind/unbind/init/free/prepare/reset`), Zephyr mem-domain APIs, LLEXT manager, object pool.
- **Integration role:** Enables module control IPC to run in DP thread context while maintaining userspace isolation and per-module memory partitions.
- **Risks/study notes:** IPC completion sync uses fixed timeout (`100ms`); partial-init cleanup is complex and high-risk area; command coverage is explicit and limited to handled cases.

## [sources/multimedia/sof/src/schedule/zephyr_dp_schedule_thread.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_dp_schedule_thread.c)
- **Purpose:** Alternate DP backend for thread-based mode (kernel/userspace mix), with event-driven task threads.
- **Important symbols/config:** `scheduler_dp_recalculate`, `dp_thread_fn`, `scheduler_dp_task_init`, optional `CONFIG_SOF_USERSPACE_MOD_IPC_BY_DP_THREAD`.
- **Dependencies:** Zephyr thread/event/mem-domain APIs, userspace proxy hooks, SOF module readiness/deadline helpers.
- **Integration role:** Provides standard DP task thread execution path and deadline updates when application backend is not used.
- **Risks/study notes:** Contains TODO-limited recalc scope (“current core only”); multiple compile-time branches increase behavior variance across builds.

## [sources/multimedia/sof/src/schedule/zephyr_ll.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_ll.c)
- **Purpose:** Zephyr-native LL scheduler implementation with priority-ordered task queue and domain callback execution.
- **Important symbols/config:** `struct zephyr_ll`, `struct zephyr_ll_pdata`, `zephyr_ll_run`, `zephyr_ll_task_schedule_common`, `zephyr_ll_task_free/cancel`, `zephyr_ll_scheduler_init`.
- **Dependencies:** LL domain ops, Zephyr locks/semaphores, notifier/telemetry/perf hooks, userspace lock path (`CONFIG_SOF_USERSPACE_LL`).
- **Integration role:** Main LL runtime in Zephyr builds; executes registered LL tasks each tick and notifies post-run.
- **Risks/study notes:** `domain_register()` failure is logged but scheduling path still returns success (`0`), which can mask registration failure; task free waits with timeout then frees anyway, so race validation is important.

## [sources/multimedia/sof/src/schedule/zephyr_ll_user.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_ll_user.c)
- **Purpose:** Initializes userspace memory resources (heap + memory domain partitions) for LL scheduler operation.
- **Important symbols/config:** `zephyr_ll_mem_resources`, `zephyr_ll_user_resources_init`, `zephyr_ll_user_heap`, `zephyr_ll_mem_domain`.
- **Dependencies:** Zephyr cache/mem-domain APIs, SOF userspace helper heap initialization.
- **Integration role:** Supplies isolated alloc/memory-domain context used by userspace LL threads and scheduler objects.
- **Risks/study notes:** Hard failure strategy (`k_panic`) on allocation/partition errors; LL heap sizing is explicitly TODO-coupled to module heap config.

## [sources/multimedia/sof/src/schedule/zephyr_twb_schedule.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/schedule/zephyr_twb_schedule.c)
- **Purpose:** Implements TWB (thread-with-budget) scheduler: per-task threads with LL-tick budget replenishment and priority demotion on budget exhaustion.
- **Important symbols/config:** `scheduler_twb_ll_tick`, `scheduler_twb_task_cb`, `twb_thread_fn`, `scheduler_twb_task_init`, budget fields (`cycles_granted/consumed/ref`), `CONFIG_TWB_THREAD_LOW_PRIORITY`.
- **Dependencies:** Zephyr runtime stats/time-slice/priority APIs, LL scheduler source task, SOF generic scheduler API.
- **Integration role:** Adds CPU-fairness/budget control layer for heavy tasks while sharing LL tick cadence.
- **Risks/study notes:** `start/period` inputs are not meaningfully used in scheduling decisions; budget conversions between ticks/cycles need careful validation under varying clock/tick settings.

