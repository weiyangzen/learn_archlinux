# Research: sources/virtualization-containers/qemu/trace/control-internal.h

Source group: `group-037004-44f408ceb116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/trace/control-internal.h`
- **Purpose:** Internal inline helpers/macros for trace event inspection and fast-path dynamic-state checks.
- **Important symbols/config:**
  - `extern int trace_events_enabled_count` global enabled-event counter.
  - `trace_event_is_pattern()`: checks `*` wildcard presence.
  - `trace_event_get_id/name/state_static()`: thin accessors with `assert`.
  - `trace_event_get_state_dynamic_by_id(id)`: macro using generated `_..._DSTATE` and `unlikely(...)`.
  - `trace_event_get_state_dynamic()`: runtime check via `*ev->dstate`.
- **Dependencies:** `TraceEvent` layout from `event-internal.h`; generated per-event macros (`_ID_DSTATE`).
- **Integration role:** Shared by control APIs and generated trace callsites; macro is optimized for very hot trace condition checks.
- **Risks:** Macro relies on naming conventions from codegen; bypasses asserts on fast path; correctness depends on `trace_events_enabled_count` staying consistent.
- **Study notes:** Compare macro expansion in generated `trace-*.h` to understand actual event-state check cost.

### `sources/virtualization-containers/qemu/trace/control-target.c`
- **Purpose:** Implements dynamic enable/disable for target-side trace events (init and runtime paths).
- **Important symbols/config:**
  - `trace_event_set_state_dynamic_init()`
  - `trace_event_set_state_dynamic()`
  - Both assert static-enabled event and update `trace_events_enabled_count` + `*ev->dstate`.
- **Dependencies:** `trace/control.h`, `TraceEvent` fields (`sstate`, `dstate`), global counter from `control.c`.
- **Integration role:** Backend-agnostic state mutator called from CLI/QMP/HMP control flow.
- **Risks:** Counter drift if any writer updates `dstate` outside these functions; comments mention removed vCPU property but type still `uint16_t*`.
- **Study notes:** Verify all state transitions route through these helpers (grep for direct `dstate` writes).

### `sources/virtualization-containers/qemu/trace/control.c`
- **Purpose:** Central trace control plane: event registration, iteration/filtering, CLI option parsing, backend initialization hooks.
- **Important symbols/config:**
  - Globals: `trace_events_enabled_count`, `event_groups`, `nevent_groups`, `next_id`, `next_vcpu_id`, `trace_opts_file`.
  - `qemu_trace_opts` defines `--trace` keys (`enable`, `events`, `file`).
  - Registration/lookup: `trace_event_register_group()`, `trace_event_name()`.
  - Iteration API: `trace_event_iter_init_*`, `trace_event_iter_next()`.
  - Enable path: `trace_enable_events()` + `do_trace_enable_events()`.
  - File config: `trace_init_events()`, `trace_init_file()`, `trace_opt_parse()`.
  - Backend init: `trace_init_backends()` for simple/ftrace/syslog.
- **Dependencies:** GLib (`g_renew`, `g_pattern_match_simple`), QEMU option/config/error/report/monitor layers, optional backend headers via `CONFIG_TRACE_*`.
- **Integration role:** Bridges user-facing controls (command line/help/config) to per-event dynamic state and backend-specific setup.
- **Risks:** Global mutable state not obviously synchronized; `trace_init_events()` exits process on file errors; `next_vcpu_id` exists but no visible increment here.
- **Study notes:** Track where `trace_event_register_group()` is invoked (generated trace init) and where `next_vcpu_id` is managed.

### `sources/virtualization-containers/qemu/trace/control.h`
- **Purpose:** Public trace-control API surface and state-check macros for the rest of QEMU.
- **Important symbols/config:**
  - `TraceEventIter` iterator state/filter struct.
  - Iterator APIs, event lookup, event listing, event enable/disable.
  - Fast check macros:
    - `trace_event_get_state(id)` (static + dynamic)
    - `trace_event_get_state_backends(id)` (static + backend aggregate)
  - Initialization/config APIs: `trace_init_backends`, `trace_init_file`, `trace_opt_parse`.
  - Includes `control-internal.h` for inline internals.
