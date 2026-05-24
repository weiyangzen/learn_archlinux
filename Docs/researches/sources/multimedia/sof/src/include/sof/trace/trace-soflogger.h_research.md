# Research: sources/multimedia/sof/src/include/sof/trace/trace-soflogger.h

Source group: `group-025902-835b7af6aefa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/trace/dma-trace.h`
- Purpose: Declares the DMA-trace transport interface and state used to move runtime trace data from firmware memory to host-visible buffers.
- Important symbols/configuration: `struct dma_trace_buf` (ring-buffer pointers/counters), `struct dma_trace_data` (DMA SG config, copy state, stream tags, lock, dropped counter, host time delta), APIs `dma_trace_init_early/init_complete/host_buffer/enable/disable/flush/on/off`, event writers `dtrace_event*`, helpers `dma_trace_initialized()`, `dma_trace_data_get()`, `dtrace_calc_buf_margin()`.
- Dependencies: DMA types (`sof/lib/dma.h`), RTOS task/lock/SOF globals (`rtos/task.h`, `rtos/spinlock.h`, `rtos/sof.h`), IPC trace position (`ipc/trace.h`), `sof_get()` global object access.
- Integration role: Serves as the boundary between generic trace generation and host log collection; shared via `sof_get()->dmat` and likely consumed by trace core when DMA backend is active.
- Risks: Pointer/ring-buffer arithmetic correctness, lock coverage around `avail`/pointers and `copy_in_progress`, alignment constraints via `dma_copy_align`, silent data loss via `dropped_entries`, potential state mismatch between `stream_tag` and `active_stream_tag`.
- Study notes: Check implementation for wraparound logic, lock discipline, and how `time_delta`/`posn` are updated; confirm when `dtrace_event_atomic()` is required vs non-atomic path.

### `sources/multimedia/sof/src/include/sof/trace/trace-boot.h`
- Purpose: Defines fixed numeric trace codes for bootloader and early-boot phases before full trace infrastructure is available.
- Important symbols/configuration: Bootloader milestones (`TRACE_BOOT_LDR_*`), parser milestones (`*_PARSE_*`), grouped domains (`TRACE_BOOT_START/ARCH/SYS/PLATFORM`), and subsystem/platform-specific offsets (heap, timer, DMA, IPC, DMA trace, etc.).
- Dependencies: Header-only macro constants; no runtime dependencies.
- Integration role: Provides stable event IDs for low-level boot diagnostics and postmortem analysis when regular dictionary logging is not yet initialized.
- Risks: ID collision/regression if ranges are extended inconsistently; no type safety or compile-time namespace enforcement beyond naming.
- Study notes: Trace where these constants are emitted and how host-side tooling decodes them, to verify coverage of early failure points.

### `sources/multimedia/sof/src/include/sof/trace/trace-soflogger.h`
- Purpose: Core SOF logging macro layer implementing dictionary-based trace emission, filtering, log-level routing, and backend-specific behavior (firmware, Zephyr, host-library builds).
- Important symbols/configuration: `struct trace_filter`; `_DECLARE_LOG_ENTRY` (places metadata in `.static_log.*`); `_TRACE_EVENT_MAX_ARGUMENT_COUNT` (4); log dispatch APIs (`trace_log_filtered/unfiltered`, `_log_sofdict`, `mtrace_*`); high-level macros (`trace_*_with_ids`, `tr_*`, `trace_dev_*`, `mtrace_printf`); compile-time checks for arg count and `uint32_t` arg size.
- Dependencies: SOF global state (`sof_get()`), trace context (`struct tr_ctx`), preprocessor meta helpers (`META_*`), user log levels (`user/trace.h`), platform trace hooks, optional Zephyr/`printk`, optional libc `fprintf/gettimeofday` for `CONFIG_LIBRARY`.
- Integration role: This is the primary formatting/transport abstraction behind most firmware trace calls; bridges dictionary logs, optional shared-memory duplication, and host-friendly decoding.
- Risks: Heavy macro indirection can hide behavior; strict argument limits/types may break callsites; conditional backends (`CONFIG_TRACE*`, `CONFIG_TRACEM`, `CONFIG_LIBRARY`, `__ZEPHYR__`) can diverge behavior; `mtrace_printf` casts `&log_entry` to `uint32_t` (architecture-width sensitivity outside expected targets).
- Study notes: Read implementations of `trace_log_filtered()`, `_log_sofdict()`, and dictionary extraction tooling (`smex` path) to understand packet format, filter matching, and duplication policy.

### `sources/multimedia/sof/src/include/sof/trace/trace.h`
- Purpose: Top-level trace facade selecting the active logging backend and exposing common trace context/types/macros to the rest of firmware.
- Important symbols/configuration: Hard requirement for `RELATIVE_FILE`; backend selection by `CONFIG_ZEPHYR_LOG`, `CONFIG_TRACE`, `CONFIG_LIBRARY`; no-op fallbacks when tracing is disabled; `struct tr_ctx`; `DECLARE_TR_CTX`; default invalid IDs/classes (`_TRACE_INV_ID`, `_TRACE_INV_CLASS`).
- Dependencies: SOF common/runtime headers, Zephyr logging (when enabled), `trace-soflogger.h` (when `CONFIG_TRACE`), `trace-boot.h`, UUID support for some configs.
- Integration role: Central include used by subsystems to call `tr_err/tr_warn/tr_info/tr_dbg` uniformly, while build config decides whether messages route to SOF dictionary trace, Zephyr logging, or are compiled out.
- Risks: Build-time misconfiguration (missing `RELATIVE_FILE`) is fatal by design; behavior changes significantly across configs, which can mask bugs in untested combinations; disabled-trace builds may hide side effects accidentally placed in trace arguments.
- Study notes: Audit build system definitions for `RELATIVE_FILE` and config matrix coverage; verify that critical logs use macros that still emit under intended configs (`CONFIG_TRACEE`, `CONFIG_TRACEV`, etc.).

