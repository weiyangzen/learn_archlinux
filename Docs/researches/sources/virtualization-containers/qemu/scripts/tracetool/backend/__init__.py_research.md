# Research: sources/virtualization-containers/qemu/scripts/tracetool/backend/__init__.py

Source group: `group-036642-2c23e08c4dd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/__init__.py`
- **Purpose:** Backend registry/dispatcher for `tracetool`; discovers backend modules, validates names, and invokes backend `generate_*` hooks by output format.
- **Important symbols/configuration:**  
  - `get_list(only_public=False)`: returns `("nop", "Tracing disabled.")` plus discovered backends; uses module docstring first line as description.  
  - `exists(name)`: supports `nop`, normalizes `-` to `_`, checks importability.  
  - `Wrapper(backends, format)`: normalizes names, asserts backend/format existence, aggregates `check_trace_event_get_state` from backend attribute `CHECK_TRACE_EVENT_GET_STATE`.  
  - `_run_function(name, ...)`: dynamically calls `generate_<format>*` functions if present, optionally filtered by `CHECK_TRACE_EVENT_GET_STATE`.
- **Dependencies:** `os.listdir`, `tracetool.try_import`, `tracetool.format.exists`, backend module attributes/functions.
- **Integration role:** Central fan-out layer connecting trace format generation flow to concrete backends (C/Rust/header phases).
- **Risks:** Discovery is filesystem-based; unexpected files can be skipped silently. Uses `assert` for validation (can be disabled with Python optimization). Dynamic name dispatch can hide missing hooks until runtime.
- **Study notes:** Hyphen/underscore normalization is canonical; optional hook model means “absence = no output,” which is intentional.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/dtrace.py`
- **Purpose:** DTrace/SystemTap backend generator for C headers and Rust-side probe wiring.
- **Important symbols/configuration:**  
  - `PUBLIC = True`.  
  - `PROBEPREFIX`, `BINARY` globals with guard accessors `probeprefix()`/`binary()` (raise if unset).  
  - `generate_h_begin`: includes group-specific dtrace header, forces `SDT_USE_VARIADIC`, defines fallback `QEMU_<EVENT>_ENABLED()`.  
  - `generate_h`: emits `QEMU_<EVENT>(args)`.  
  - `generate_*_backend_dstate`: emits enabled checks (`QEMU_<EVENT>_ENABLED()` in C, semaphore check in Rust).  
  - `generate_rs_begin`: declares extern semaphore symbols for non-`disable` events.
- **Dependencies:** `tracetool.out`, dtrace-generated headers/objects, Rust `::trace::probe!`, `UnsafeCell`.
- **Integration role:** Bridges generated trace events to DTrace/SystemTap probes in both C and Rust paths.
- **Risks:** Requires external initialization of `PROBEPREFIX`/`BINARY`. Fallback `*_ENABLED() -> true` can over-approximate enable state. Rust unsafe volatile reads rely on exact symbol presence/naming.
- **Study notes:** Handles known `SDT_USE_VARIADIC` ordering conflict with UST include behavior.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/ftrace.py`
- **Purpose:** Linux ftrace backend codegen.
- **Important symbols/configuration:**  
  - `PUBLIC = True`, `CHECK_TRACE_EVENT_GET_STATE = True`.  
  - `generate_h_begin`: includes `trace/ftrace.h`.  
  - `generate_h`: emits `ftrace_write(...)` with `#line` remapping to event source file/line.  
  - `generate_h_backend_dstate`: uses `trace_event_get_state_dynamic_by_id(TRACE_<EVENT>)`.  
  - `generate_rs`: emits Rust call to `bindings::ftrace_write` using `expand_format_string`.
- **Dependencies:** `tracetool.out`, `expand_format_string`, C `ftrace_write`, Rust FFI bindings.
- **Integration role:** Provides formatted event emission to kernel tracing path with dynamic-state gating support.
- **Risks:** Varargs/format coupling must stay consistent with event signatures; newline handling differs between format strings and emitter calls.
- **Study notes:** `CHECK_TRACE_EVENT_GET_STATE` participates in wrapper-level split emission logic.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/log.py`
- **Purpose:** Stderr/log backend (`qemu_log`) generator.
- **Important symbols/configuration:**  
  - `PUBLIC = True`, `CHECK_TRACE_EVENT_GET_STATE = True`.  
  - `generate_h_begin`: includes `qemu/log-for-trace.h`.  
  - `generate_h`: wraps `qemu_log(...)` under `qemu_loglevel_mask(LOG_TRACE)`, with `#line` remapping.  
  - `generate_h_backend_dstate`: dynamic event-state check by `TRACE_<EVENT>`.  
  - `generate_rs`: checks `bindings::qemu_loglevel & LOG_TRACE` then calls `bindings::qemu_log`.
