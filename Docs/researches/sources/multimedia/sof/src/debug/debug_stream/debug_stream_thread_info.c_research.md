# Research: sources/multimedia/sof/src/debug/debug_stream/debug_stream_thread_info.c

Source group: `group-025827-b0d6532aaf90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/debug/debug_stream/CMakeLists.txt`
- **Purpose:** Build wiring for `debug_stream` feature units, each gated by Kconfig.
- **Important symbols/configuration:**
  - `add_local_sources_ifdef(CONFIG_SOF_DEBUG_STREAM_SLOT sof debug_stream_slot.c)`
  - `add_local_sources_ifdef(CONFIG_SOF_DEBUG_STREAM_THREAD_INFO sof debug_stream_thread_info.c)`
  - `add_local_sources_ifdef(CONFIG_SOF_DEBUG_STREAM_TEXT_MSG sof debug_stream_text_msg.c)`
- **Dependencies:** Relies on build macro `add_local_sources_ifdef` and Kconfig values being exported to build system.
- **Integration role:** Ensures only enabled debug-stream subfeatures contribute object files/footprint.
- **Risks:** Feature misconfiguration can silently exclude required source (e.g., text/thread producers without slot transport).
- **Study notes:** This is the compile-time choke point; all runtime behavior depends on these gates.

## `sources/multimedia/sof/src/debug/debug_stream/Kconfig`
- **Purpose:** Defines debug-stream feature toggles and policy knobs (slot mapping, per-core sections, thread info interval, assert forwarding).
- **Important symbols/configuration:**
  - Master: `SOF_DEBUG_STREAM_SLOT`
  - Slot index: `SOF_DEBUG_STREAM_SLOT_NUMBER` (`0..14`, default `3`)
  - Per-core section count: `SOF_DEBUG_STREAM_SLOT_FORCE_MAX_CPUS` (`1..MP_MAX_NUM_CPUS`, default `CORE_COUNT`)
  - Thread reporting: `SOF_DEBUG_STREAM_THREAD_INFO`, interval `SOF_DEBUG_STREAM_THREAD_INFO_INTERVAL` (`1..10s`)
  - Optional log summary: `SOF_DEBUG_STREAM_THREAD_INFO_TOTAL_CPU_LOAD_TO_LOG`
  - Text emission: `SOF_DEBUG_STREAM_TEXT_MSG`
  - Assert bridging: `SOF_DEBUG_STREAM_TEXT_MSG_ASSERT_PRINT` (depends on exception/assert config)
  - `select` side effects for thread feature: `INIT_STACKS`, `THREAD_MONITOR`, `THREAD_STACK_INFO`, `THREAD_RUNTIME_STATS`
- **Dependencies:** Tight coupling to Zephyr kernel/thread stats options and Intel ADSP memory window mapping (`MEMORY_WIN_2_SIZE` note).
- **Integration role:** Central feature contract between firmware build, ADSP slot layout, and host decoder tooling.
- **Risks:**
  - Wrong slot/window sizing breaks host visibility.
  - Large `FORCE_MAX_CPUS` shrinks per-core buffer and can degrade debug usefulness.
  - Assert behavior depends on `CONFIG_EXCEPTION_DUMP_HOOK_ONLY`.
- **Study notes:** Read this first to understand enabled codepaths and footprint/perf tradeoffs.

## `sources/multimedia/sof/src/debug/debug_stream/README.md`
- **Purpose:** Conceptual documentation for debug-stream versus `mtrace`, with enablement and usage flow.
- **Important symbols/configuration:** Calls out `CONFIG_SOF_DEBUG_STREAM_SLOT`, `...THREAD_INFO`, `...TEXT_MSG`; tool `tools/debug_stream/debug_stream.py`; API `ds_msg(...)`.
- **Dependencies:** Assumes ADSP debug window slot mapping and host-side Python decoder tool.
- **Integration role:** Explains producer (DSP) to consumer (host) data path and expected workflow.
- **Risks:** High-level doc may lag implementation details (record sizing, exception behavior, per-core partitioning nuances).
- **Study notes:** Good architecture primer; verify exact limits/behavior from C sources for implementation details.

## `sources/multimedia/sof/src/debug/debug_stream/debug_stream_slot.c`
- **Purpose:** Implements transport/storage layer: initializes debug-window slot layout and writes records into per-core circular buffers.
- **Important symbols/configuration:**
  - `debug_stream_get_slot()` with two modes:
    - Dynamic allocation via `CONFIG_INTEL_ADSP_DEBUG_SLOT_MANAGER` + `adsp_dw_request_slot`
    - Static slot index via `CONFIG_SOF_DEBUG_STREAM_SLOT_NUMBER`
  - `cpu_mutex[CONFIG_SOF_DEBUG_STREAM_SLOT_FORCE_MAX_CPUS]` spinlocks for per-core writes.
  - `debug_stream_slot_send_record(struct debug_stream_record *rec)`:
    - Rejects oversized records (`rec->size_words >= desc.buf_words`)
    - Writes record with wrap handling
    - Appends trailing size word sentinel
    - Sets `seqno` and mutates `size_words`
  - `debug_stream_slot_init()`:
    - Computes aligned header + section sizes from fixed `ADSP_DW_SLOT_SIZE`
    - Populates `section_desc[]`, initializes each ring (`next_seqno`, `w_ptr`)
  - `SYS_INIT(debug_stream_slot_init, APPLICATION, ...)`