- **Dependencies:** `event-internal.h`, generated per-event macros (`id_ENABLED`, `id_BACKEND_DSTATE()`), `QemuOptsList`.
- **Integration role:** Main include for trace producers/consumers and management interfaces (QMP/HMP/CLI).
- **Risks:** Many APIs declared `static` in header but defined via included internal header; compile-time coupling to include order/macros.
- **Study notes:** Useful entrypoint to map trace lifecycle and call graph before diving into backends.

### `sources/virtualization-containers/qemu/trace/event-internal.h`
- **Purpose:** Defines core `TraceEvent` data structure and init-time dynamic-state setter declaration.
- **Important symbols/config:**
  - `TRACE_VCPU_EVENT_NONE` sentinel (`(uint32_t)-1`).
  - `TraceEvent { id, name, sstate, uint16_t *dstate }`.
  - `trace_event_set_state_dynamic_init()`.
- **Dependencies:** Consumers include control and generated trace code.
- **Integration role:** Shared ABI-like struct contract between generated trace-event metadata and control/backend code.
- **Risks:** `dstate` semantics are overloaded (bool/count); mismatch risk if callers assume pure boolean.
- **Study notes:** Inspect tracetool output to see exact storage allocation and initializer patterns for `dstate`.

### `sources/virtualization-containers/qemu/trace/ftrace.c`
- **Purpose:** Linux ftrace backend setup and write path.
- **Important symbols/config:**
  - `trace_marker_fd` global sink fd.
  - `find_mount()` scans `/proc/mounts` for `tracefs`/`debugfs`.
  - `ftrace_init()` enables `tracing_on`, opens `trace_marker`.
  - `ftrace_write()` formats and writes one marker line.
- **Dependencies:** Linux fs interfaces (`/proc/mounts`, `open`, `write`), `MAX_TRACE_STRLEN` from `ftrace.h`.
- **Integration role:** Optional backend initialized from `trace_init_backends()`, used by generated trace emission for ftrace backend.
- **Risks:** Permission handling falls back to `/dev/null` (tracing silently no-op for non-root in EACCES path); Linux-specific assumptions.
- **Study notes:** Check generated backend glue to confirm when `ftrace_write()` is called and argument formatting.

### `sources/virtualization-containers/qemu/trace/ftrace.h`
- **Purpose:** ftrace backend interface and small formatting helpers.
- **Important symbols/config:**
  - `MAX_TRACE_STRLEN 512`
  - stringizing macros `STR/_STR` (used in `fscanf` width macro composition).
  - declarations: `ftrace_init()`, `ftrace_write(...)`, `trace_marker_fd`.
- **Dependencies:** GLib printf attribute macro `G_GNUC_PRINTF`.
- **Integration role:** Included by control/backend glue and generated trace backend code.
- **Risks:** Shared `MAX_TRACE_STRLEN` name also exists in `simple.h` (separate compilation avoids conflict, but include-mix could clash).
- **Study notes:** Confirm include boundaries so duplicate macro names don’t collide.

### `sources/virtualization-containers/qemu/trace/meson.build`
- **Purpose:** Build-system orchestration for trace code generation and backend-specific artifacts.
- **Important symbols/config:**
  - Adds core sources: `control-target.c`, `trace-hmp-cmds.c`, `control.c`, optional `qmp.c`.
  - Iterates `trace-events` sources, generates per-group `trace-*.h/.c/.rs`.
  - Optional backend generation:
    - UST (`ust-events-h/c`)
    - DTrace (`.dtrace`, generated headers/objects)
    - source inclusion for `simple.c`/`ftrace.c` by `trace_backends`.
  - `trace-events-all` concatenation target, install conditioned on non-`nop`.
- **Dependencies:** `tracetool`, backend toolchain (`dtrace`, `lttng`), Meson options (`trace_backends`), project trace-events files.
- **Integration role:** Critical link between static trace event definitions and compiled runtime control/backends.
- **Risks:** Backend-specific tooling availability can break build; grouping/naming (`underscorify`) affects generated symbol names.
- **Study notes:** Generated outputs are key for understanding macros referenced in headers (`*_ENABLED`, `_ID_DSTATE`, backend dstate funcs).

