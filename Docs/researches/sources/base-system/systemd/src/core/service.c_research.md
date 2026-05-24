# Research: sources/base-system/systemd/src/core/service.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/src/core/service.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/src/core/service.c/chunk-f6bc47049202-00001-of-00002_research.md` |
| 2 | 262144-265940 | `Docs/researches/chunks/sources/base-system/systemd/src/core/service.c/chunk-f6bc47049202-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f6bc47049202-00001-of-00002`

## CHUNK Notes: `sources/base-system/systemd/src/core/service.c` (bytes 0–262144)

### Purpose
Implements most of the `systemd` service-unit runtime engine for `Service` units: lifecycle state machine, process spawning/watching, timeouts/watchdog handling, fd-store persistence, notify protocol processing, reload/stop/restart flow, serialization/deserialization across daemon reload/reexec, and live mount/cleanup helpers.

### Important symbols and configuration
- State mapping and lifecycle:
  - `state_translation_table`, `state_translation_table_idle` map low-level `ServiceState` to `UnitActiveState`.
  - Core transitions through `service_set_state()`, `service_enter_*()` family (`start`, `running`, `stop`, `dead`, `reload`, etc.).
  - State predicates: `SERVICE_STATE_WITH_MAIN_PROCESS`, `...CONTROL_PROCESS`, `...WATCHDOG`.
- Startup/restart policy:
  - `service_verify()` validates unit config (e.g., `Type=`, `ExecStart=`, restart rules, reload flags).
  - `service_restart_usec_next()` computes restart backoff using `RestartSec=`, `RestartSteps=`, `RestartMaxDelaySec=`.
  - `service_shall_restart()` + `service_enter_dead()` decide and schedule auto-restart.
- Process identity/supervision:
  - `service_set_main_pidref()`, `service_load_pid_file()`, `service_search_main_pid()`.
  - PID file watch path: `service_demand_pid_file()` + inotify dispatch.
  - SIGCHLD handling in `service_sigchld_event()` drives most progression.
- Exec/spawn path:
  - `service_exec_flags()` builds `ExecFlags` per command phase.
  - `service_spawn_internal()` assembles env/fds/watchdog/notify settings and calls `exec_spawn()`.
  - `Type=exec` readiness handshake via `exec_fd` pipe (`service_dispatch_exec_io()`).
- sd_notify protocol:
  - Authorization in `service_notify_message_authorized()`.
  - Parses `READY=`, `RELOADING=`, `STOPPING=`, `MAINPID=`, `STATUS=`, `WATCHDOG=`, `FDSTORE=`, `FDSTOREREMOVE=`, `EXTEND_TIMEOUT_USEC=`, etc.
- FD store and persistence:
  - `service_add_fd_store()`, `service_release_fd_store()`, `service_remove_fd_store()`.
  - Upstream propagation and mapping memfd: `service_propagate_fd_store_mapping_upstream()`.
  - Special handling for not-yet-loaded units and restored external fds.
- Reload extensions/credentials:
  - `service_enter_refresh_extensions()` / `service_enter_refresh_credentials()` run helper workers.
  - Gated by `RefreshOnReload=` flags and capability checks (`service_can_reload_extensions()`).
- Tables/parsing helpers:
  - String lookup tables for restart/type/result/timeout modes/notify states.
  - Chunk ends while implementing `service_refresh_on_reload_from_string_many()` (partial).

### Dependencies observed
- Heavy integration with core systemd internals:
  - Unit/cgroup/job manager (`unit.*`, `manager.*`, `cgroup.*`, `transaction.*`).
  - Exec runtime/sandboxing/credentials (`execute.*`, `exec-credential.*`, `namespace.*`).
  - Event loop (`sd-event`), D-Bus (`sd-bus`), JSON (`sd-json`), serialization.
  - FD/PID helpers (`fdset`, `pidfd`, `pidref`, socket/path watchers).
- Linux/runtime interfaces:
  - Signals, inotify/epoll behavior, `pipe2`, `fstat`, PID files, memfd, SELinux labeling.

### Integration role
Acts as the service-unit “controller” in PID1/user manager:
- Receives unit jobs (`start/stop/reload/clean/live-mount`), translates them into subprocess orchestration.
- Bridges asynchronous inputs (SIGCHLD, cgroup emptiness/OOM events, notify datagrams, timers, D-Bus name ownership).
- Maintains durable service state across reload/reexec via serialization and fd passing.
- Coordinates with socket activation and fd-store persistence for service continuity.

