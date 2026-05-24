# Research: sources/base-system/dbus/bus/dir-watch-default.c

Source group: `group-001409-e98df5e4ccde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/bus/containers.c`
- **Purpose:** Implements container-specific sub-bus server lifecycle and APIs (`AddServer`, stop/listen/info/query), plus per-connection container membership tracking.
- **Important symbols/config:**
  - `BusContainerInstance`, `BusContainers`, `BusContainerCreatorData`.
  - Connection data slots: `contained_data_slot`, `container_creator_data_slot`.
  - Feature gate: `#ifdef DBUS_ENABLE_CONTAINERS` with hard `#error This feature is not ready for production use`.
  - Auth restricted to `EXTERNAL`; new connections constrained by UID via `allow_same_uid_only`.
- **Dependencies:** `connection.h`, `dispatch.h`, `driver.h`, `utils.h`, internal DBus hash/list/string/variant/server APIs, Unix UID/runtime-dir helpers.
- **Integration role:** Bridges driver methods to runtime behavior; creates per-container listening sockets, emits `InstanceRemoved`, enforces limits from `BusContext` (max containers, per-user limits, metadata size, per-container connection limits), and annotates contained connections for later policy/header handling.
- **Risks:**
  - Not production-ready by design (`#error`).
  - OOM retry loops during teardown/signaling could stall under persistent memory pressure.
  - Global data-slot lifecycle could be fragile if multiple `BusContainers` lifetimes overlap unexpectedly.
  - Heavy reliance on assertions for invariants; debug-vs-release behavior may differ.
- **Study notes:** Follow call chain `bus_driver_handle_message` → `bus_containers_handle_*`; inspect `bus_containers_remove_connection` for disconnect cleanup semantics and cycle-breaking.

## `sources/base-system/dbus/bus/containers.h`
- **Purpose:** Public bus-internal API for container subsystem lifecycle, method handlers, and connection membership queries.
- **Important symbols/config:** Exposes `bus_containers_handle_add_server/stop*/get*`, `bus_containers_supported_arguments_getter`, `bus_containers_connection_is_contained`, and `bus_clear_containers`.
- **Dependencies:** `bus.h`, DBus macros/types.
- **Integration role:** Contract used by driver/connection/context layers.
- **Risks:** API surface assumes correct feature gating and lifecycle discipline by callers.
- **Study notes:** Cross-check each declaration against `containers.c` plus driver method dispatch table.

## `sources/base-system/dbus/bus/dbus.service.in`
- **Purpose:** Systemd service template for the system bus daemon process.
- **Important symbols/config:** `ExecStart` uses `dbus-daemon --system --address=systemd: --nofork --systemd-activation`; `ExecReload` sends `ReloadConfig`; strong OOM priority (`OOMScoreAdjust=-900`); templated `User/Group`.
- **Dependencies:** systemd socket activation (`Requires=dbus.socket`), configure-time substitutions (`@...@`).
- **Integration role:** Runtime unit consumed by packaging/install.
- **Risks:** Mis-substitution of `@DBUS_USER@`/paths breaks startup or privilege model.
- **Study notes:** Validate generated unit after configure/install, not just template.

## `sources/base-system/dbus/bus/dbus.socket.in`
- **Purpose:** Systemd socket template for the system bus listen endpoint.
- **Important symbols/config:** `ListenStream=@DBUS_SYSTEM_SOCKET@`.
- **Dependencies:** systemd; configure substitution.
- **Integration role:** Activates/owns the bus socket used by service unit.
- **Risks:** Wrong socket path mismatches daemon expectations.
- **Study notes:** Compare resolved socket with daemon config and distro defaults.

## `sources/base-system/dbus/bus/desktop-file.c`
- **Purpose:** Minimal parser for D-Bus `.service`/desktop-style key-value files used in activation metadata loading.
- **Important symbols/config:**
  - Data model: `BusDesktopFile`, `BusDesktopFileSection`, `BusDesktopFileLine`.
  - Parser: `BusDesktopFileParser`, `parse_section_start`, `parse_key_value`, `unescape_string`.
  - Limits: file size hard cap 128 KiB; UTF-8 validation.
  - Locale-qualified keys are currently ignored (`key[locale]` lines skipped).
- **Dependencies:** DBus string/sysdeps/internals/utils.
- **Integration role:** Supplies activation/config readers with section/key lookup via `bus_desktop_file_get_raw/get_string`.
- **Risks:**
  - Linear scans for sections/keys; acceptable for small files but not optimized.
  - Locale handling is intentionally incomplete.
  - Parser is custom and permissive in some areas; must stay aligned with expected file grammar.
- **Study notes:** Track error names from `desktop-file.h`; inspect consumers to see required keys (`Name`, `Exec`, etc.) and validation done elsewhere.

## `sources/base-system/dbus/bus/desktop-file.h`
- **Purpose:** Declares desktop/service-file parser API and constant keys/error namespaces.
- **Important symbols/config:** Parse error names, `DBUS_SERVICE_SECTION`, key constants (`Name`, `Exec`, `User`, `SystemdService`, `AssumedAppArmorLabel`).
- **Dependencies:** `dbus.h`, `dbus-string.h`.
- **Integration role:** Shared contract for activation and related parsing logic.
- **Risks:** Constants must match consumer expectations and service file spec usage.
- **Study notes:** Good entry point for searching where each key is enforced.

