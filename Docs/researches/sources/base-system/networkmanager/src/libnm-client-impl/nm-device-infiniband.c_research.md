# Research: sources/base-system/networkmanager/src/libnm-client-impl/nm-device-infiniband.c

Source group: `group-004001-d401c8428eeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/README.md](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/README.md)
- **Purpose:** Defines `libnm` split: connection model (`libnm-core-impl`) vs D-Bus client-side cache/object layer (`libnm-client-impl`).
- **Key points:** This directory is only the `NMClient`/cached D-Bus half; statically linked with core impl to form shared `libnm`.
- **Integration role:** Clarifies architectural boundary for contributors (client library internals, not daemon code).
- **Risk:** Misplacing daemon-only logic here breaks layering.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/libnm.pc.in](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/libnm.pc.in)
- **Purpose:** pkg-config metadata template for consumers of `libnm`.
- **Important config:** `Requires: gio-2.0`, include path `-I${includedir}/libnm`, link flag `-lnm`, exported vars like `vpnservicedir`.
- **Dependencies:** GLib/GIO at build+link consumer side.
- **Integration role:** Controls downstream compile/link behavior.
- **Risk:** Wrong paths or requires can silently break external builds.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/libnm.ver](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/libnm.ver)
- **Purpose:** Linker version-script defining exported ABI symbols and symbol-version nodes.
- **Important symbols/config:** Massive `libnm_1_x_y` node chain; `global:` exported API, `local: *;` hides everything else; comments enforce frozen historical nodes.
- **Integration role:** ABI compatibility contract for all `libnm` consumers.
- **Risk:** Editing old nodes or wrong node assignment causes ABI regressions; commented backport placeholders show deliberate versioning history management.
- **Study note:** New API should be appended only to current development node at file bottom.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/meson.build)
- **Purpose:** Builds `libnm-client-impl` static objects and final shared `libnm`.
- **Important config:** `link_whole` aggregation of many internal static libs; version script via `-Wl,--version-script`; pkg-config generation; optional export checks/tests; GIR/introspection/doc XML generation.
- **Dependencies:** `glib`, `libudev`, libnm core/public deps, dbus glue, python tools for docs.
- **Integration role:** Central build wiring for exported `libnm`, introspection artifacts, and docs pipelines.
- **Risk:** `link_whole` order/contents and version-script coupling are high impact; introspection/doc generation depends on env (`GI_TYPELIB_PATH`, `LD_LIBRARY_PATH`).

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-access-point.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-access-point.c)
- **Purpose:** `NMAccessPoint` object: cached Wi-Fi AP state + compatibility checks against `NMConnection`.
- **Important symbols:** getters (`nm_access_point_get_*`), `nm_access_point_connection_valid`, `nm_access_point_filter_connections`, D-Bus meta iface `_nml_dbus_meta_iface_nm_accesspoint`.
- **Dependencies:** NM wireless settings/security helpers, hwaddr parsing, Wi-Fi freq/channel helpers, NMObject D-Bus property update framework.
- **Integration role:** Used by `NMClient`/Wi-Fi device code to expose AP properties and filter usable profiles.
- **Risks:** Strict matching (SSID/BSSID/mode/band/channel/security) can reject borderline configs; deprecated `hw-address` alias handling must stay coherent with `bssid`.
- **Study note:** `last_seen` backport symbol macro indicates compatibility shims across symbol versions.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-active-connection.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-active-connection.c)
- **Purpose:** `NMActiveConnection` state/cache object for runtime activated profiles.
- **Important symbols:** getters for connection IDs/config objects/default routes/state flags/reason; `state-changed` signal; controller/master dual-property handling.
- **Dependencies:** `NMRemoteConnection`, `NMDevice`, DHCP/IP config objects, D-Bus property wrappers (`NMLDBusPropertyO/AO`), NMClient notify queue.
- **Integration role:** Primary runtime status object for clients tracking activation lifecycle.
- **Risks:** Old `Master` vs new `Controller` D-Bus property coexistence complexity; readiness special-case waits for remote connection initialization.
- **Study note:** state reason is signal-driven, not exposed as standard cached property yet (explicit TODO).

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-checkpoint.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-checkpoint.c)
- **Purpose:** `NMCheckpoint` object exposing rollback checkpoints from NM.
- **Important symbols:** `nm_checkpoint_get_devices`, `get_created`, `get_rollback_timeout`, D-Bus meta iface for `Created/Devices/RollbackTimeout`.
- **Dependencies:** NMObject D-Bus AO property for devices.
- **Integration role:** Supports transaction-like rollback workflows in higher-level client operations.
- **Risk:** Time semantics are `CLOCK_BOOTTIME` milliseconds; consumers must compare with compatible clock source.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-conn-utils.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-conn-utils.c)
- **Purpose:** Utility import path for WireGuard config files into `NMConnection`.
- **Important symbols:** `nm_conn_wireguard_import`, parser helpers (`line_match`, `value_split_word`, `_wg_complete_peer`).
- **Dependencies:** NM secret/file utils, WireGuard peer APIs, IP parsing helpers, connection/settings constructors, normalization.
- **Integration role:** Bridges `wg-quick`/`wg setconf`-style text config into persistent NM profile.
- **Risks:** Parser intentionally permissive but not fully script-equivalent; ignores hook commands (`PreUp/PreDown/...`), special handling for DNS/address coupling, route table behavior differs from `wg-quick`.
- **Study note:** Enforces filename as valid interface + `.conf`; returns detailed line-numbered parse errors.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-dbus-helpers.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-dbus-helpers.c)
- **Purpose:** Generic helpers for D-Bus bus selection and binding object/skeleton properties/method handlers.
- **Important symbols:** `_nm_dbus_bus_type`, `_nm_dbus_bind_properties`, `_nm_dbus_bind_methods`.
- **Dependencies:** GLib atomics, GObject property binding, GClosure marshaling.
- **Integration role:** Shared D-Bus glue used by libnm client/server-side generated interfaces.
- **Risk:** `LIBNM_USE_SESSION_BUS` env var can redirect bus globally; method meta-marshal forces boolean return `TRUE` (assumes handler semantics).

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-dbus-helpers.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-dbus-helpers.h)
- **Purpose:** Private declarations for D-Bus helper utilities.
- **Important config:** Compile guard enforces private/libnm-internal inclusion; `NM_DBUS_DEFAULT_TIMEOUT_MSEC 25000`.
- **Integration role:** Internal API contract for helper usage.
- **Risk:** Not public header; accidental external use will break on guard or internal ABI changes.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-default-libnm.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-default-libnm.h)
- **Purpose:** Common umbrella include for libnm-client-impl compilation units.
- **Important config:** Sets `NETWORKMANAGER_COMPILATION` mode to `NM_NETWORKMANAGER_COMPILATION_LIBNM`.
- **Dependencies:** Pulls core public headers (`nm-client`, device, connection, errors, etc.) and default GLib i18n header.
- **Integration role:** Normalizes compile environment/macros across this submodule.
- **Risk:** Macro mode affects conditional internals; misuse can expose/omit wrong declarations.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-6lowpan.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-6lowpan.c)
- **Purpose:** `NMDevice6Lowpan` specialization with parent-device relationship.
- **Important symbols:** `nm_device_6lowpan_get_parent`, D-Bus mapping for `Parent` + inherited hw-address update.
- **Dependencies:** NMObject property-O machinery.
- **Integration role:** Represents 6LoWPAN device topology for clients.
- **Risk:** Doc “Since” mismatch (`getter` says 1.42; property comment says 1.14) suggests historical annotation drift.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-adsl.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-adsl.c)
- **Purpose:** `NMDeviceAdsl` subtype exposing carrier and ADSL connection compatibility.
- **Important symbols:** `nm_device_adsl_get_carrier`, overridden `connection_compatible`, `get_setting_type`.
- **Dependencies:** ADSL setting and connection-type checks.
- **Integration role:** Ensures only ADSL profiles attach to ADSL devices.
- **Risk:** Compatibility logic is type-level only (no deeper parameter matching).

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-bond.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-bond.c)
- **Purpose:** `NMDeviceBond` subtype with carrier and member ports/slaves exposure.
- **Important symbols:** `get_carrier`, deprecated `get_slaves`, compatibility for bond setting.
- **Dependencies:** Generic device port update callbacks, bond setting type.
- **Integration role:** Client-facing bond runtime object; bridges old “slaves” API to modern “ports”.
- **Risk:** FIXME indicates missing deep port validation in compatibility checks.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-bridge.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-bridge.c)
- **Purpose:** `NMDeviceBridge` subtype for bridge carrier and ports/slaves.
- **Important symbols:** bridge `connection_compatible` with Bluetooth NAP exception path, deprecated `get_slaves`.
- **Dependencies:** bridge/bluetooth setting checks, device port property update callback.
- **Integration role:** Represents software bridge with backward-compatible API surface.
- **Risk:** Compatibility includes special-case NAP; may be surprising without reading `_nm_connection_get_setting_bluetooth_for_nap()` path.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-bt.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-bt.c)
- **Purpose:** `NMDeviceBt` subtype for Bluetooth device name/capabilities and profile matching.
- **Important symbols:** `nm_device_bt_get_name`, `get_capabilities`, helper `get_connection_bt_type`, compatibility checks.
- **Dependencies:** Bluetooth setting, MAC utilities, capability enums.
- **Integration role:** Enforces capability and address matching before activating BT profiles.
- **Risk:** Rejects NAP-type connection for this path; strict hwaddr validation can fail on malformed device state.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-dummy.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-dummy.c)
- **Purpose:** Minimal `NMDeviceDummy` subtype.
- **Important symbols:** compatibility requires dummy setting + explicit interface name.
- **Dependencies:** dummy/connection settings, hw-address D-Bus updater.
- **Integration role:** Lightweight virtual device support in client model.
- **Risk:** No extra properties; behavior relies almost entirely on base class + type checks.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ethernet.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ethernet.c)
- **Purpose:** `NMDeviceEthernet` subtype with permanent MAC, speed, carrier, s390 subchannels, and compatibility logic.
- **Important symbols:** getters, `match_subchans`, `connection_compatible` (wired/pppoe/veth), denylist checks.
- **Dependencies:** wired/pppoe/veth settings, hwaddr utilities, base device APIs.
- **Integration role:** Core matching logic for Ethernet-family profile activation.
- **Risks:** Complex matching matrix (subchannels, permanent/active MAC fallback, denylist validation); incorrect setting data yields hard incompatibility errors.
- **Study note:** Virtual devices may have empty permanent MAC; code intentionally falls back to active MAC.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-generic.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-generic.c)
- **Purpose:** `NMDeviceGeneric` subtype for non-specialized device classes.
- **Important symbols:** `type-description` property, generic setting compatibility requiring interface name.
- **Dependencies:** generic setting type and base device checks.
- **Integration role:** Catch-all client representation when specific device subtype is unavailable.
- **Risk:** Limited semantic validation beyond type/interface-name constraints.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-geneve.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-geneve.c)
- **Purpose:** `NMDeviceGeneve` subtype exposing tunnel runtime parameters (id/remote/tos/ttl/dst-port/df).
- **Important symbols:** `nm_device_geneve_get_*`, compatibility check validates setting ID matches device ID.
- **Dependencies:** geneve setting type, NMObject D-Bus property mapping.
- **Integration role:** Client-side state mirror for GENEVE tunnel devices.
- **Risks:** Compatibility only checks GENEVE ID (not all tunnel fields); doc/license header year `2026` stands out and may indicate forward-dated metadata.
- **Study note:** API introduced as `Since: 1.58` consistently across properties/getters.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-hsr.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-hsr.c)
- **Purpose:** `NMDeviceHsr` subtype for HSR/PRP redundancy devices.
- **Important symbols:** getters for `port1`, `port2`, `supervision_address`, `multicast_spec`, `prp`; object-reference properties via `NMLDBusPropertyO`.
- **Dependencies:** HSR setting headers and NMObject property framework.
- **Integration role:** Exposes topology/protocol details to clients for redundant Ethernet setups.
- **Risk:** Primarily read-only state mirror; no compatibility override, so validation behavior is inherited from base classes/other layers.

### FILE: [sources/base-system/networkmanager/src/libnm-client-impl/nm-device-infiniband.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-client-impl/nm-device-infiniband.c)
- **Purpose:** `NMDeviceInfiniband` subtype with carrier state and InfiniBand profile matching.
- **Important symbols:** `get_carrier`, compatibility requiring InfiniBand setting and MAC match (`INFINIBAND_ALEN`).
- **Dependencies:** InfiniBand setting, hwaddr parsing/match utility.
- **Integration role:** Ensures only compatible InfiniBand profiles activate on InfiniBand devices.
- **Risk:** Strict MAC validation/matching can reject profiles when addresses are absent/malformed.

