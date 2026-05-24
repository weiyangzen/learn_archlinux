# Research: sources/multimedia/sof/src/include/sof/debug/telemetry/performance_monitor.h

Source group: `group-025893-fed60565f48f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/debug/telemetry/performance_monitor.h`

**Purpose**
- Declares the firmware-side API and data layout for performance telemetry records, including component-level and optional I/O-level counters.
- Exposes compile-time-gated interfaces so code can call telemetry hooks even when the feature is disabled (via no-op stubs).

**Important symbols / configuration**
- `WIN3_MBASE`, `ADSP_PMW`: map Memory Window 3 base and uncached pointer access for telemetry storage.
- `CONFIG_SOF_TELEMETRY_PERFORMANCE_MEASUREMENTS`: enables component/global performance APIs (`perf_data_getnext`, `get_performance_data`, `reset_performance_counters`, etc.).
- Disabled path provides inline no-op implementations returning neutral values (`0`, `NULL`, `IPC4_PERF_MEASUREMENTS_DISABLED`).
- `CONFIG_SOF_TELEMETRY_IO_PERFORMANCE_MEASUREMENTS`: enables I/O telemetry structures and APIs.
- `struct io_perf_data_item` (`__packed`): bitfield metadata + `uint64_t data` counter.
- I/O enums standardize direction, power state/mode, and interface IDs (`IO_PERF_*`).

**Dependencies**
- `ipc4/base_fw.h` for IPC4 enum/types (`ipc4_perf_measurements_state_set`, global perf structs).
- Zephyr/SoC macros and cache helpers used by memory mapping (`DT_*`, `sys_cache_uncached_ptr_get`, `WIN3_OFFSET` from elsewhere).
- `bool`, fixed-width integers, packed struct semantics, compiler bitfield layout behavior.

**Integration role**
- Acts as the contract between telemetry producers (components, I/O drivers, IPC/transport paths) and shared-memory consumers (host/firmware debug interfaces).
- Supports lifecycle/state operations: allocate slot, init/update, query global snapshots, reset/enable/disable counters, and slot release.

**Risks**
- ABI fragility from `__packed` + bitfields (compiler/endianness/layout assumptions).
- `perf_items[0]` flexible-tail pattern is non-modern style; callers must size buffers correctly.
- Concurrency risk: `io_perf_monitor_update_data` explicitly assumes single user per slot.
- Feature-disabled stubs can hide missing telemetry wiring in builds/tests.
- Raw memory-window pointer math depends on correct base/offset and window sizing.

**Study notes**
- Verify implementations for locking/allocation policy and removal semantics (`is_removed`) in corresponding `.c` files.
- Confirm host parser expectations for record layout and ID meanings.
- Trace `WIN3_OFFSET` origin and MW3 capacity limits to understand slot exhaustion behavior.

---

### FILE: `sources/multimedia/sof/src/include/sof/debug/telemetry/telemetry.h`

**Purpose**
- Defines core telemetry data structures for the debug memory window and the timing/utilization tracking interface.
- Provides timestamp abstraction and queue model used for averaged performance/utilization computation.

**Important symbols / configuration**
- `SOF_DW_TELEMETRY_SLOT` (default `1`) when `CONFIG_INTEL_ADSP_DEBUG_SLOT_MANAGER` is not set.
- Averaging constants: `SOF_AVG_PERF_MEAS_DEPTH` (`64`), `SOF_AVG_PERF_MEAS_PERIOD` (`16`).
- `struct system_tick_info` (`__packed`): per-core counters/utilization peaks and historical values.
- `struct telemetry_wnd_data` (`__packed`): current exported window schema; currently includes `separator_1` + `system_tick_info[CONFIG_MAX_CORE_COUNT]`, with commented placeholders documenting intended field order expansion.
- `struct telemetry_perf_queue`: circular queue state (`elements`, `index`, `full`, `size`, `sum`) for average calculations.
- `telemetry_timestamp` macro selects `timing_counter_get` when `CONFIG_TIMING_FUNCTIONS`, else `sof_cycle_get_64`.

**Dependencies**
- `ipc4/base_fw.h` and build configs like `CONFIG_MAX_CORE_COUNT`.
- Zephyr timing API when `__ZEPHYR__`.
- Under debug slot manager config, optional accessor `telemetry_get_systick_info_ptr()` is exposed.

**Integration role**
- Serves as ABI/schema header for telemetry data written by firmware and read by diagnostics/host tooling.
- `telemetry_update(begin_ccount, current_ccount)` is the update entry point for periodic timing/utilization accounting.

**Risks**
- Shared-memory ABI is sensitive to field order/packing; comments explicitly warn alignment/order must be preserved.
- Queue `sum` growth and integer-width assumptions should be validated against long uptimes/high-rate updates.
- Timestamp source changes with config can alter measurement characteristics; mixed builds may produce non-comparable numbers.
- Partial schema (many commented future sections) implies potential version drift between producer and consumer if not tightly versioned.

**Study notes**
- Inspect implementation of `telemetry_update` to confirm averaging algorithm, overflow handling, and per-core synchronization.
- Check where separators are written/validated and how host-side parser identifies structure version.
- Validate that all consumers treat this as packed binary ABI, not native-struct with compiler-dependent padding.

