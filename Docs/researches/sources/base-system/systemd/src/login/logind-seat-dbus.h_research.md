# Research: sources/base-system/systemd/src/login/logind-seat-dbus.h

Source group: `group-008723-fab95851f4d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/login/logind-dbus.c`
- **Purpose:** Main D-Bus implementation for `org.freedesktop.login1.Manager`; exposes login/session/seat/user APIs, shutdown/sleep control, inhibitors, scheduled shutdown, boot-loader/firmware reboot knobs, and related properties/signals.
- **Important symbols:** `manager_vtable`, `manager_object`, credential resolvers (`manager_get_*_from_creds`), session creation path (`manager_create_session*`), shutdown path (`method_do_shutdown_or_sleep`, `bus_manager_shutdown_or_sleep_now_or_later`, `manager_dispatch_delayed`), systemd job matchers (`match_job_removed`, `match_unit_removed`, `match_properties_changed`, `match_reloading`).
- **Configuration surfaced:** Manager properties mirror `logind.conf` state (handle key actions, idle policy, inhibitor/session limits, wall message toggles, runtime directory limits, maintenance window); supports legacy boolean “interactive” API and newer flag-based API.
- **Dependencies/integration:** Heavy use of `sd-bus`, `sd-event`, systemd manager D-Bus (`StartUnit`, `StartTransientUnit`, etc.), polkit checks, EFI/boot loader helpers, udev seat rules, session/seat/user subobjects.
- **Risks/notes:** Large security-sensitive surface (credential mapping + polkit async flow); multiple legacy/new API branches increase regression risk; delayed-action state machine (`delayed_action`, `action_job`, timer sources) is race-prone; notable suspicious non-EFI path mismatch in `method_set_reboot_to_boot_loader_entry` (`/run/systemd/reboot-boot-to-loader-entry` vs readers using `/run/systemd/reboot-to-boot-loader-entry`).

### `sources/base-system/systemd/src/login/logind-dbus.h`
- **Purpose:** Public interface for `logind-dbus.c` internals used across login manager modules.
- **Important symbols:** credential lookup helpers, delayed-dispatch/shutdown entry points, D-Bus match handlers, systemd unit/scope helpers, `manager_create_session`, `manager_object`.
- **Integration role:** Contract layer connecting session/user/seat code to D-Bus manager behavior.
- **Risks/study notes:** Header is broad; changes here ripple across many modules and can break manager lifecycle ordering.

### `sources/base-system/systemd/src/login/logind-device.c`
- **Purpose:** Seat device object lifecycle and seat attachment ordering.
- **Important symbols:** `device_new`, `device_free`, `device_attach`, internal `device_detach`.
- **Behavior details:** Maintains device list sorted by `master` first; detaching removes all `SessionDevice`s; seat `CanGraphical` updates when master-device presence changes.
- **Dependencies:** `Manager->devices` hashmap, `Seat` linked list, `session_device_free`, seat D-Bus change notifications.
- **Risks/study notes:** Ordering invariants (`master`-first) are assumed by `seat_has_master_device`; violating attach/detach discipline can desync seat graphical capability state.

### `sources/base-system/systemd/src/login/logind-device.h`
- **Purpose:** `Device` struct and API declarations.
- **Important symbols:** `Device` fields (`sysfs`, `seat`, `master`, timestamp, `session_devices` list), `device_new/free/attach`.
- **Integration role:** Shared type boundary between seat logic and session-device ACL/FD handling.
- **Risks/study notes:** `session_devices` ownership is with `Device`; callers must not free session-device nodes directly once linked.

### `sources/base-system/systemd/src/login/logind-forward.h`
- **Purpose:** Forward declarations for core logind types/enums to avoid include cycles.
- **Important symbols:** forward typedefs for `Manager`, `Seat`, `Session`, `User`, `Inhibitor`, plus key enums.
- **Integration role:** Central lightweight include for headers needing opaque pointers.
- **Risks/study notes:** Keep consistent with actual definitions; missing forward decls cause wide include churn.

### `sources/base-system/systemd/src/login/logind-gperf.gperf`
- **Purpose:** Perfect-hash config key table for parsing `logind.conf` (`Login.*` keys).
- **Important symbols/configuration:** Maps keys to parse funcs and `Manager` offsets (e.g., `Handle*`, `SleepOperation`, `InhibitorsMax`, `SessionsMax`, `DesignatedMaintenanceTime`, `WallMessages`, legacy `UserTasksMax` compat parser).
- **Dependencies:** `conf-parser`, `logind.h`, `logind-user.h`; generated lookup consumed by config loader.
- **Integration role:** Source of truth for accepted login manager config directives.
- **Risks/study notes:** Offset-based parsing is fragile to struct layout changes; parser/key mismatch silently alters runtime policy.

