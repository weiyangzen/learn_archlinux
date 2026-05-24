# Research: sources/multimedia/sof/src/debug/telemetry/performance_monitor.c

Source group: `group-025829-e77c1e2ee329`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/sof/src/debug/telemetry/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/debug/telemetry/CMakeLists.txt)
- **Purpose**: Build-time wiring for telemetry sources.
- **Important symbols/config**:
  - `add_local_sources_ifdef(CONFIG_SOF_TELEMETRY sof telemetry.c)`
  - `add_local_sources_ifdef(CONFIG_SOF_TELEMETRY_PERFORMANCE_MEASUREMENTS sof performance_monitor.c)`
- **Dependencies**: Kconfig flags decide compilation units; no unconditional source inclusion.
- **Integration role**: Ensures base telemetry can exist without component perf monitor; perf monitor is an optional extension.
- **Risks**: If `CONFIG_SOF_TELEMETRY_PERFORMANCE_MEASUREMENTS=y` but `CONFIG_SOF_TELEMETRY=n`, this file still requests `performance_monitor.c` (validity depends on broader Kconfig coupling and symbol visibility).
- **Study notes**: This is the entry point to understand feature slicing: runtime behavior is gated again in C with `#ifdef`s.

### [sources/multimedia/sof/src/debug/telemetry/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/debug/telemetry/Kconfig)
- **Purpose**: Defines telemetry feature flags and user-facing semantics.
- **Important symbols/config**:
  - `SOF_TELEMETRY`: master toggle; depends on `!SOF_USERSPACE_LL`; mentions MW2 usage and scheduler impact.
  - `SOF_TELEMETRY_PERFORMANCE_MEASUREMENTS`: component-level copy-time measurement; stored in MW3 slots; bounded by `PERFORMANCE_DATA_ENTRIES_COUNT`.
  - `SOF_TELEMETRY_IO_PERFORMANCE_MEASUREMENTS`: bus/interface throughput counters; generally IPC-enabled.
- **Dependencies**: Hardware/debug-window path (`ADSP_MW`) implied; userspace low-latency simulation excluded for main telemetry.
- **Integration role**: Controls which telemetry subsystems are compiled and active.
- **Risks**: Memory-window slot limits can silently cap measured entities; enabling telemetry may perturb performance measurements.
- **Study notes**: Read Kconfig help text as contract for IPC/debug tooling expectations (MW2 vs MW3 data planes).

### [sources/multimedia/sof/src/debug/telemetry/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/debug/telemetry/README.md)
- **Purpose**: High-level architecture and operator guidance.
- **Important symbols/config**: Documents `CONFIG_SOF_TELEMETRY*` flags, `PERFORMANCE_DATA_ENTRIES_COUNT`, MW2/MW3 extraction via `sof-logger`/IPC.
- **Dependencies**: Assumes ADSP memory-window support and host-side tooling.
- **Integration role**: Connects component hooks (`comp_copy()` timing), scheduler stats, and I/O counters to host-visible debug data.
- **Risks**: Potential doc/code drift (e.g., stated interfaces, extraction flow, or slot mechanics may lag implementation details).
- **Study notes**: Useful orientation before code tracing; treat as conceptual map, not source of exact struct/API truth.

### [sources/multimedia/sof/src/debug/telemetry/performance_monitor.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/debug/telemetry/performance_monitor.c)
- **Purpose**: Implements component and optional I/O performance data lifecycle, storage, and IPC export.
- **Important symbols/config**:
  - `PERFORMANCE_DATA_ENTRIES_COUNT = CONFIG_MEMORY_WIN_3_SIZE / sizeof(struct perf_data_item_comp)`.
  - Global storage: `perf_data` mapped to `ADSP_PMW`; allocator state in `performance_data_bit_array` + `performance_data_bitmap`.
  - State machine: `perf_measurements_state` (`DISABLED/STOPPED/STARTED/PAUSED`).
  - IPC export: `get_performance_data()`, `get_extended_performance_data()`.
  - Control: `enable_performance_counters()`, `disable_performance_counters()`, `reset_performance_counters()`.
  - Optional I/O monitor (`CONFIG_SOF_TELEMETRY_IO_PERFORMANCE_MEASUREMENTS`): `io_perf_monitor_ctx`, slot alloc/free, state transitions, per-interface counters.