- **Dependencies:** QEMU log APIs, `tracetool.out`, `expand_format_string`, Rust bindings.
- **Integration role:** Emits trace events through QEMU’s internal logging path for both C and Rust-generated tracepoints.
- **Risks:** Runtime overhead from formatting/log checks; correctness depends on matching format string and varargs types.
- **Study notes:** C path prepends event name explicitly; Rust path uses `expand_format_string(..., event.name + " ")` to mirror that behavior.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/simple.py`
- **Purpose:** “Simple” built-in binary trace buffer backend; emits helper declarations/calls and serialization logic.
- **Important symbols/configuration:**  
  - `PUBLIC = True`, `CHECK_TRACE_EVENT_GET_STATE = True`.  
  - `is_string(arg)`: heuristic for `char*`/`const char*` forms (single `*`).  
  - `generate_h_begin`: declares `_simple_<api>(args)` for each event.  
  - `generate_h`: calls `_simple_<api>(...)`.  
  - `generate_c`: serializes event args into `TraceBufferRecord`; string args store bounded length (`MAX_TRACE_STRLEN`), non-strings stored as 64-bit values, then `trace_record_finish`.  
  - `generate_rs`: Rust extern declaration + unsafe call into `_simple_<api>`.
- **Dependencies:** `trace/control.h`, `trace/simple.h`, `trace_record_*` APIs, C string utilities/macros.
- **Integration role:** Core backend for compact in-memory trace record emission used by generated C/Rust glue.
- **Risks:** `is_string` is narrow (won’t catch typedef’d string-like types). Non-string path coerces to `u64` (possible truncation/representation assumptions). Pointer cast path is strict and architecture-sensitive.
- **Study notes:** Size accounting is explicit per argument; dropped-event behavior is handled at `trace_record_start` failure.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/syslog.py`
- **Purpose:** Syslog backend generator.
- **Important symbols/configuration:**  
  - `PUBLIC = True`, `CHECK_TRACE_EVENT_GET_STATE = True`.  
  - `generate_h_begin`: includes `<syslog.h>`.  
  - `generate_h`: emits `syslog(LOG_INFO, "<event> <fmt>", ...)` with `#line` mapping.  
  - `generate_rs`: Rust FFI call to `::trace::syslog(LOG_INFO, ...)` with expanded format string.  
  - `generate_h_backend_dstate`: dynamic state check via `TRACE_<EVENT>`.
- **Dependencies:** libc syslog interface, `tracetool.out`, `expand_format_string`.
- **Integration role:** Routes generated trace events to system log infrastructure.
- **Risks:** High-frequency traces can flood syslog; varargs format safety depends on event schema consistency.
- **Study notes:** Mirrors `ftrace/log` pattern structure, differing mainly in output sink and severity constant.

## `sources/virtualization-containers/qemu/scripts/tracetool/backend/ust.py`
- **Purpose:** LTTng UST backend generator.
- **Important symbols/configuration:**  
  - `PUBLIC = True` (no `CHECK_TRACE_EVENT_GET_STATE` flag set).  
  - `generate_h_begin`: includes `<lttng/tracepoint.h>` and group header `trace-ust-<group>.h`; defines fallback `tracepoint_enabled` for UST < 2.7.  
  - `generate_h`: emits `tracepoint(qemu, <name>, args...)`.  
  - `generate_h_backend_dstate`: emits `tracepoint_enabled(qemu, <name>)`.
- **Dependencies:** LTTng UST headers/macros, generated per-group UST headers, `tracetool.out`.
- **Integration role:** Connects trace events to LTTng userspace tracepoints.
- **Risks:** Compatibility fallback makes `tracepoint_enabled` always true on older UST, potentially reducing gating precision.
- **Study notes:** Backend relies on provider `qemu` naming convention and per-group generated headers; differs from others by not setting `CHECK_TRACE_EVENT_GET_STATE`.