### `sources/virtualization-containers/qemu/trace/qmp.c`
- **Purpose:** QMP API handlers for querying and changing trace event state.
- **Important symbols/config:**
  - `check_events(...)` validates unknown/disabled handling for exact name vs pattern.
  - `qmp_trace_event_get_state()` returns `TraceEventInfoList`.
  - `qmp_trace_event_set_state()` applies enable/disable, honoring `ignore_unavailable`.
- **Dependencies:** QAPI-generated types/commands, `Error` API, `control.h` iterator/state APIs.
- **Integration role:** Programmatic management interface used by external tooling/automation over QMP.
- **Risks:** Pattern path reports first disabled event only; list building uses prepend (output order reversed relative to iteration).
- **Study notes:** Cross-check QAPI schema for command argument semantics and client-visible error contracts.

### `sources/virtualization-containers/qemu/trace/simple.c`
- **Purpose:** “Simple” tracing backend with lock-free-ish ring buffer and dedicated writeout thread to trace file.
- **Important symbols/config:**
  - File format constants: `HEADER_MAGIC`, `HEADER_VERSION`, special event IDs (`HEADER_EVENT_ID`, `DROPPED_EVENT_ID`), record validity bit.
  - Buffering: `TRACE_BUF_LEN`, `TRACE_BUF_FLUSH_THRESHOLD`, globals `trace_buf`, `trace_idx`, `writeout_idx`, `dropped_events`.
  - Record pipeline: `trace_record_start/write_u64/write_str/finish`.
  - Threading/sync: `trace_lock`, cond vars, `writeout_thread()`, memory barriers (`smp_rmb/wmb`), atomics.
  - Control ops: `st_set_trace_file_enabled`, `st_set_trace_file`, `st_flush_trace_buffer`, `st_init_group`.
- **Dependencies:** GLib threads/atomics, QEMU clock/timer/helpers, trace iterator APIs from `control.h`.
- **Integration role:** Default file backend for high-volume event capture; consumes dynamic event state and generated event IDs.
- **Risks:** Concurrency complexity (ordering/barrier correctness critical); potential data loss when buffer full (tracked via dropped-event records); write failures mostly ignored (`unused fwrite` pattern).
- **Study notes:** If analyzing correctness/perf, focus on producer-consumer invariants around `trace_idx/writeout_idx` and valid-bit protocol.

### `sources/virtualization-containers/qemu/trace/simple.h`
- **Purpose:** Public interface for simple backend control and trace-record serialization helpers.
- **Important symbols/config:**
  - Backend controls: `st_*` functions (status, enable, filename, init, group init, flush).
  - `TraceBufferRecord { tbuf_idx, rec_off }` producer state.
  - Trace record write APIs for u64 and strings.
  - `MAX_TRACE_STRLEN 512`.
- **Dependencies:** Used by generated simple-backend trace emission code and HMP trace-file command handlers.
- **Integration role:** Contract between fast-path generated probe stubs and backend ring-buffer implementation.
- **Risks:** API misuse possible if caller forgets `trace_record_finish()` after `start()`.
- **Study notes:** Inspect generated `trace-*.c` to see canonical call sequence and argument packing layout.

### `sources/virtualization-containers/qemu/trace/trace-hmp-cmds.c`
- **Purpose:** Human Monitor Protocol commands/completions for trace control and inspection.
- **Important symbols/config:**
  - `hmp_trace_event()` delegates to QMP set-state API.
  - `hmp_info_trace_events()` queries QMP get-state and prints event states.
  - `hmp_trace_file()` (`CONFIG_TRACE_SIMPLE`) controls simple backend file on/off/flush/set.
  - Completion helpers: `info_trace_events_completion()`, `trace_event_completion()` using wildcard patterns.
- **Dependencies:** HMP monitor APIs, QDict parsing, QMP trace commands, `trace/control.h`, optional `trace/simple.h`.
- **Integration role:** CLI/interactive operator interface layered on top of same QMP/control primitives.
- **Risks:** Printed state collapses unavailable/disabled to `0` in display path; user-facing ambiguity.
- **Study notes:** Compare HMP UX vs QMP enum states for operational tooling consistency.

