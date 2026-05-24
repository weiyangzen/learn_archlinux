# Research: sources/base-system/networkmanager/docs/internal/device-state-machine.drawio

Source group: `group-003899-bd6f538fc4b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/docs/internal/daemon.drawio`
- **Purpose:** Editable source diagram (diagrams.net) for NetworkManager daemon internal architecture.
- **Important symbols/configuration:** `Manager` is central; connected to `Settings`, `ActiveConnection`, `DeviceFactory`, `Device`; plugin/variant groupings include `SettingsPlugin` (`Keyfile`, `Ifcfg-rh`, `Ifupdown`), `DnsPlugin` (`DnsSystemdResolved`, `DnsDnsmasq`), `DhcpClient` variants (`DhcpDhclient`, `DhcpNettools`, `DhcpSystemd`), and concrete device types (`DeviceEthernet`, `DeviceWiFi`, `...`).
- **Dependencies:** Encodes relationships later explained in `daemon.md`; uses draw.io XML model (`mxCell`, `mxGeometry`) with styling conventions (solid vs dashed arrows, braces for grouped families).
- **Integration role:** Canonical editable architecture map used to generate/read alongside `daemon.png`.
- **Risks:** Diagram can drift from code and prose; unlabeled edges/braces rely on reader inference.

### `sources/base-system/networkmanager/docs/internal/daemon.md`
- **Purpose:** Narrative explanation of daemon components and responsibilities.
- **Important symbols/configuration:** Covers `Manager`, `Policy`, `Settings`, device plugins/factories, `Platform`, and supporting managers (`DnsManager`, `HostnameManager`, `RfkillManager`, `AuthManager`, `DbusManager`, `SleepMonitor`, `SessionMonitor`, `Dispatcher`).
- **Dependencies:** References `daemon.png`, D-Bus introspection object (`/org/freedesktop/NetworkManager` XML), `man nm-settings`, and `device.md`.
- **Integration role:** Bridges high-level architecture to operational behavior and modular dependency model (optional plugins for minimal installs).
- **Risks:** Doc/code drift likely in fast-moving modules; minor textual issues (e.g., typo-like wording) suggest editorial lag.

### `sources/base-system/networkmanager/docs/internal/daemon.png`
- **Purpose:** Rendered architecture image consumed by Markdown docs.
- **Important symbols/configuration:** Binary PNG with embedded `mxfile` metadata chunk, preserving diagram provenance/version.
- **Dependencies:** Referenced directly by `daemon.md`; derived from draw.io source.
- **Integration role:** User-facing visualization for readers who do not open draw.io XML.
- **Risks:** Easy to become stale if drawio changes without re-export; binary diff is hard to review.

### `sources/base-system/networkmanager/docs/internal/device-state-machine.drawio`
- **Purpose:** Editable source for device activation/deactivation state machine.
- **Important symbols/configuration:** States include `UNMANAGED`, `UNAVAILABLE`, `DISCONNECTED`, `PREPARE`, `NEED_AUTH`, `CONFIG`, `IP_CONFIG`, `IP_CHECK`, `SECONDARIES`, `ACTIVATED`, `DEACTIVATING`, `FAILED`; swimlane labeled “Device activation”; explicit `FAILED -> DISCONNECTED` and `ACTIVATED -> DEACTIVATING -> DISCONNECTED`.
- **Dependencies:** Visual counterpart to detailed semantics in `device.md`.
- **Integration role:** Quick reference for lifecycle transitions and activation path boundaries.
- **Risks:** Missing transition labels/conditions in the diagram require prose/code lookup for precise triggers.

### `sources/base-system/networkmanager/docs/internal/device-state-machine.png`
- **Purpose:** Rendered state-machine image for documentation consumption.
- **Important symbols/configuration:** PNG with embedded draw.io metadata, mirroring the drawio graph.
- **Dependencies:** Included by `device.md`.
- **Integration role:** Readable state-flow artifact for docs and reviews.
- **Risks:** Same stale-export risk as other PNG artifacts; binary-only review obscures semantic changes.

### `sources/base-system/networkmanager/docs/internal/device.md`
- **Purpose:** Deep internal guide to NM device model, activation flow, state machine, unmanaged logic, and external/managed-type behavior.
- **Important symbols/configuration:** Core properties (`iface`, `ifindex`, `ip_ifindex`, `state`, `l3cfg`); activation APIs/functions (`ActivateConnection`, `AddAndActivateConnection`, `impl_manager_*`, `nm_manager_activate_connection`); active-connection split (`settings-connection` vs `applied-connection`); state transitions centered on `_set_state_full()`; unmanaged flags (`SLEEPING`, `QUITTING`, `PLATFORM_INIT`, `USER_*`, `USER_UDEV`, `EXTERNAL_DOWN`); managed-type values (`EXTERNAL`, `ASSUME` deprecated, `FULL`, `REMOVED`).
- **Dependencies:** Ties to `nm-device.c`, `nm-policy.c`, manager activation paths, dispatcher events (`pre-up`, `up`, `pre-down`, `down`), and `device-state-machine.png`.
- **Integration role:** Primary textual contract linking architecture docs to runtime behavior and call paths.
- **Risks:** High drift risk versus implementation details (state handling and flag semantics evolve); this file should be validated against current `nm-device.c`/`nm-policy.c` during debugging or refactors.
- **Study notes:** Best follow-up sequence is `device.md` state section -> `_set_state_full()` -> stage scheduling helpers -> policy callback `device_state_changed()` -> unmanaged flag handling in `_set_unmanaged_flags()`.

