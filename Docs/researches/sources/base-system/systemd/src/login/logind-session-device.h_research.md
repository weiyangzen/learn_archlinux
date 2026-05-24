# Research: sources/base-system/systemd/src/login/logind-session-device.h

Source group: `group-008724-0da1d87c4483`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/login/logind-session-dbus.c`
- Purpose: D-Bus surface for `org.freedesktop.login1.Session` objects: property getters, method handlers, object lookup/enumeration, and session signal/reply helpers.
- Important symbols/configuration: `session_vtable`, `session_object`, `session_object_find`, `session_node_enumerator`, method handlers (`Terminate`, `Activate`, `Lock/Unlock`, `TakeDevice`, `SetClass`, etc.), `session_send_create_reply_bus()`, `session_send_upgrade_reply()`.
- Dependencies: heavy use of `sd-bus`, polkit checks (`bus_verify_polkit_async_full`, `check_polkit_chvt`), `Session/Seat/User/Manager` internals, `SessionDevice` map, `sd-device` for brightness.
- Integration role: bridges external clients to internal lifecycle/device control (`session_activate/stop/kill/set_*`, `session_device_*`), and emits session/user/manager-visible state changes.
- Risks: many async authorization/code paths return `1` (callback later); controller ownership checks are central to safety; device take/release is non-refcounted by design; brightness changes are seat- and foreground-restricted.
- Study notes: understand “self/auto” object node behavior, delayed `SetClass` completion via `upgrade_message`, and post-v258 create reply placeholder `eventfd` semantics.

## `sources/base-system/systemd/src/login/logind-session-dbus.h`
- Purpose: public interface for session D-Bus integration.
- Important symbols/configuration: `session_object`, `session_bus_path()`, change/signal helpers, create/upgrade reply helpers, exported method handlers.
- Dependencies: `logind-forward.h` types and `STRV_MAKE` macro for `session_send_changed`.
- Integration role: contracts used by manager/session code and other login components.
- Risks: macro-based `session_send_changed(...)` relies on correct property-name strings.
- Study notes: this header cleanly separates transport-facing entry points from core session logic.

## `sources/base-system/systemd/src/login/logind-session-device.c`
- Purpose: manages per-session controlled device FDs (DRM/evdev/hidraw), pause/resume/revoke behavior, and controller notifications.
- Important symbols/configuration: `SessionDevice`, `session_device_open/start/stop`, `session_device_notify()`, revoke helpers (`EVIOCREVOKE`, `HIDIOCREVOKE`), DRM master helpers, `session_device_verify/new/free/save`.
- Dependencies: `sd-device` discovery, manager seat-device registry, `notify_push_fdf()` fdstore, D-Bus session signaling (`PauseDevice`/`ResumeDevice`).
- Integration role: enforcement layer for session switching and controller handoff; ties seat activity changes to concrete device access rights.
- Risks: DRM master semantics are race-prone; revoke ioctl support varies by kernel; restart recovery depends on fdstore consistency; “pause complete” correctness gates seat switch completion.
- Study notes: verify unsupported devices are blocked (`-ENODEV`); evdev/hidraw reopen flow on resume is intentional for revocation model.

## `sources/base-system/systemd/src/login/logind-session-device.h`
- Purpose: type/interface definition for session device control.
- Important symbols/configuration: `DeviceType` enum, `SessionDevice` struct fields (`fd`, `active`, `pushed_fd`), lifecycle APIs (`new/free/save/attach_fd`, pause/resume helpers).
- Dependencies: list linkage and forward declarations.
- Integration role: shared contract between session core and device-control implementation.
- Risks: bitfield flags plus fd ownership require strict lifecycle ordering.
- Study notes: `DEFINE_TRIVIAL_CLEANUP_FUNC` is used broadly in this subsystem for error-safe cleanup.

## `sources/base-system/systemd/src/login/logind-session.c`
- Purpose: core session lifecycle/state machine (create/load/save/start/stop/finalize/GC), leader pidfd tracking, VT/device controller handling, idle/lock/type/class/display updates.
- Important symbols/configuration: `session_new/free/start/stop/finalize`, `session_set_leader_consume`, `session_load/save`, `session_get_state`, `session_may_gc`, `session_set_controller/drop_controller`, string tables for state/type/class/kill/tty-validity.
- Dependencies: manager/user/seat modules, `sd-event` timers/watchers, `sd-bus` job/unit interactions, fdstore (`notify_push_fdf`), VT ioctls, session-device API.
- Integration role: central orchestrator connecting transport calls, systemd unit jobs, seat activity, user tracking, and persistence under `/run/systemd/sessions/`.
- Risks: restart/deserialization complexity (leader pidfd ID mismatch, legacy FIFO compatibility); async job completion affects create/upgrade replies; VT preparation/restoration failures can leave degraded console state.
- Study notes: key modern shift is pidfd-driven leader tracking (legacy FIFO removed); session stopping and final removal are intentionally separate phases.

## `sources/base-system/systemd/src/login/logind-session.h`
- Purpose: session domain model and policy macros.
- Important symbols/configuration: enums (`SessionState`, `SessionClass`, `SessionType`, `KillWhom`, `TTYValidity`), policy macros (`SESSION_CLASS_CAN_*`, `WANTS_*`, `PIN_USER`), `Session` struct and API prototypes.
- Dependencies: time/pidref/list abstractions and forward declarations.
- Integration role: defines behavioral rules used across D-Bus, varlink, user, seat, shutdown code.
- Risks: macro policy changes can silently alter authorization/GC/idle semantics across the daemon.
- Study notes: `SESSION_USER_INCOMPLETE` and class-upgrade path are important for staged login flows.

## `sources/base-system/systemd/src/login/logind-shutdown.c`
- Purpose: shared shutdown authorization and scheduled-shutdown reset logic.
- Important symbols/configuration: `manager_have_multiple_sessions()`, `log_shutdown_caller()`, `manager_verify_shutdown_creds()`, `manager_reset_scheduled_shutdown()`.
- Dependencies: polkit (bus+varlink async paths), inhibitor subsystem, session map scanning, event sources and `/run/nologin` handling.
- Integration role: gatekeeper invoked by shutdown entry points to enforce multi-session/inhibitor policy with optional interactive auth.
- Risks: nuanced control flow around blocked inhibitors and deferred polkit denials (`error_or_denial` path) is subtle; mistakes here are high-impact privilege bugs.
- Study notes: logic is transport-agnostic (`sd_bus_message` vs `sd_varlink`) but behaviorally aligned.

## `sources/base-system/systemd/src/login/logind-shutdown.h`
- Purpose: declarations for shutdown credential checks/reset helpers.
- Important symbols/configuration: `SHUTDOWN_SCHEDULE_FILE`, verifier prototype with bus/varlink dual mode constraint.
- Dependencies: forward declarations for manager/action types.
- Integration role: small boundary header used by D-Bus/varlink shutdown handlers.
- Risks: caller must respect “exactly one transport” contract.
- Study notes: comments document this contract clearly.

## `sources/base-system/systemd/src/login/logind-user-dbus.c`
- Purpose: D-Bus surface for `org.freedesktop.login1.User` objects.
- Important symbols/configuration: `user_vtable`, `user_object`, property getters (`Display`, `Sessions`, `IdleHint`, `Linger`), methods `Terminate`/`Kill`, `user_object_find`, `user_node_enumerator`, signal/change emitters.
- Dependencies: `sd-bus`, polkit, `User`/`Session` internals, user/session bus-path helpers.
- Integration role: external user-level management API and state projection from internal user/session tracking.
- Risks: object resolution includes `/self`; credentials-based resolution must remain tight; method auth is polkit-based and async.
- Study notes: `Sessions` and `Display` expose session object-path graph used by clients.

## `sources/base-system/systemd/src/login/logind-user-dbus.h`
- Purpose: exported user D-Bus interface declarations.
- Important symbols/configuration: `user_object`, path/signal helpers, terminate/kill method handlers.
- Dependencies: forward declarations + `STRV_MAKE` macro for changed signals.
- Integration role: shared API boundary between user core and D-Bus registration.
- Risks: same stringly-typed property-name caveat as session changed helper.
- Study notes: intentionally minimal, transport-focused.

## `sources/base-system/systemd/src/login/logind-user.c`
- Purpose: core user lifecycle and policy: creation/loading/saving, runtime/service-manager unit control, GC decisions, display election, idle aggregation, final cleanup.
- Important symbols/configuration: `user_new/free/start/stop/finalize/may_gc/get_state`, `user_start_service_manager`, `user_update_slice`, `user_elect_display`, `user_check_linger_file`, parsers (`config_parse_tmpfs_size`, compat tasks-max parser), state/gc string tables.
- Dependencies: manager bus/unit helpers, session list/state functions, linger file path, IPC cleanup, event timers, user record resource limits.
- Integration role: ties per-user login accounting to systemd units (`user-runtime-dir@`, `user@`, user slice), and mediates session effects on user visibility/state.
- Risks: GC and linger semantics are nuanced (startup exception for soft-reboot preserved `/run`); stop-delay logic can keep users alive unexpectedly; async slice update errors are non-fatal.
- Study notes: display election ranking is partial-order style (class/type preference) and designed for stability with upgrades.

## `sources/base-system/systemd/src/login/logind-user.h`
- Purpose: user domain model and public API.
- Important symbols/configuration: `UserState`, `UserGCMode`, `User` struct fields (unit/job tracking, display, timers, flags), lifecycle/query prototypes.
- Dependencies: list/time abstractions and forward types.
- Integration role: canonical contract used by session, D-Bus, varlink, and manager logic.
- Risks: `started`/`stopping` semantics are subtle but central to state and persistence behavior.
- Study notes: `USER_GC_BY_PIN` vs `USER_GC_BY_ANY` is a major policy switch.

## `sources/base-system/systemd/src/login/logind-utmp.c`
- Purpose: optional UTMP-based TTY enrichment for sessions and UTMP change monitoring.
- Important symbols/configuration: `manager_read_utmp`, `manager_connect_utmp`, `manager_reconnect_utmp`, `TTYValidity` transitions including `TTY_UTMP_INCONSISTENT`.
- Dependencies: compile-time `ENABLE_UTMP`, `utmpx` APIs, inotify event source, session lookup by leader PID.
- Integration role: supplements session TTY info when PAM-time tty is unavailable (notably ssh), which feeds idle heuristics for tty sessions.
- Risks: UTMP reliability is imperfect; multiplexed SSH can produce conflicting tty data and force invalidation; behavior is best-effort informational.
- Study notes: watch reconnect logic handles file replacement/unmount/overflow events.

## `sources/base-system/systemd/src/login/logind-utmp.h`
- Purpose: declarations for UTMP read/watch hooks.
- Important symbols/configuration: three manager-level UTMP functions.
- Dependencies: manager forward declarations.
- Integration role: narrow interface for manager startup/reconnect paths.
- Risks: none beyond compile-time feature gating assumptions.
- Study notes: implementation no-ops cleanly when UTMP support is disabled.

## `sources/base-system/systemd/src/login/logind-varlink.c`
- Purpose: varlink transport for login/shutdown operations (session create/release and shutdown actions).
- Important symbols/configuration: `manager_varlink_init/done`, session resolution helpers (`self`/`auto`), `vl_method_create_session`, `vl_method_release_session`, shutdown methods (`PowerOff/Reboot/Halt/KExec/SoftReboot`), `manager_do_shutdown_action`, `session_send_create_reply_varlink`.
- Dependencies: `sd-varlink`, JSON dispatch tables, polkit via varlink helpers, session/user/seat manager internals, shutdown credential verifier.
- Integration role: parallel API surface to D-Bus with same backend semantics and async completion patterns.
- Risks: strict parameter validation needed for seat/tty/vtnr coherence; privileged-peer checks are critical; async create flow must keep `create_link` lifecycle correct.
- Study notes: `auto` resolution consults peer user’s display session if direct session lookup fails.

## `sources/base-system/systemd/src/login/logind-varlink.h`
- Purpose: varlink entry-point declarations for logind.
- Important symbols/configuration: init/done APIs and varlink create-reply helper.
- Dependencies: forward declarations.
- Integration role: minimal bridge between manager/session core and varlink module.
- Risks: none beyond lifecycle correctness of server setup/teardown.
- Study notes: separates generic varlink server bootstrapping from session-specific reply logic.

## `sources/base-system/systemd/src/login/logind-wall.c`
- Purpose: schedules and emits wall/log warnings for pending shutdown/sleep actions.
- Important symbols/configuration: `when_wall()` cadence table, `logind_wall_tty_filter`, `warn_wall`, `wall_message_timeout_handler`, `manager_setup_wall_message_timer`.
- Dependencies: manager scheduled-shutdown fields, `wall()` broadcaster, event timer utilities, action-string helpers.
- Integration role: user-facing notification layer for scheduled shutdown actions, coordinated with shutdown scheduling state.
- Risks: timing edge cases around elapsed timestamps and repeated scheduling; tty filter deliberately suppresses some local sleep warnings.
- Study notes: announcement cadence is intentionally non-linear (minute-based thresholds then hourly remainder).