- **Dependencies**:
  - Zephyr `sys_bitarray` + `k_spinlock`.
  - ADSP debug/memory windows (`ADSP_PMW`, `ADSP_DW` or debug slot manager path).
  - IPC4/base FW and library manifest traversal (`basefw_vendor_get_manifest`, `lib_manager_get_library_manifest`, `ipc4_get_comp_dev`).
  - Telemetry systick source via `telemetry_get_systick_info_ptr()`.
- **Integration role**:
  - Bridges runtime component instances to host-queryable perf records.
  - Re-initializes per-component counters when measurement is enabled.
  - Combines per-core scheduler utilization data with per-component metrics into unified IPC payloads.
- **Risks**:
  - Concurrency assumptions: some updates rely on “single writer per slot” comments rather than strict locking.
  - Temporary placeholder in extended stats (`total_dsp_cycles[...] = 1`) can mislead consumers.
  - Capacity-bound bitmap allocator can fail silently at scale (returns `NULL`/failure when full).
  - Deferred deletion model (`is_removed` until disabled) may retain stale records longer than expected.
- **Study notes**:
  - Track compile-time path differences with/without `CONFIG_INTEL_ADSP_DEBUG_SLOT_MANAGER`.
  - Verify consumer-side expectations for `perf_item_count` composition (core entries first, then component entries).
  - IO monitor functions `start/pause/disable` are mostly stubs; behavior is currently minimal.

### [sources/multimedia/sof/src/debug/telemetry/telemetry.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/debug/telemetry/telemetry.c)
- **Purpose**: Initializes telemetry debug window data and updates per-core systick/utilization metrics at runtime.
- **Important symbols/config**:
  - Core counters: `telemetry_systick_counter[CONFIG_MAX_CORE_COUNT]`.
  - Init path: `telemetry_init()` (slot allocation/descriptor setup, zeroing `system_tick_info`).
  - Update path: `telemetry_update(begin_stamp, current_stamp)` updates elapsed/max/last ccount and perf stats.
  - Perf averaging helpers under `CONFIG_SOF_TELEMETRY_PERFORMANCE_MEASUREMENTS`:
    - ring-like queue `telemetry_perf_queue_append()` / `telemetry_perf_queue_avg()`
    - period control via `SOF_AVG_PERF_MEAS_PERIOD` and depth `SOF_AVG_PERF_MEAS_DEPTH`.
  - Optional API: `telemetry_get_systick_info_ptr()` when debug slot manager is enabled.
- **Dependencies**:
  - CPU/core APIs (`cpu_get_id`), IPC trace logging, ADSP debug window APIs, Zephyr init.
  - Struct/layout contracts in `telemetry.h` and memory-window definitions.
- **Integration role**:
  - Produces the scheduler-side metrics later consumed by performance monitor IPC exports.
  - Registers via `SYS_INIT(... APPLICATION, CONFIG_APPLICATION_INIT_PRIORITY)` for early runtime availability.
- **Risks**:
  - Arithmetic uses 32-bit stamp deltas; wrap behavior is implicit.
  - Peak 4k/8k counters are periodically reset by bitmask intervals, which may surprise downstream analytics.
  - Dual-path slot management (`ADSP_DW` direct vs slot manager) increases configuration-specific behavior differences.
- **Study notes**:
  - This file is the “producer” of per-core utilization; `performance_monitor.c` is the “aggregator/exporter`.
  - Confirm where `telemetry_update()` is invoked in scheduler/tick flow to understand measurement cadence.