## `sources/base-system/dbus/bus/dir-watch-default.c`
- **Purpose:** No-op fallback when no OS-specific directory watcher backend is enabled.
- **Important symbols/config:** `bus_set_watched_dirs` empty implementation.
- **Dependencies:** `dir-watch.h`.
- **Integration role:** Compiles on unsupported platforms without watch functionality.
- **Risks:** No automatic reload-on-directory-change behavior.
- **Study notes:** Check build-time backend selection to know when this path is active.

## `sources/base-system/dbus/bus/dir-watch-inotify.c`
- **Purpose:** inotify/QNX-backed directory watch implementation; triggers daemon reload via `SIGHUP` on changes.
- **Important symbols/config:**
  - Static global watcher state (`inotify_fd`, `wds[]`, `dirs[]`, `watch`, `loop`), max 128 dirs.
  - Events monitored: close-write/delete/move.
  - `_init_inotify`, `_set_watched_dirs_internal`, `_shutdown_inotify`.
- **Dependencies:** Linux/QNX inotify APIs, DBus loop/watch/list/sysdeps, `BusContext` logging.
- **Integration role:** Updates watch set while preserving overlap between old/new dir sets; integrates fd watch into DBus main loop.
- **Risks:**
  - Global static state implies process-global singleton, not multi-instance-friendly.
  - Error handling can silently degrade coverage (OOM/commented limitations).
  - Uses `kill(pid,SIGHUP)` side effect model rather than direct config reload API.
- **Study notes:** Compare behavior with kqueue backend for parity and corner cases (missing dirs, overflow limits).

## `sources/base-system/dbus/bus/dir-watch-kqueue.c`
- **Purpose:** BSD-style kqueue directory watcher backend; similarly emits `SIGHUP` on vnode changes.
- **Important symbols/config:**
  - Global state (`kq`, `fds[]`, `dirs[]`, `watch`, `loop`), max 128 dirs.
  - Watches vnode events `NOTE_DELETE|NOTE_EXTEND|NOTE_WRITE|NOTE_RENAME`.
  - Includes 500ms sleep to reduce install-time race.
- **Dependencies:** `kqueue/kevent`, DBus loop/watch/list/sysdeps.
- **Integration role:** Platform alternative to inotify with same logical contract.
- **Risks:**
  - Same singleton/global-state limitations.
  - Sleep-based race mitigation is heuristic and may affect responsiveness.
  - Partial failures may leave reduced watch coverage.
- **Study notes:** Verify shutdown/watch cleanup paths (`_shutdown_kqueue`) in failure and EBADF cases.

## `sources/base-system/dbus/bus/dir-watch.h`
- **Purpose:** Backend-agnostic watcher interface for updating watched directories.
- **Important symbols/config:** `bus_set_watched_dirs(BusContext*, DBusList**)`.
- **Dependencies:** `bus.h`.
- **Integration role:** Abstraction used by higher-level config/service-directory reload logic.
- **Risks:** Contract requires no monitoring gap across updates; backend quality determines actual guarantee.
- **Study notes:** Find callers to confirm update cadence and thread/context assumptions.

## `sources/base-system/dbus/bus/dispatch.c`
- **Purpose:** Core message dispatch pipeline for dbus-daemon plus extensive embedded test harnesses.
- **Important symbols/config:**
  - Runtime path: `bus_dispatch`, `bus_dispatch_matches`, `send_one_message`, filter registration helpers.
  - Enforces security policy checks, sender assignment, destination routing, activation trigger behavior, fd-capability checks, transaction capture/execute semantics.
  - Container header prep hook: `dbus_message_set_container_instance(message, NULL)` prior to routing.
  - Large `#ifdef DBUS_ENABLE_EMBEDDED_TESTS` section adds many integration/OOM tests for hello, match rules, activation, unix uid/pid, fd passing, etc.
- **Dependencies:** Connection/driver/services/activation/signals/test subsystems, DBus internals/message APIs, optional Unix fd passing APIs.
- **Integration role:** Central broker logic between incoming client messages and outgoing routed/broadcast traffic; transaction boundaries ensure consistent error/monitor behavior.
- **Risks:**
  - High complexity and many conditional paths (active vs inactive, addressed vs broadcast, activation/no-activation, OOM paths).
  - Behavior under OOM is heavily special-cased; regressions likely if transaction/error flow is modified.
  - Test code co-located with runtime logic increases file size and maintenance burden.
- **Study notes:** Start with non-test path (`bus_dispatch` + `bus_dispatch_matches`), then map where `bus_driver_handle_message` and activation are invoked; treat embedded tests as executable spec for edge behavior.

## `sources/base-system/dbus/bus/dispatch.h`
- **Purpose:** Public bus-internal interface for dispatch filter and message fanout matching.
- **Important symbols/config:** `bus_dispatch_add_connection`, `bus_dispatch_remove_connection`, `bus_dispatch_matches`.
- **Dependencies:** `dbus.h`, `connection.h`.
- **Integration role:** Allows connection management code to attach/detach dispatch behavior and lets other modules reuse match-routing path.
- **Risks:** Minimal; mostly ABI/API consistency with `dispatch.c`.
- **Study notes:** Useful anchor for locating all dispatch entry points in the bus codebase.

