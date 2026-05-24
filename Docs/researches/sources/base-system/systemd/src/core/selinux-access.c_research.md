# Research: sources/base-system/systemd/src/core/selinux-access.c

Source group: `group-008619-1f73bd14f6ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/core/scope.c`
- **Purpose:** Implements `Scope` unit lifecycle for externally-created process groups (transient scopes), including start/stop, timeout, OOM, and abandonment handling.
- **Key symbols/config:** `scope_set_state()`, `scope_enter_running()`, `scope_enter_signal()`, `scope_enter_dead()`, `scope_dispatch_timer()`, `scope_abandon()`, `scope_vtable`; runtime knobs include `RuntimeMaxSec`, randomized runtime extension, `TimeoutStopSec`, `User=/Group=`, and `OOMPolicy`.
- **Dependencies:** Heavy use of generic unit/cgroup/pidref infra (`unit_*`, `cgroup_context_*`, `kill_context_*`), plus D-Bus controller hooks (`bus_scope_*`) and event timers (`sd_event`).
- **Integration role:** Bridges D-Bus-managed scope controllers with core unit state machine; synthesizes `init.scope` as perpetual and special-cases its semantics.
- **Risks:** Subtle state/timer transitions; controller-assisted stop path can diverge from direct kill path; reload/coldplug state restoration depends on serialized PIDs/state consistency.
- **Study notes:** Compare state transitions with `service.c`/`socket.c`; trace how `bus_scope_track_controller()` and cgroup-empty notifications terminate scopes.

## `sources/base-system/systemd/src/core/scope.h`
- **Purpose:** Declares `Scope` data model and public hooks.
- **Key symbols/config:** `ScopeResult` enum; `struct Scope` fields for cgroup/kill contexts, timers, controller identity, abandonment flag, user/group chown, OOM policy.
- **Dependencies:** Inherits from `Unit`; embeds `CGroupContext`, `KillContext`, `CGroupRuntime`.
- **Integration role:** Contract consumed by `scope.c` and generic unit framework via `scope_vtable`.
- **Risks:** Struct is central mutable state; correctness depends on strict state/result/timer field discipline.
- **Study notes:** Keep `ScopeResult` string table in sync with runtime result reporting.

## `sources/base-system/systemd/src/core/selinux-access.c`
- **Purpose:** Central SELinux authorization checks for D-Bus and varlink callers, with AVC/audit logging.
- **Key symbols/config:** `access_init()`, `audit_callback()`, `log_callback()`, `get_our_contexts()`, `check_access()`, `mac_selinux_access_check_bus_internal()`, `mac_selinux_access_check_varlink_internal()`; compile gates `HAVE_SELINUX`/`HAVE_AUDIT`.
- **Dependencies:** `sd_bus_creds`, `sd_varlink`, libselinux dynamic symbols (`sym_*`), optional audit netlink.
- **Integration role:** Called by IPC-facing code paths to enforce SELinux policy before privileged operations.
- **Risks:** Authorization depends on trustworthy SELinux context source (explicitly rejects augmented SELinux creds for bus); permissive mode allows operations while only logging denials.
- **Study notes:** Audit payload includes UID/GID/loginuid, unit file path, command line, and caller function, useful for forensic tracing.

## `sources/base-system/systemd/src/core/selinux-access.h`
- **Purpose:** Public interface and convenience macros for SELinux access checks.
- **Key symbols/config:** Internal bus/varlink check declarations plus wrapper macros that pass `__func__` and optional `Unit*`.
- **Dependencies:** `core-forward.h` types (`sd_bus_message`, `sd_varlink`, `Unit`, `sd_bus_error`).
- **Integration role:** Standardizes call sites to include function context in SELinux audit/log records.
- **Risks:** Macro use can obscure call flow if debugging; behavior still controlled by `.c` compile-time SELinux support.
- **Study notes:** Prefer unit-aware macros when checks are tied to a unit’s configured SELinux context.

