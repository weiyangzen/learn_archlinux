# Research: sources/multimedia/wireplumber/modules/module-reserve-device/org.freedesktop.ReserveDevice1.xml

Source group: `group-026367-74731244a542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/modules/module-reserve-device/meson.build`
- **Purpose:** Build setup for the `module-reserve-device` internals: generates D-Bus interface bindings and enum helper code.
- **Important symbols/config:** `gnome.gdbus_codegen(...)` for `org.freedesktop.ReserveDevice1.xml`; `interface_prefix` and `namespace: 'Wp'`; `gnome.mkenums_simple(...)` over `plugin.h` + `reserve-device.h`; local include dir via `include_directories('.')`.
- **Dependencies:** Meson GNOME module tooling (`gdbus_codegen`, `mkenums_simple`), XML interface file, module headers.
- **Integration role:** Produces `reserve-device-interface.*` and `reserve-device-enums.*` consumed by runtime code (`reserve-device.c`, `transitions.c`, `plugin.c`).
- **Risks:** Interface/header changes require regeneration; mismatch between XML contract and C usage can break runtime behavior.
- **Study notes:** Track generated artifacts to understand symbol names like `wp_org_freedesktop_reserve_device1_*`.

### `sources/multimedia/wireplumber/modules/module-reserve-device/org.freedesktop.ReserveDevice1.xml`
- **Purpose:** Defines the D-Bus API contract for reservation arbitration.
- **Important symbols/config:** Interface `org.freedesktop.ReserveDevice1`; method `RequestRelease(priority:int) -> result:bool`; read-only properties `Priority`, `ApplicationName`, `ApplicationDeviceName`.
- **Dependencies:** Used by GLib D-Bus codegen and both proxy/skeleton code paths.
- **Integration role:** Canonical ABI shared between local owner and competing process owners.
- **Risks:** Contract is minimal; behavior semantics (e.g., how `result` is interpreted by callers) rely on implementation discipline.
- **Study notes:** This is the source of truth for generated `wp_org_freedesktop_reserve_device1_*` API.

### `sources/multimedia/wireplumber/modules/module-reserve-device/plugin.c`
- **Purpose:** Implements `WpReserveDevicePlugin` lifecycle and public action-signal API for creating/destroying/querying reservations.
- **Important symbols/config:** Action signals `create-reservation`, `destroy-reservation`, `get-reservation`, `get-dbus`; D-Bus state handler `on_dbus_state_changed`; hash table `reserve_devices`; constants from `plugin.h`.
- **Dependencies:** `WpPlugin` framework, `dbus-connection` plugin, GLib/GObject, `reserve-device` objects, generated enums.
- **Integration role:** Module entrypoint (`wireplumber__module_init`), broker between core/plugin world and per-device reservation objects.
- **Risks:** Hard dependency ordering on `"dbus-connection"`; state-gated operations return `NULL`/no-op when disconnected; reservation cleanup relies on hash-table destructor calling `"release"`.
- **Study notes:** Key control point is D-Bus connection transitions: connected creates manager; connecting/closed clears all reservations.

### `sources/multimedia/wireplumber/modules/module-reserve-device/plugin.h`
- **Purpose:** Declares plugin type, shared constants, and plugin instance fields.
- **Important symbols/config:** `FDO_RESERVE_DEVICE1_SERVICE`, `FDO_RESERVE_DEVICE1_PATH`; `WpReserveDevicePlugin` struct fields `dbus`, `reserve_devices`, `manager`.
- **Dependencies:** WirePlumber core headers (`wp/wp.h`), GLib D-Bus manager type.
- **Integration role:** Shared contract between plugin implementation and reserve-device logic.
- **Risks:** Public struct layout means tight coupling between C units; field misuse can cause lifecycle bugs.
- **Study notes:** Constants define bus name/object path naming templates used across module.

### `sources/multimedia/wireplumber/modules/module-reserve-device/reserve-device.c`
- **Purpose:** Implements per-device reservation object, state machine hooks, D-Bus name watching/owning, and release negotiation handling.
- **Important symbols/config:** States via `WpReserveDeviceState`; properties (`name`, `application-name`, `priority`, `state`, `owner-application-name`); action signals `acquire`, `release`, `deny-release`; event signal `release-requested(forced)`.
- **Dependencies:** Generated D-Bus interface bindings, transition class, plugin internals (`plugin->dbus`, `plugin->manager`), GLib bus ownership/watch APIs.
- **Integration role:** Runtime unit that exports D-Bus object, attempts name ownership, reacts to conflicts, and mediates release requests.
- **Risks:** Async race surface (`get_owner_call`, transition weak refs, name appeared/vanished callbacks); `deny-release` ignores its `success` argument and always completes `FALSE`; plugin weak-ref expiration mid-operation is possible (partly handled in transition layer).
- **Study notes:** Read alongside `transitions.c`: acquire behavior is split between object methods and transition callbacks (`on_name_acquired`/`on_name_lost`).

### `sources/multimedia/wireplumber/modules/module-reserve-device/reserve-device.h`
- **Purpose:** Declares `WpReserveDevice` type, state enum, internal fields, and helper functions for D-Bus export/name ownership.
- **Important symbols/config:** Enum values `UNKNOWN/BUSY/AVAILABLE/ACQUIRED`; fields tracking bus/service/object identity, transition ref, request invocation, watcher/owner IDs.
- **Dependencies:** WirePlumber base types and GLib types.
- **Integration role:** Shared definition consumed by plugin and transition code.
- **Risks:** Internal mutable fields are widely reachable within module C files; correctness depends on strict lifecycle conventions.
- **Study notes:** `watcher_id` and `owner_id` are central to bus arbitration cleanup.

### `sources/multimedia/wireplumber/modules/module-reserve-device/transitions.c`
- **Purpose:** Implements `WpReserveDeviceAcquireTransition`, the async multi-step acquire workflow.
- **Important symbols/config:** Steps: export object -> acquire no-force -> get proxy -> request release -> acquire with force -> unexport object; owner-state triad (`NONE/ACQUIRED/LOST`).
- **Dependencies:** `WpTransition` framework, generated D-Bus proxy calls (`RequestRelease`), reserve-device helpers, plugin D-Bus connection.
- **Integration role:** Encapsulates conflict-resolution strategy when trying to reserve a device already owned by another process.
- **Risks:** Outcome logic is callback-order sensitive; unusual mapping where successful `RequestRelease` sets owner state to `ACQUIRED` then still transitions to force-acquire path; proxy acquisition failures fall back to force behavior.
- **Study notes:** Verify intended semantics of `OWNER_STATE_*` transitions against freedesktop reserve-device protocol expectations.

### `sources/multimedia/wireplumber/modules/module-reserve-device/transitions.h`
- **Purpose:** Public declarations for acquire transition type and helpers.
- **Important symbols/config:** Constructor `wp_reserve_device_acquire_transition_new`; event bridges `..._name_acquired`/`..._name_lost`; result API `..._finish`.
- **Dependencies:** `reserve-device.h` and `WpTransition`/GIO async interfaces.
- **Integration role:** Interface used by `reserve-device.c` to start and resolve asynchronous acquire operations.
- **Risks:** Callers must ensure consistent callback wiring with bus-name events; misuse can deadlock state progression.
- **Study notes:** Minimal header, most behavioral detail is in `transitions.c` state-step graph.