### Risks and tricky areas
- Complex state machine with many branches; regressions likely if transitions are modified without full matrix testing.
- PID trust model is subtle (PID file safety, ownership checks, “alien” main pid acceptance rules).
- Notify protocol races (`READY/RELOADING`, timestamps, `Type=notify-reload`) are easy to break.
- FD-store upstream sync correctness depends on add/remove propagation and mapping refresh timing.
- Timeout/kill-mode interactions are nuanced (`terminate/abort/kill`, `SendSIGKILL=`, watchdog path).
- Serialization compatibility: command-index matching and changed unit files can skip resumption.

### Study notes
- Read this file as a transition graph centered on `service_set_state()` and `service_sigchld_event()`.
- Track three parallel channels: `main_pid`, `control_pid`, and cgroup emptiness.
- For debugging behavior, follow:
  - start chain: `service_start()` → `service_enter_condition/pre/start/post/running`
  - stop chain: `service_stop()` → `service_enter_stop/signal/stop_post/dead`
  - reload chain: `service_reload()` → refresh extensions/credentials → reload/signal/notify/post.
- This chunk is incomplete (ends mid-function), so parsing/flag helpers in the tail are not fully visible yet.

### Chunk 2: `chunk-f6bc47049202-00002-of-00002`

## `sources/base-system/systemd/src/core/service.c` (chunk `f6bc47049202-00002-of-00002`)

### Purpose in this chunk
This segment defines:
- String/flag conversion helpers for `ServiceRefreshOnReload` bitflags.
- The `service_vtable` registration object that wires `Service` behavior into systemd’s generic `Unit` framework.

### Important symbols and configuration
- `service_refresh_on_reload_to_strv(ServiceRefreshOnReload flags, char ***ret)`
  - Converts a bitmask into a string vector by iterating `service_refresh_on_reload_table`.
  - Uses `FLAGS_SET(flags, i->flag)` to include enabled options.
  - Allocates with `strv_extend`, returns ownership via `TAKE_PTR`.
- Parsing counterpart logic (shown just above) uses:
  - `extract_first_word(...)` for tokenization.
  - `service_refresh_on_reload_flag_from_string(v)` for string→enum mapping.
  - `flags |= f` to accumulate a bitmask.
- `const UnitVTable service_vtable`
  - Declares object layout offsets (`exec_context_offset`, `cgroup_context_offset`, etc.).
  - Declares config sections (`"Unit"`, `"Service"`, `"Install"`), with `"Service"` as private section.
  - Sets capability toggles (`can_transient`, `can_delegate`, `can_fail`, `can_set_managed_oom`, etc.).
  - Binds lifecycle/state/event callbacks (`init/load/start/stop/reload`, SIGCHLD handling, cgroup notifications, D-Bus property handlers, serialization, timeout/status accessors, audit message types).

### Dependencies
- Internal systemd utility/macros: `FOREACH_ELEMENT`, `FLAGS_SET`, `TAKE_PTR`, `_cleanup_strv_free_`, `offsetof`, `assert`.
- Service-specific callback functions referenced by `service_vtable` (must exist and match expected signatures).
- Enum/table coupling:
  - `ServiceRefreshOnReload`
  - `service_refresh_on_reload_table`
  - `service_refresh_on_reload_flag_from_string`

### Integration role
- `service_vtable` is the integration contract between the `Service` unit type and the core unit manager.
- The refresh-on-reload converters are glue between textual config/D-Bus style representations and internal bitmask state, enabling round-trip serialization/deserialization and property handling.

### Risks and edge cases
- Flag table drift risk: if `service_refresh_on_reload_table` and enum definitions diverge, conversion/parsing behavior can silently degrade.
- Strict parsing path returns errors on unknown tokens (`f < 0`), so invalid config values fail hard.
- `assert(f > 0)` assumes parsed flags are never zero; if mappings change, debug builds may trip assertions.
- VTable fragility: incorrect function pointer wiring or struct offsets can cause broad runtime misbehavior across service lifecycle handling.

### Study notes
- Cross-check where `ServiceRefreshOnReload` is declared and how each flag is consumed during reload paths.
- Trace `service_vtable` callback implementations to understand the full service state machine and notification flow.
- Verify how D-Bus property commit (`bus_service_commit_properties`) interacts with reload-refresh flags and serialization paths.
