# Research: sources/base-system/systemd/src/core/dbus-timer.c

Source group: `group-008609-99da0e293524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/core/dbus-timer.c`
- **Purpose:** Implements `org.freedesktop.systemd1.Timer` D-Bus properties and transient property setters for timer units.
- **Important symbols/config:**
  - `bus_timer_vtable[]` exposes timer properties (monotonic/calendar timer arrays, next elapse fields, randomness, persistence, wake, result).
  - `property_get_monotonic_timers()` returns `a(stt)` tuples `(base, value, next_elapse)`.
  - `property_get_calendar_timers()` returns `a(sst)` tuples `(base, calendar-spec-string, next_elapse)`.
  - `bus_timer_set_transient_property()` parses writable transient inputs including legacy names (`AccuracySec`, `OnCalendar`, `On*Sec`).
- **Dependencies:** `timer.h`/`Timer`, `calendarspec.h`, generic bus helpers (`bus_set_transient_*`, property getters), unit writer APIs (`unit_write_settingf`).
- **Integration role:** Timer-specific extension point used by generic unit property flow (`bus_unit_set_properties()` calls unit-type `bus_set_property`).
- **Risks / caveats:**
  - Empty `TimersMonotonic`/`TimersCalendar` clears all timer values (`timer_free_values` + reset setting).
  - Legacy compatibility branches increase API surface and behavior paths.
  - No deduplication of added timer entries in this layer.
- **Study notes:** Trace from `bus_unit_set_properties()` -> type vtable `bus_set_property` -> these setters; verify signatures `(st)/(ss)` and clearing semantics.

## FILE: `sources/base-system/systemd/src/core/dbus-timer.h`
- **Purpose:** Public declarations for timer D-Bus vtable and property setter entrypoint.
- **Important symbols:** `bus_timer_vtable[]`, `bus_timer_set_property(...)`.
- **Dependencies:** `sd-bus-vtable.h`, forward declarations from `core-forward.h`.
- **Integration role:** Included by D-Bus object registration code (`dbus.c`) and unit property pipeline.
- **Risks:** Minimal; correctness depends on matching vtable and implementation signatures.
- **Study notes:** Use as index to find timer D-Bus surface quickly.

## FILE: `sources/base-system/systemd/src/core/dbus-unit.c`
- **Purpose:** Core D-Bus implementation for generic unit interface plus cgroup-oriented unit interface; includes methods, properties, signaling, job queuing, transient/live property mutation.
- **Important symbols/config:**
  - `bus_unit_vtable[]` (`org.freedesktop.systemd1.Unit`) and `bus_unit_cgroup_vtable[]`.
  - Method handlers: start/stop/reload/restart variants, `EnqueueJob`, `Kill`, `KillSubgroup`, `SetProperties`, `Clean`, `Freeze/Thaw`, process attach/remove methods.
  - `bus_unit_set_properties()` two-pass logic (validate pass with no-op flags, then apply pass).
  - `bus_unit_queue_job_one()/bus_unit_queue_job()` central job creation/reply formatting.
  - Signal helpers: `bus_unit_send_change_signal`, pending/freezer reply handling, removed signal.
- **Dependencies:** `sd-bus`, SELinux checks (`mac_selinux_unit_access_check`), polkit async helpers, unit/job/manager/cgroup/process helpers, path/unit-name validators.
- **Integration role:** Main control plane for runtime unit operations over D-Bus; invoked by manager object routing and unit-type vtables.
- **Risks / caveats:**
  - High complexity and many branches; subtle regressions likely when extending property handling.
  - Property semantics depend on unit state (`transient && UNIT_STUB` gate).
  - In provided snippet, `KillSubgroup` vtable args appear inconsistent with parser (`"ssi"` expected in handler); verify against full source.
  - Two-pass approach is “transaction-like” but relies on handlers honoring no-op flags correctly.
- **Study notes:** Best read in layers: (1) vtables/surface, (2) auth checks, (3) property setting pipeline, (4) signal dispatch and bus tracking lifecycle.

## FILE: `sources/base-system/systemd/src/core/dbus-unit.h`
- **Purpose:** Declarations for unit D-Bus vtables, method handlers, job queue helpers, property-setting API, and bus tracking helpers.
- **Important symbols:** `bus_unit_vtable[]`, `bus_unit_cgroup_vtable[]`, `BusUnitQueueFlags`.
- **Dependencies:** `sd-bus-vtable.h`, `core-forward.h`.
- **Integration role:** Shared header used by manager registration (`dbus.c`) and other core modules invoking unit D-Bus helpers.
- **Risks:** Interface drift risk if signatures change in `.c` but not header.
- **Study notes:** Good map of externally visible entrypoints from `dbus-unit.c`.

## FILE: `sources/base-system/systemd/src/core/dbus-util.c`
- **Purpose:** Common D-Bus helper implementations used across unit types (property getters, transient setters, polkit verification wrappers, mount-option parsing).
- **Important symbols/config:**
  - Generic setters: `bus_set_transient_*` (string/bool/tristate/usec/path/reboot parameter/etc).
  - Authorization wrappers: `bus_verify_manage_units_async_*`, `bus_verify_manage_unit_files_async`, etc.
  - `bus_read_mount_options()` parses `a(ss)` into `MountOptions`, validates partition names/options.
  - `bus_property_get_activation_details()` emits `a(ss)` key-value details.