### `sources/base-system/systemd/src/login/logind-inhibit.c`
- **Purpose:** Inhibitor object lifecycle, persistence, FIFO-reference semantics, and inhibitor evaluation logic.
- **Important symbols:** `inhibitor_new/free/load/start/stop/create_fifo`, `manager_inhibit_what`, `manager_is_inhibited`, `inhibit_what_{to,from}_string`, `inhibit_mode_table`.
- **Behavior details:** Persists state in `/run/systemd/inhibit/*`; FIFO open/EOF tracks client liveness; supports block/block-weak/delay semantics and active-session filtering.
- **Dependencies:** `sd-event` IO watches, `PidRef`, session activity lookup, manager D-Bus property change emission.
- **Risks/study notes:** Restart recovery depends on state/FIFO consistency; PID recycle mitigation uses pidfd id but can still be edge-sensitive; inhibitor precedence rules (stronger mode wins) are policy-critical.

### `sources/base-system/systemd/src/login/logind-inhibit.h`
- **Purpose:** Inhibitor enums, struct, and API contracts.
- **Important symbols:** `InhibitWhat`, `InhibitMode`, `Inhibitor`, `ManagerIsInhibitedFlags`, `manager_is_inhibited`.
- **Integration role:** Shared semantic definitions consumed by D-Bus methods and power/sleep decision paths.
- **Risks/study notes:** Bitmask enum bounds (`_INHIBIT_WHAT_MAX`) must stay aligned with parser/serializer logic.

### `sources/base-system/systemd/src/login/logind-polkit.c`
- **Purpose:** Small policy helper for VT switching authorization.
- **Important symbol:** `check_polkit_chvt`.
- **Integration role:** Used by manager/seat D-Bus switch/activate methods.
- **Risks/study notes:** Build-time `ENABLE_POLKIT` changes security posture; without polkit, VT switching is allowed by default.

### `sources/base-system/systemd/src/login/logind-polkit.h`
- **Purpose:** Declaration for `check_polkit_chvt`.
- **Integration role:** Shared minimal interface between seat/manager D-Bus code and polkit helper.
- **Risks/study notes:** Thin wrapper, but centralizes a sensitive permission decision.

### `sources/base-system/systemd/src/login/logind-seat-dbus.c`
- **Purpose:** D-Bus object implementation for `org.freedesktop.login1.Seat`.
- **Important symbols:** `seat_vtable`, `seat_object`, `seat_object_find`, `seat_node_enumerator`, `seat_bus_path`, `bus_seat_method_terminate`, switch/activate methods.
- **Behavior details:** Exposes seat properties (`ActiveSession`, `Sessions`, idle hints, `CanGraphical`), enforces seat/session relationship, supports `/seat/self` and `/seat/auto` discovery based on caller creds.
- **Dependencies:** `sd-bus`, seat/session manager hashmaps, `check_polkit_chvt`, session activation path.
- **Risks/study notes:** Credential-dependent node enumeration can produce caller-specific object views; async polkit callbacks require idempotent method handlers.

### `sources/base-system/systemd/src/login/logind-seat-dbus.h`
- **Purpose:** Seat D-Bus interface declarations.
- **Important symbols:** `seat_object`, `seat_bus_path`, `seat_send_signal`, `seat_send_changed_strv`, `bus_seat_method_terminate`.
- **Integration role:** Shared seat D-Bus contract for manager and seat core.
- **Risks/study notes:** Property-change signal names passed as strings; typos won’t be compile-time caught.

### `sources/base-system/systemd/src/login/logind-seat.c`
- **Purpose:** Core seat model/lifecycle: creation, persistence, VT management, active-session switching, device-trigger and ACL coordination, GC policy.
- **Important symbols:** `seat_new/free/save/start/stop`, `seat_set_active`, `seat_switch_to*`, `seat_active_vt_changed`, `seat_attach_session`, `seat_claim/evict_position`, `seat_trigger_devices`, `static_node_acl`, `seat_may_gc`.
- **Behavior details:** Seat0/VT-specific behavior, auto-VT preallocation, active-session change pauses/resumes session devices, tracks triggered uevents by UUID before completing switch side effects.
- **Dependencies:** session/user/device/session-device modules, udev device enumeration/trigger APIs, ACL utilities, manager console fd and autovt spawning.
- **Risks/study notes:** Complex state transitions between VT signals, udev-trigger completion, and session pause/resume are timing-sensitive; `positions[]` mapping and gdm-greeter takeover compatibility are easy regression points; non-seat0 GC differs by design.

