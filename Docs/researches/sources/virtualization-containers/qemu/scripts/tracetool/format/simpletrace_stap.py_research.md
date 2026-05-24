# Research: sources/virtualization-containers/qemu/scripts/tracetool/format/simpletrace_stap.py

Source group: `group-036643-21899b205b7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/__init__.py`
- **Purpose:** Format registry/dispatcher for `tracetool.format.*` modules; discovers formats, checks existence, and invokes each format’s `generate(...)`.
- **Important symbols/config:** `get_list()`, `exists(name)`, `generate(events, format, backend, group)`; hyphenated CLI names map to underscore module names.
- **Dependencies:** `os.listdir`, `tracetool.format.__path__`, `tracetool.try_import(...)`.
- **Integration role:** Central plugin loader that other tracing-generation entrypoints rely on to resolve a format module and call its `generate`.
- **Risks:** Silent skip on failed import in `get_list()` can hide bad format modules; dynamic import string construction means naming mistakes fail at runtime.
- **Study notes:** Docstring defines contract: format module docstring first line is description, and output should go through `tracetool.out`.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/c.py`
- **Purpose:** Generates `trace/generated-tracers.c` with C-side trace event objects/registration and backend-emission stubs.
- **Important symbols/config:** `active_events` filters `"disable"`; emits per-event `uint16_t` dstate vars, `TraceEvent` structs, `<group>_trace_events[]`, and `trace_init(...)` registration hook.
- **Dependencies:** `tracetool.out`; backend interface methods `generate_begin`, `generate`, `generate_end`; event API helpers (`e.api(...)`, `e.name`, properties).
- **Integration role:** Produces runtime event metadata and links backend-specific trace emission into QEMU module init flow.
- **Risks:** Mixed use of all `events` vs `active_events` means disabled events still appear in metadata tables (intentional but worth validating against runtime expectations).
- **Study notes:** Header include is group-derived (`trace-<group>.h`), so group naming consistency is critical.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/d.py`
- **Purpose:** Generates DTrace provider file `trace/generated-tracers.dtrace`.
- **Important symbols/config:** `RESERVED_WORDS`; platform-specific logic for macOS (`darwin`) type normalization; long-long replacements to fixed-width ints.
- **Dependencies:** `tracetool.out`, `sys.platform`, event arg metadata.
- **Integration role:** Defines probe signatures consumed by DTrace/SystemTap-compatible tooling.
- **Risks:** Type rewriting is string-based and narrow; unusual typedefs may not be normalized correctly; reserved-word handling only appends `_`.
- **Study notes:** Empty-event behavior differs by platform to avoid SystemTap warnings while still satisfying macOS dtrace parser constraints.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/h.py`
- **Purpose:** Generates `trace/generated-tracers.h` with trace event declarations, static enable flags, and inline trace call wrappers.
- **Important symbols/config:** Include guard keyed by `group`; `TRACE_<EVENT>_ENABLED`; per-event inline `api()` and backend dstate macro wrapper.
- **Dependencies:** `tracetool.out`; backend hooks including `generate_backend_dstate` and optional `check_trace_event_get_state` flow.
- **Integration role:** Main C header surface used by call sites to emit traces with minimal overhead.
- **Risks:** Compile-time enable macro and runtime state checks can diverge if backend/state plumbing is misconfigured.
- **Study notes:** For non-disabled events, it may emit both unchecked and state-checked backend calls depending on backend capability flag.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/log_stap.py`
- **Purpose:** Generates SystemTap script that prints human-readable trace logs via `printf`.
- **Important symbols/config:** FSM parser (`STATE_*`) in `c_fmt_to_stap()` to translate C format fragments/macros; `c_macro_to_format()` currently only handles `PRI*`.
- **Dependencies:** `re`, `tracetool.out`, `tracetool.backend.dtrace.probeprefix`, `tracetool.backend.simple.is_string`, `stap_escape`.
- **Integration role:** Debug/observability output format for live trace logging from DTrace probes.
- **Risks:** Format parser is strict and may raise on unexpected macro/escape patterns; limited macro support can break uncommon format strings.
- **Study notes:** String args are copied with guarded `user_string_n(..., 512)` access; size qualifiers (`l`, `ll`, `z`) are stripped for SystemTap compatibility.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/rs.py`
- **Purpose:** Generates Rust trace shim file (`trace-DIR.rs`) bridging Rust call sites to QEMU trace backends/state.
- **Important symbols/config:** `trace_event_state_is_enabled(dstate)` helper; extern `trace_events_enabled_count` and per-event extern dstate statics; generated `QEMU_RUST_DSTATE` and `QEMU_TRACE` functions.
- **Dependencies:** `tracetool.out`; backend hooks (`generate_begin/end`, `generate_backend_dstate`, `generate`); event arg Rust declaration API (`e.args.rust_decl()`).
- **Integration role:** Rust-facing tracing API aligned with C backend/runtime state model.
- **Risks:** Uses `unsafe` extern statics; correctness depends on symbol naming and linkage with generated C objects.
- **Study notes:** Mirrors C header pattern: emits quick dstate predicate plus optional runtime state-gated backend call path.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/simpletrace_stap.py`
- **Purpose:** Generates SystemTap script that emits binary `simpletrace` records.
- **Important symbols/config:** Per-event probe `...simpletrace.<name>`; dynamic record size calculation; binary `printf` packing with `%8b/%4b/.*s`.
- **Dependencies:** `tracetool.out`, `probeprefix`, `is_string`, `stap_escape`.
- **Integration role:** Produces trace stream compatible with simpletrace tooling instead of text logs.
- **Risks:** Binary format construction is format-string sensitive; any field order/size mismatch breaks downstream decoding.
- **Study notes:** String args include 4-byte length + payload; non-string args are serialized as 8-byte fields.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/stap.py`
- **Purpose:** Generates base SystemTap probe-binding script (`.stp`) mapping process markers to named probe variables.
- **Important symbols/config:** `RESERVED_WORDS`, `stap_escape(identifier)`, `process("<binary>").mark("<event>")` probe definitions.
- **Dependencies:** `tracetool.out`, `tracetool.backend.dtrace.binary/probeprefix`.
- **Integration role:** Foundational SystemTap mapping used directly and reused by other stap-derived formats.
- **Risks:** Identifier escaping only covers known reserved words; relies on backend `binary()` correctness.
- **Study notes:** Argument mapping is positional (`$arg1...`) into generated variable names.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/ust_events_c.py`
- **Purpose:** Generates `trace/generated-ust.c` for LTTng-UST probe definitions/probe creation.
- **Important symbols/config:** Defines `TRACEPOINT_DEFINE` and `TRACEPOINT_CREATE_PROBES`; suppresses `-Wredundant-decls`; includes `trace-ust-all.h`.
- **Dependencies:** `tracetool.out`.
- **Integration role:** C compilation unit that materializes UST tracepoints declared in provider header.
- **Risks:** Filters on `"disabled"` (not `"disable"`), which differs from other formats and may indicate intentional UST-specific property naming or inconsistency.
- **Study notes:** File content is mostly fixed scaffold; event list is filtered but not iterated afterward here.

## `sources/virtualization-containers/qemu/scripts/tracetool/format/ust_events_h.py`
- **Purpose:** Generates `trace/generated-ust-provider.h` with `TRACEPOINT_EVENT` definitions for QEMU provider.
- **Important symbols/config:** Provider/include macros (`TRACEPOINT_PROVIDER qemu`, `TRACEPOINT_INCLUDE`); compatibility macros for older LTTng UST; per-arg field mapping to `ctf_*`.
- **Dependencies:** `tracetool.out`, LTTng headers (`<lttng/tracepoint.h>`, `<lttng/tracepoint-event.h>`), event args/types/formats.
- **Integration role:** Declarative UST tracepoint schema consumed by the UST C unit and tracing stack.
- **Risks:** Type/format classification is heuristic string matching; edge cases can map to wrong `ctf_*` macro.
- **Study notes:** Group-specific include selection (`trace-ust-all.h` vs `trace-ust.h`) and no-arg tracepoints use `TP_ARGS(void)` with workaround macros for old UST versions.