- **Dependencies:** polkit helper (`bus_verify_polkit_async`), unit write helpers, path/user validators, mount/partition utilities.
- **Integration role:** Shared infrastructure called heavily from `dbus-unit.c` and type-specific D-Bus modules.
- **Risks / caveats:**
  - `bus_set_transient_usec_internal()` assumes property name ends with `USec` for rewrite to `...Sec=` formatting.
  - Escaping/serialization behavior in `bus_read_mount_options()` must stay aligned with parser consumers.
- **Study notes:** Central place for common validation and persistence formatting rules.

## FILE: `sources/base-system/systemd/src/core/dbus-util.h`
- **Purpose:** Macro-based generator definitions and declarations for shared D-Bus transient setter/auth helper APIs.
- **Important symbols:**
  - Macros: `BUS_DEFINE_SET_TRANSIENT*` families (`_IS_VALID`, `_TO_STRING`, `_PARSE`, etc.).
  - Function declarations matching instantiated helpers in `.c`.
- **Dependencies:** `sd-bus.h`, unit/core forward types, string helpers.
- **Integration role:** Reduces boilerplate in many unit-type D-Bus modules.
- **Risks:** Macro misuse can hide type/signature mistakes; behavior consistency depends on call-site naming conventions.
- **Study notes:** Understand macro templates first; then locate concrete expansions in `.c` files.

## FILE: `sources/base-system/systemd/src/core/dbus.c`
- **Purpose:** Initializes and tears down systemd’s D-Bus connectivity, registers object trees/vtables, handles bus lifecycle and cross-bus signaling.
- **Important symbols/config:**
  - Object implementation tree (`bus_manager_object`) wiring manager, job, unit, and per-unit-type interfaces.
  - Bus setup paths: `bus_init_api`, `bus_init_system`, `bus_init_private`.
  - Connection handling: private socket accept (`bus_on_connection`), disconnect signal handler, connection cap `CONNECTIONS_MAX`.
  - Broadcast helpers: `bus_foreach_bus`, queued reload message sender, property-dump/introspection helpers.
- **Dependencies:** `sd-bus`, object/vtable registration infra, manager/job/unit modules, SELinux filter (conditional), set/hashmap utilities.
- **Integration role:** Root D-Bus glue module that exposes all core manager/unit APIs and routes messages to type-specific vtables.
- **Risks / caveats:**
  - Lifecycle cleanup is intricate (tracks, pending replies, subscriptions); leaks/stale refs are easy to introduce.
  - API/system/private bus sharing logic depends on manager scope and reexec paths.
  - Fixed private-connection limit can become operational bottleneck in extreme scenarios.
- **Study notes:** Follow control flow: setup -> object registration -> dispatch helpers -> teardown/reexec serialization.

## FILE: `sources/base-system/systemd/src/core/dbus.h`
- **Purpose:** Public interface for D-Bus initialization/teardown, bus iteration helpers, and introspection/property dump utilities.
- **Important symbols:** `bus_init_*`, `bus_done_*`, `bus_foreach_bus`, `manager_bus_n_queued_write`, `dump_bus_properties`.
- **Dependencies:** forward `Manager`/`FDSet` types via `core-forward.h`.
- **Integration role:** Entry points used by manager lifecycle and reexec logic.
- **Risks:** Small surface; main risk is call-order misuse by callers.
- **Study notes:** Use as top-level API index for bus subsystem lifecycle.

## FILE: `sources/base-system/systemd/src/core/device.c`
- **Purpose:** Implements `.device` unit behavior driven by udev + kernel visibility; manages state machine, unit creation for syspath/devnode/devlinks/aliases, and dependency wiring.
- **Important symbols/config:**
  - State mapping: `DeviceState` -> `UnitActiveState` via `state_translation_table`.
  - Presence bitmask logic: `DeviceFound` (`UDEV`, `MOUNT`, `SWAP`) merged through `device_update_found_one`.
  - Core setup paths: `device_setup_unit(s)`, `device_setup_extra_units`, `device_dispatch_io` (udev event handler).
  - Serialization/coldplug/catchup paths preserve state across reload/reexec/switch-root.
  - Udev property integration: `SYSTEMD_WANTS`, `SYSTEMD_ALIAS`, `SYSTEMD_READY`, `SYSTEMD_MOUNT_DEVICE_BOUND`.
- **Dependencies:** `sd-device` monitor/enumerator APIs, manager/unit dependency APIs, swap integration, path/unit-name utilities.
- **Integration role:** Device discovery and activation engine feeding generic unit state/dependency system.
- **Risks / caveats:**
  - Complex race-sensitive logic around switch-root, reexec, and udev processing windows.
  - Multiple units per same sysfs path require careful linked-list/hashmap maintenance.
  - Dynamic `SYSTEMD_WANTS` updates can trigger runtime jobs; behavior depends on previous remembered values.
- **Study notes:** Focus on three pipelines: enumeration, uevent dispatch, and `found/state` transitions; comments document known historical race issues and fixes.

## FILE: `sources/base-system/systemd/src/core/device.h`
- **Purpose:** Declares `Device` unit structure, `DeviceFound` bitmask, and external helpers.
- **Important symbols:**
  - `DeviceFound` enum (`DEVICE_FOUND_UDEV/MOUNT/SWAP`).
  - `struct Device` fields: sysfs/path identity, same-sysfs linked list, state/found tracking, processed flag, bind_mounts, cached wants.
  - APIs: `device_found_node()`, `device_shall_be_bound_by()`, `device_vtable`.
- **Dependencies:** unit core types and cast macro.
- **Integration role:** Shared contract between device implementation and the broader unit manager.
- **Risks:** Struct evolution must stay aligned with serialization/deserialization and state machine logic.
- **Study notes:** Read with `device.c` to map each field to lifecycle phase (enumerate, coldplug, runtime updates).