## `sources/base-system/systemd/src/core/selinux-setup.c`
- **Purpose:** Early boot SELinux policy initialization/loading and optional context transition for PID 1.
- **Key symbols/config:** `mac_selinux_setup(bool *loaded_policy)`; initrd policy existence short-circuit; timing of policy load; transition via `setcon_raw()` to label derived from systemd binary.
- **Dependencies:** libselinux loader/util wrappers, initrd detection, structured logging (`sd-messages` IDs).
- **Integration role:** One-time MAC setup stage before/around core manager startup; sets `loaded_policy` for higher-level startup logic.
- **Risks:** Policy-load failure semantics differ by enforcing mode and prior initialization state; fd/log reopening sequence is delicate.
- **Study notes:** Read alongside `selinux-util.*` for enforcement detection and label computation behavior.

## `sources/base-system/systemd/src/core/selinux-setup.h`
- **Purpose:** Exposes SELinux setup API with compile-time no-op fallback.
- **Key symbols/config:** `mac_selinux_setup(bool *loaded_policy)` real declaration under `HAVE_SELINUX`, inline stub otherwise.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Lets callers invoke setup unconditionally regardless of build features.
- **Risks:** Stub always returns success-like `0`; callers must not assume SELinux actually active.
- **Study notes:** Check call sites for `loaded_policy` handling when SELinux is disabled.

## `sources/base-system/systemd/src/core/service.h`
- **Purpose:** Primary type/enum/API definition header for `Service` units.
- **Key symbols/config:** Extensive enums (`ServiceType`, `ServiceRestart`, `ServiceResult`, timeout/restart modes, notify states); large `struct Service`; fd-store constants (`SERVICE_FDSTORE_*`); inline helpers for abort timeout/notify access/watchdog.
- **Dependencies:** `Unit`, exec/cgroup/kill contexts, pidrefs, exit status sets.
- **Integration role:** Shared contract for service lifecycle engine and related units (notably `socket.c` uses service fd handoff and SELinux label helpers).
- **Risks:** High coupling: enum/string/table/docs must stay synchronized (explicit note about manpage + bus util); struct complexity raises regression risk on state transitions.
- **Study notes:** Track interactions among `result` variants (`reload_result`, `clean_result`, etc.) and fd-store upstream propagation fields.

## `sources/base-system/systemd/src/core/show-status.c`
- **Purpose:** Console status-line rendering logic (separate from normal logging pipeline).
- **Key symbols/config:** `show_status` and `status_unit_format` string tables; `parse_show_status()`; `status_vprintf()/status_printf()` with ellipsize and ephemeral-line behavior.
- **Dependencies:** terminal helpers (`open_terminal`, `fd_columns`, ANSI helpers), iovec write path.
- **Integration role:** Used for boot/runtime human-facing status output on `/dev/console`.
- **Risks:** Global static state (`prev_ephemeral`, `dumb`) assumes effectively single-threaded usage; terminal capability assumptions can still vary.
- **Study notes:** Intentional open/close-per-line design mitigates risk windows around kernel SAK behavior for PID 1.

## `sources/base-system/systemd/src/core/show-status.h`
- **Purpose:** Public status display enums and function declarations.
- **Key symbols/config:** `ShowStatus`, `ShowStatusFlags`, `StatusUnitFormat`, `show_status_on()` helper, print APIs.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Shared API for manager/jobs code emitting status lines.
- **Risks:** `SHOW_STATUS_TEMPORARY` is internal-ish transitional mode; parser intentionally rejects it from user input.
- **Study notes:** Distinguish semantic control (`ShowStatus`) from rendering behavior flags (`ELLIPSIZE`, `EPHEMERAL`).

## `sources/base-system/systemd/src/core/slice.c`
- **Purpose:** Implements `Slice` units (resource hierarchy containers), including synthesis of special slices and concurrency/freezer behavior.
- **Key symbols/config:** `slice_load_*` for root/system slices, `slice_add_parent_slice()`, `slice_verify()`, `slice_freezer_action()`, `slice_get_currently_active()`, `slice_concurrency_{soft,hard}_max_reached()`, `slice_vtable`.
- **Dependencies:** unit dependency graph, cgroup context/runtime, dbus property handlers.
- **Integration role:** Enforces cgroup hierarchy placement and optional per-slice active-unit concurrency caps up the parent chain.
- **Risks:** Recursive operations over `UNIT_ATOM_SLICE_OF` must remain consistent with dependency graph; verification bypass in test mode can hide hierarchy issues.
- **Study notes:** Hard limit counts pending starts/restarts; soft limit counts only currently active units.

