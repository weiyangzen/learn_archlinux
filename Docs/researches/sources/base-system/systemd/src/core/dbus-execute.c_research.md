# Research: sources/base-system/systemd/src/core/dbus-execute.c

Source group: `group-008607-ce403bd8d040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/core/dbus-execute.c`
- **Purpose:** Implements D-Bus exposure and transient mutation logic for `ExecContext` and `ExecCommand` data used by units. This is the main serialization/deserialization layer between internal execution settings and `org.freedesktop.systemd1` properties.
- **Important symbols/config:**
  - `bus_exec_vtable[]` and `bus_unit_exec_vtable[]`: large property maps for execution, sandboxing, credentials, logging, mount/image, namespace, limits, quota usage.
  - Property getters like `property_get_*` convert internal structs/sets/maps into D-Bus signatures (`as`, `a(sb)`, `(bas)`, `a(ssbt)`, etc.).
  - `bus_exec_context_set_transient_property()`: central parser/validator/writer for runtime D-Bus property updates.
  - `bus_set_transient_exec_command()` plus `append_exec_command()`/`append_exec_ex_command()`: handles command lists and Ex-form flags.
- **Dependencies:**
  - Heavy use of `sd-bus` APIs, `ExecContext`/`ExecCommand` types, unit setting writers (`unit_write_settingf`), parser helpers (`*_from_string`, validation helpers), and optional seccomp paths under `#if HAVE_SECCOMP`.
  - Uses many core helpers: path validation/simplification, CPU/NUMA conversion, mount/image policy parsers, credential handling, BPF/namespace/capability conversion.
- **Integration role:** Acts as the contract boundary for external management tools (`systemctl`, D-Bus clients) to read/write execution settings; feeds parsed values back into in-memory context and persistent unit drop-ins.
- **Risks/edge cases:**
  - Very large conditional dispatcher can drift from vtable definitions/signatures.
  - Mixed reset/append semantics (e.g., env, credentials, mount/image arrays) are easy to misuse.
  - Validation correctness is security-sensitive (paths, seccomp filters, address families, credentials, hostname, log fields).
  - Some properties are compatibility aliases (`*Ex`, obsolete hidden properties), increasing behavior complexity.
- **Study notes:** Track each property end-to-end: vtable signature -> getter/setter parser -> storage field -> `unit_write_setting*` format. Pay special attention to properties with structured payloads (`(bas)`, `a(ssba(ss))`, `(tus)`) and seccomp/bpf/image policy flows.

## `sources/base-system/systemd/src/core/dbus-execute.h`
- **Purpose:** Public interface for execute-related D-Bus vtables and handlers.
- **Important symbols/config:**
  - Macro bundles: `BUS_EXEC_STATUS_VTABLE`, `BUS_EXEC_COMMAND_VTABLE`, `BUS_EXEC_COMMAND_LIST_VTABLE`, `BUS_EXEC_EX_COMMAND_LIST_VTABLE`.
  - Exports `bus_exec_vtable[]`, `bus_unit_exec_vtable[]`, command property getters, and transient setters (`bus_exec_context_set_transient_property`, `bus_set_transient_exec_command`).
- **Dependencies:** `sd-bus-vtable.h`, `bus-get-properties.h`, `core-forward.h`.
- **Integration role:** Shared header for unit-type D-Bus implementations that need execution/status/command properties.
- **Risks:** Signature macros hardcode D-Bus tuple layouts; changing `ExecStatus`/`ExecCommand` ABI requires synchronized updates across readers/writers.
- **Study notes:** Treat this header as the canonical schema declaration for execution-related property signatures.

## `sources/base-system/systemd/src/core/dbus-job.c`
- **Purpose:** Implements D-Bus object behavior for `Job` objects: methods, properties, lookup/enumeration, lifecycle signaling, and client tracking.
- **Important symbols/config:**
  - `bus_job_vtable[]`: methods `Cancel`, `GetAfter`, `GetBefore`; properties `Id`, `Unit`, `JobType`, `State`, `ActivationDetails`.
  - `job_object`: fallback object implementation at `/org/freedesktop/systemd1/job`.
  - Signal pipeline: `bus_job_send_change_signal`, `bus_job_send_pending_change_signal`, `bus_job_send_removed_signal`.
  - Access control in `bus_job_method_cancel()`: SELinux check + owner tracking + async polkit fallback.
- **Dependencies:** `Job`, `Manager`, unit/job dbus path helpers, bus object framework, SELinux/polkit helpers, `sd_bus_track`.
- **Integration role:** Bridges internal job queue/state machine to externally observable and controllable D-Bus API, including dependency introspection (`GetAfter`/`GetBefore`).
- **Risks/edge cases:**
  - Signal ordering matters (unit change signal intentionally flushed first).
  - Async authorization path must preserve method retry semantics.
  - Client tracking (`bus_track`) influences GC behavior; bugs can leak or prematurely collect jobs.
- **Study notes:** Follow job lifetime states with D-Bus emissions (`JobNew` -> property changes -> `JobRemoved`) and how reload mode suppresses pending signals.

## `sources/base-system/systemd/src/core/dbus-job.h`
- **Purpose:** Declares job D-Bus API surface for core modules.
- **Important symbols/config:** Externs for `bus_job_vtable[]`, `job_object`; prototypes for methods, signal senders, and bus-track helpers.
- **Dependencies:** `sd-bus-vtable.h`, `core-forward.h`.
- **Integration role:** Contract used by manager/dbus registration and job lifecycle code.
- **Risks:** Minimal by itself; mismatch between declaration and implementation signatures would break integration.
- **Study notes:** Read with `dbus-job.c` to map public calls to specific lifecycle moments.

## `sources/base-system/systemd/src/core/dbus-kill.c`
- **Purpose:** D-Bus property exposure and transient-property setter dispatch for `KillContext` (kill mode/signals behavior).
- **Important symbols/config:**
  - `bus_kill_vtable[]`: exports `KillMode`, `KillSignal`, `RestartKillSignal`, `FinalKillSignal`, `SendSIGKILL`, `SendSIGHUP`, `WatchdogSignal`.
  - `property_get_restart_kill_signal()` returns effective signal via `restart_kill_signal(c)`.
  - `bus_kill_context_set_transient_property()` routes property writes to typed `bus_set_transient_*` helpers.
- **Dependencies:** kill mode/signal conversion helpers (`kill_mode_from_string`, `signal_to_string_with_check`), generic bus property/setter macros.
- **Integration role:** Shared kill-policy D-Bus bridge used by unit types with stop/restart signaling semantics.
- **Risks:** Signal number validation/parsing is safety-critical; wrong mapping can alter termination semantics unexpectedly.
- **Study notes:** Compare `RestartKillSignal` getter (effective computed value) vs stored field setter behavior to understand defaults/fallbacks.

## `sources/base-system/systemd/src/core/dbus-kill.h`
- **Purpose:** Header declaration for kill-context D-Bus vtable and transient setter entrypoint.
- **Important symbols/config:** `extern const sd_bus_vtable bus_kill_vtable[];` and `bus_kill_context_set_transient_property(...)`.
- **Dependencies:** `sd-bus-vtable.h`, `core-forward.h`.
- **Integration role:** Lets unit D-Bus implementations compose kill-related properties uniformly.
- **Risks:** Low; mostly interface glue.
- **Study notes:** Use as the narrow public API boundary; implementation detail lives in `dbus-kill.c`.