- **Dependencies:** Zephyr spinlocks/init, ADSP debug window structs/descriptors, `arch_proc_id()`, shared debug-stream record/header definitions.
- **Integration role:** Core shared sink used by text and thread-info producers (`debug_stream_slot_send_record` is central API).
- **Risks:**
  - Very small per-core buffers when many sections are configured.
  - Writer updates `rec->size_words`; callers must tolerate in-place mutation.
  - No explicit reader synchronization shown here; host decoder must handle overwrite/ring behavior.
  - Potential index mismatch if runtime CPU id exceeds configured section count.
- **Study notes:** Record framing detail (data + trailing size marker) is key for host parser robustness.

## `sources/multimedia/sof/src/debug/debug_stream/debug_stream_text_msg.c`
- **Purpose:** Implements lightweight text record emission (`ds_msg`, `ds_vamsg`) plus optional exception/assert forwarding into debug stream.
- **Important symbols/configuration:**
  - `ds_vamsg()` formats into packed `{debug_stream_text_msg + char[128]}` and sends as `DEBUG_STREAM_RECORD_ID_TEXT_MSG`.
  - `ds_msg()` varargs wrapper.
  - Under `CONFIG_EXCEPTION_DUMP_HOOK`:
    - Per-CPU `ds_cpu_state` with larger `char[640]` exception buffer.
    - `ds_exception_dump()` accumulates formatted chunks, strips `" ** "` prefix, one-report policy.
    - `ds_exception_drain()` finalizes/pads and emits once (`reports_sent` guard).
    - `init_exception_dump_hook()` registers hooks via `arch_exception_set_dump_hook(...)`.
  - Under `CONFIG_SOF_DEBUG_STREAM_TEXT_MSG_ASSERT_PRINT`:
    - `assert_print(...)` sends to debug stream and optionally `vprintk` (depending on `CONFIG_EXCEPTION_DUMP_HOOK_ONLY`).
- **Dependencies:** C stdarg/stdio formatting, Zephyr exception hook API, debug-stream slot send API, per-CPU identity.
- **Integration role:** Human-readable diagnostics channel, especially useful during asserts/exceptions where normal logging may be constrained.
- **Risks:**
  - Message truncation (`128` normal path, `640` exception path).
  - Double-send possibility in `assert_print` flow (one inside conditional block and one after).
  - Single exception report per CPU may hide subsequent failures in burst scenarios.
- **Study notes:** Exception path is intentionally lossy for survivability; inspect host tool expectations for truncated/padded text.

## `sources/multimedia/sof/src/debug/debug_stream/debug_stream_thread_info.c`
- **Purpose:** Periodically captures per-core thread metadata (name/id, stack usage, CPU usage/load) and emits structured debug-stream records.
- **Important symbols/configuration:**
  - Limits/buffering:
    - `THREAD_INFO_MAX_THREADS 64`
    - `THREAD_INFO_INITIAL_RECORD_BUFFER_SIZE 256`
    - Dynamic growth via `thread_info_buf_realloc()`
  - Runtime-stats cache:
    - `previous[CONFIG_SOF_DEBUG_STREAM_SLOT_FORCE_MAX_CPUS]` tracks prior cycle counters for delta computation.
    - `thread_info_get_cycles()` and `thread_info_cpu_utilization()` derive per-thread usage (0..255 scale).
  - Stack metric:
    - `thread_info_stack_level()` via `k_thread_stack_space_get` (0..255 scale).
  - Collection:
    - `thread_info_get(core, bufd)` builds `thread_info_record_hdr`, walks threads with `k_thread_foreach_unlocked_filter_by_cpu`.
    - `cleanup_old_thread_cycles()` removes stale cache entries.
  - Execution model:
    - One worker thread per configured section/core (`info_thread[]`), optional CPU pinning (`CONFIG_SCHED_CPU_MASK`), sleep interval from `CONFIG_SOF_DEBUG_STREAM_THREAD_INFO_INTERVAL`.
    - Started in `thread_info_start()` via `SYS_INIT`.
- **Dependencies:** Zephyr thread/runtime APIs, SOF allocator (`rmalloc/rfree`), debug-stream send API, SMP/pinning config.
- **Integration role:** Continuous telemetry producer into same debug-stream slot consumed by host decoder; complements text messages with structured live health data.
- **Risks:**
  - `all_cycles` used as divisor; no explicit zero-check visible before utilization math.
  - Best-effort unlocked thread iteration can race with thread lifecycle.
  - Per-core dedicated threads add overhead; interval too small increases noise/cost.
  - If thread count exceeds cap, telemetry is incomplete.
- **Study notes:** Data is encoded as compact percentages (`uint8_t` scale), not exact percentages; host decoding should map `0..255` consistently.