## `sources/base-system/systemd/src/core/slice.h`
- **Purpose:** Declares `Slice` struct and query helpers.
- **Key symbols/config:** `concurrency_soft_max`, `concurrency_hard_max`, serialized/deserialized state, cgroup context/runtime pointers; public concurrency-check APIs.
- **Dependencies:** `Unit` base, cgroup types.
- **Integration role:** Shared state contract between parser/property layer and `slice.c` runtime.
- **Risks:** Default `UINT_MAX` sentinel semantics must be preserved when parsing/serializing properties.
- **Study notes:** Useful anchor for understanding how slice-level limits propagate to descendants.

## `sources/base-system/systemd/src/core/smack-setup.c`
- **Purpose:** Loads SMACK policy fragments/rules into kernel SMACK interfaces during setup.
- **Key symbols/config:** `mac_smack_setup()`, helpers `write_access2_rules()`, `write_cipso2_rules()`, `write_netlabel_rules()`, `write_onlycap_list()`, optional runtime label setup under `HAVE_SMACK_RUN_LABEL`.
- **Dependencies:** `/etc/smack/*` policy files and `/sys/fs/smackfs/*` control files; file/dir iteration and write helpers.
- **Integration role:** MAC initialization path parallel to SELinux setup when SMACK is enabled at build/runtime.
- **Risks:** Mixed return conventions (negative errno vs positive `ENOENT` for missing config dirs) require careful switch handling; partial load failures are often logged then ignored.
- **Study notes:** Rule parser expects 3 fields for load2 and 4 for change-rule; comments/empty lines skipped.

## `sources/base-system/systemd/src/core/smack-setup.h`
- **Purpose:** Declares SMACK setup entry point.
- **Key symbols/config:** `int mac_smack_setup(bool *loaded_policy);`
- **Dependencies:** `core-forward.h`.
- **Integration role:** Called by early manager setup code without exposing internal SMACK loader details.
- **Risks:** No compile-time stub here; behavior depends on `.c` `#if ENABLE_SMACK` path.
- **Study notes:** Caller should treat `loaded_policy` as “best effort loaded,” not strict success guarantee.

## `sources/base-system/systemd/src/core/socket.c`
- **Purpose:** Full state machine for `Socket` units: opening/listening endpoints, triggering services, accept-per-connection mode, stop/cleanup, serialization, and runtime supervision.
- **Key symbols/config:** `socket_set_state()`, `socket_enter_*` transition functions, `socket_dispatch_io()/timer()`, `socket_open_fds()`, `socket_address_listen_in_cgroup()`, `socket_accept_in_cgroup()`, `socket_load_service_unit()`, `socket_collect_fds()`, `socket_vtable`; config spans listen types, socket options, ownership/chown, trigger/poll rate limits, `Accept=`, `DeferTrigger=`, SELinux/SMACK labels.
- **Dependencies:** Core unit/job engine, service unit API (`service_set_socket_fd`, SELinux label resolution), cgroup/namespace helpers, fd passing, socket utilities, event loop.
- **Integration role:** Bridges kernel I/O readiness to unit activation; for `Accept=no` triggers one service, for `Accept=yes` instantiates per-connection services with peer-aware limits.
- **Risks:** High state complexity with many timeout and SIGCHLD branches; reload/coldplug warns about partial FD restoration; helper forks for cgroup/netns socket creation/accept add failure surfaces.
- **Study notes:** Build a transition map by state to understand stop/start error paths; inspect `dbus-socket.*` to map unit-file properties into fields used here.

## `sources/base-system/systemd/src/core/socket.h`
- **Purpose:** Declares socket unit data structures, enums, and exported helpers.
- **Key symbols/config:** `Socket`, `SocketPort`, `SocketResult`, `SocketExecCommand`, timestamping/defer enums, fd collection APIs, peer ref/unref, string-table lookups.
- **Dependencies:** `Unit`, exec/cgroup/kill contexts, socket address/label utilities.
- **Integration role:** Shared interface for socket runtime (`socket.c`), property parsing, service handoff, and serialization logic.
- **Risks:** Large mutable struct with many feature flags; correctness depends on consistent interpretation across parser/runtime/DBus layers.
- **Study notes:** `fdname` fallback semantics (`connection` vs unit id) matter for LISTEN_FDNAMES behavior downstream.

