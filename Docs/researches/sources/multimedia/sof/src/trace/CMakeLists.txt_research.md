# Research: sources/multimedia/sof/src/trace/CMakeLists.txt

Source group: `group-026090-876d203494db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/trace/CMakeLists.txt`
- **Purpose**: Build gating for trace implementation sources.
- **Important symbols/configuration**:
  - `if(CONFIG_TRACE)`: compile trace sources only when trace feature is enabled.
  - `add_local_sources(sof dma-trace.c trace.c)`: adds both DMA transport and trace frontend logic into `sof` target.
- **Dependencies**: Build system depends on Kconfig-provided `CONFIG_TRACE`.
- **Integration role**: Single switch controlling whether trace subsystem object files are linked at all.
- **Risks**:
  - If `CONFIG_TRACE` is off, any runtime/path expecting trace APIs must be guarded elsewhere.
- **Study notes**:
  - This file is intentionally minimal; behavior is fully driven by Kconfig and source internals.

### `sources/multimedia/sof/src/trace/Kconfig`
- **Purpose**: Defines trace feature set, runtime filtering behavior, and optional Zephyr log backend over SOF probes.
- **Important symbols/configuration**:
  - Core: `TRACE`, `TRACEV`, `TRACEE`, `TRACEM`.
  - Filtering: `TRACE_FILTERING`, `TRACE_FILTERING_VERBOSITY`, `TRACE_FILTERING_ADAPTIVE`.
  - Adaptive tuning: `TRACE_RECENT_ENTRIES_COUNT`, `TRACE_RECENT_TIME_THRESHOLD`, `TRACE_RECENT_MAX_TIME`, `TRACE_BURST_COUNT`.
  - Zephyr backend: `LOG_BACKEND_SOF_PROBE`, auto-enable option, dictionary/text/MIPI-SYST output selection.
- **Dependencies**:
  - Many entries `depends on TRACE`; probe backend depends on Zephyr `LOG`.
  - `LOG_BACKEND_SOF_PROBE_OUTPUT_DICTIONARY` selects `LOG_DICTIONARY_SUPPORT`.
- **Integration role**:
  - Controls compile-time inclusion and runtime filtering semantics used by `trace.c`.
  - Provides policy knobs for flood suppression and verbosity handling.
- **Risks**:
  - Aggressive adaptive settings can hide repeated failure signals.
  - Help text notes `%_` parameters are ignored for repeat comparison, so distinct value-bearing logs may be suppressed together.
  - Mixed defaults (`TRACE` default `n` for `ZEPHYR_SOF_MODULE`, else `y`) can surprise cross-platform builds.
- **Study notes**:
  - Runtime override path (`sof-logger -F`) disables adaptive suppression behavior.
  - Probe backend options indicate alternate log transport independent from mailbox/DMA trace path.

### `sources/multimedia/sof/src/trace/dma-trace.c`
- **Purpose**: Implements DMA-backed trace buffering/transport, including initialization, periodic DMA copy, ring-buffer writes, and emergency mailbox flush.
- **Important symbols/configuration**:
  - Task worker: `trace_work()` periodically moves local trace buffer data to host via `dma_copy_to_host`.
  - Initialization split:
    - `dma_trace_init_early()` allocates state and IPC message early for pre-DMA logging.
    - `dma_trace_init_complete()` creates DMA copy context and schedules LL task.
  - Buffer lifecycle: `dma_trace_buffer_init()`, `dma_trace_buffer_free()`.
  - Runtime control: `dma_trace_enable()/disable()`, `dma_trace_on()/off()`.
  - Producers: `dtrace_event()` (locked + scheduling logic), `dtrace_event_atomic()` (atomic path).
  - Overflow/drop logic: `dtrace_calc_buf_overflow()`, `dtrace_add_event()`, `dropped_entries` reporting.
  - Emergency path: `dma_trace_flush()` copies pending ring data to mailbox area.
- **Dependencies**:
  - DMA subsystem (`dma_copy_*`, channel control, SG config/attributes).
  - Scheduler (`schedule_task*`, `reschedule_task`, LL timer task).
  - IPC (`ipc_msg_send`, trace position message setup).
  - Cache maintenance (`dcache_invalidate/writeback_region`) and spinlocks.
  - Platform/core ID APIs for primary-core scheduling behavior.
- **Integration role**:
  - Core transport engine beneath higher-level logging in `trace.c`.
  - Bridges trace producers to host-visible buffers with periodic and threshold-triggered draining.
- **Risks**:
  - Concurrency complexity around `copy_in_progress`, lock boundaries, and cross-core producers.
  - Dropped logs under sustained burst/overflow; only summarized later.
  - Correctness depends on DMA alignment attributes and cache coherency operations.
  - `dma_trace_disable()` stops DMA and optionally frees host SG, but local buffer persistence assumes expected enable/disable ordering.
- **Study notes**:
  - Banner messages include ABI/source hash for log-file identity validation.
  - Size guard in `dtrace_event*` (`length > DMA_TRACE_LOCAL_SIZE / 8`) limits single event size.

### `sources/multimedia/sof/src/trace/trace.c`
- **Purpose**: High-level trace formatting/filtering/control: builds log packets, applies runtime filters, updates per-context levels, and routes to DMA trace (plus mailbox dictionary duplication on non-Zephyr).
- **Important symbols/configuration**:
  - Packet layout helpers: `MESSAGE_SIZE`, `PAYLOAD_OFFSET`, `put_header()`.
  - Logging paths:
    - `trace_log_unfiltered()`
    - `trace_log_filtered()` with verbosity and adaptive flood filtering.
    - Shared serializer: `dma_trace_log()`.
  - Adaptive structures (when enabled): `recent_log_entry`, per-core `recent_trace_context`.
  - Adaptive logic: `trace_filter_flood()`, `emit_recent_entries()`, `emit_suppressed_entry()`.
  - Runtime filter update APIs: `trace_filter_fill()`, `trace_filter_update()`, plus global/instance helpers.
  - Trace toggles/flush: `trace_on/off()`, `trace_flush_dma_to_mbox()`.
  - Init: `trace_init()` allocates state, initializes mailbox buffer (non-Zephyr), and calls `dma_trace_init_early()`.
  - Non-Zephyr mailbox dict path: `mtrace_event()`, `mtrace_dict_entry*()`, `_log_sofdict()`.
- **Dependencies**:
  - DMA trace backend (`dtrace_event*`, `dma_trace_*`).
  - IPC component registry/list traversal for instance-level filter updates.
  - CPU timestamp source (`sof_cycle_get_64_safe`), spinlocks, mailbox/cache APIs.
  - Compile-time config gates for filtering and Zephyr differences.
- **Integration role**:
  - Central policy layer between logging macros/contexts (`tr_ctx`) and low-level transport.
  - Owns runtime mutability of log levels and adaptive suppression behavior.
- **Risks**:
  - Adaptive suppression can mask high-frequency issues; mitigation exists via emitted suppression summaries and user override.
  - Filter update correctness depends on proper IPC component typing and UUID/component/pipe matching.
  - Casts of log entry pointers to `uint32_t` assume address-width conventions compatible with ABI expectations.
- **Study notes**:
  - `trace_filter_update()` sets `user_filter_override`, disabling adaptive filtering after user runtime changes.
  - Global trace contexts come from linker section iteration (`_trace_ctx_start/_end`), important for understanding level propagation.

