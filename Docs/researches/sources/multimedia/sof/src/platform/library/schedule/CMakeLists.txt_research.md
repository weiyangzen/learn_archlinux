# Research: sources/multimedia/sof/src/platform/library/schedule/CMakeLists.txt

Source group: `group-026019-214ed14bbb85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/library/schedule/CMakeLists.txt`
- **Purpose**: Registers the platform schedule library sources for the `sof` target.
- **Important symbols/configuration**: `add_local_sources(sof ...)` includes `schedule.c`, `ll_schedule.c`, `edf_schedule.c`.
- **Dependencies**: CMake build macros from the SOF build system (`add_local_sources`).
- **Integration role**: Defines compile-time composition of the scheduling subsystem in this platform library.
- **Risks**: Missing/extra file entries here silently change which scheduler implementations are linked.
- **Study notes**: This file is the entry point for understanding which scheduler variants are active in this build slice.

### `sources/multimedia/sof/src/platform/library/schedule/edf_schedule.c`
- **Purpose**: Implements an EDF scheduler adapter for the testbench/platform layer, including task init, queueing, cancel/free, and scheduler registration.
- **Important symbols/configuration**:  
  - `struct edf_schedule_data { struct list_item list; uint32_t clock; }` (queue container; `clock` currently unused here).  
  - Global `static struct edf_schedule_data *sch`.  
  - Ops table `schedule_edf_ops` wired into `scheduler_init(...)`.  
  - Entry points: `schedule_task_init_edf()`, `scheduler_init_edf()`.
- **Dependencies**: SOF task/scheduler abstractions (`rtos/task.h`, `sof/schedule/edf_schedule.h`), list helpers, heap allocation (`malloc/free`), trace macros.
- **Integration role**: Registers EDF behavior via `scheduler_init(SOF_SCHEDULE_EDF, ...)`; tasks are initialized through generic `schedule_task_init(...)` then extended with EDF private data.
- **Risks**:  
  - No `malloc` null checks (`sch`, `edf_pdata`) before dereference/use.  
  - `schedule_edf_task()` executes immediately and completes synchronously; not a true deferred/time-aware EDF flow in this file.  
  - `start`/`period` ignored; deadline semantics likely incomplete in this implementation slice.  
  - `task->ops.complete` is copied but not invoked here.
- **Study notes**: Read alongside `sof/schedule/edf_schedule.h` for `edf_sch_get_pdata/set_pdata` and expected EDF metadata lifecycle.

### `sources/multimedia/sof/src/platform/library/schedule/ll_schedule.c`
- **Purpose**: Implements low-latency (LL) scheduler glue with a global task list and a manual run loop (`schedule_ll_run_tasks`).
- **Important symbols/configuration**:  
  - Global `static struct list_item sched_list`.  
  - `schedule_ll_run_tasks()` iterates queued tasks, runs them, and re-queues if state remains `RUNNING`.  
  - Ops table `schedule_ll_ops`.  
  - Entry points: `schedule_task_init_ll()`, `scheduler_init_ll()`.
- **Dependencies**: SOF scheduler/task APIs, list macros, C stdlib/stdio, trace macros; LL domain type from `ll_schedule_domain.h` (parameter currently unused in init).
- **Integration role**: Registers LL scheduler type via `scheduler_init(SOF_SCHEDULE_LL_TIMER, ...)`; separate runner drives execution over `sched_list`.
- **Risks**:  
  - `start`/`period` are ignored in `schedule_ll_task()`; timing behavior is external/manual.  
  - `schedule_ll_task_cancel/free()` unconditionally `list_item_del`; safety depends on list utility tolerating non-linked nodes.  
  - `domain` argument unused in `scheduler_init_ll`, suggesting partial/stubbed integration.  
  - No synchronization shown around global list mutation/iteration.
- **Study notes**: This looks testbench-oriented rather than full RT runtime scheduling; inspect caller that invokes `schedule_ll_run_tasks()` to understand execution cadence.

### `sources/multimedia/sof/src/platform/library/schedule/schedule.c`
- **Purpose**: Provides common scheduler registry and base task initialization used by EDF/LL implementations.
- **Important symbols/configuration**:  
  - `static struct schedulers *testbench_schedulers_ptr` and accessor `arch_schedulers_get()`.  
  - `schedule_task_init(...)` sets core task metadata/state and validates `type < SOF_SCHEDULE_COUNT`.  
  - `scheduler_register(...)` lazily allocates the scheduler container and appends scheduler instances.  
  - `scheduler_init(...)` allocates/populates `struct schedule_data` then registers it.
- **Dependencies**: SOF scheduler/task/list abstractions, `calloc`, error codes (`-EINVAL`).
- **Integration role**: Central backbone for per-type schedulers; EDF and LL both call into this file to register ops/data and initialize tasks consistently.
- **Risks**:  
  - No allocation failure checks for `calloc` in `scheduler_register()` and `scheduler_init()`.  
  - Global registry pointer is mutable global state; concurrency assumptions are implicit.
- **Study notes**: This file is the key join point between scheduler-specific adapters and global scheduler discovery (`arch_schedulers_get`).

