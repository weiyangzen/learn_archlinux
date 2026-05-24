# Research: sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-interface.c

Source group: `group-003953-05b96f49249d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/networkmanager/src/core/devices/ovs/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/meson.build)
- Purpose: Builds the OVS device plugin as a loadable NetworkManager core module (`nm-device-plugin-ovs`).
- Important symbols/configuration: `shared_module(...)`, source list (`nm-device-ovs-{bridge,interface,port}.c`, `nm-ovsdb.c`, `nm-ovs-factory.c`), `install_dir: nm_plugindir`, and export-check test `check-local-devices-ovs`.
- Dependencies: `core_plugin_dep` plus `jansson_dep`; linker script args/dependency enforce symbol export policy.
- Integration role: Registers this module into `core_plugins`, so OVS bridge/port/interface handling becomes available at runtime.
- Risks: Missing/incorrect linker-script exports can pass compile but fail module loading or API visibility checks.
- Study notes: Start here to understand plugin boundaries and what files form the OVS subsystem.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-bridge.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-bridge.c)
- Purpose: Implements the OVS bridge device type (`NMDeviceOvsBridge`) as a software controller device.
- Important symbols/configuration: `create_and_realize()`/`unrealize()` are mostly no-op; `is_controller = TRUE`; `ready_for_ip_config()` returns `FALSE`; `attach_port()` accepts only `NMDeviceOvsPort`; `can_reapply_change()` allows only selected OVS bridge keys plus external-ids/other-config.
- Dependencies: NM device framework, OVS settings (`NMSettingOvsBridge`, external IDs, other-config), and `nm_ovsdb_set_reapply()`.
- Integration role: Acts as the top-level OVS controller in NM’s bridge->port->interface hierarchy; exports D-Bus interface `NM_DBUS_INTERFACE_DEVICE_OVS_BRIDGE`.
- Risks: IP-config flow is intentionally unusual (stage3 marks ready while `ready_for_ip_config` is false); relies on higher-level orchestration to avoid mis-sequencing.
- Study notes: `nm_device_ovs_reapply_connection()` is shared logic used by bridge/port/interface classes to push reapply mutations to OVSDB.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-bridge.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-bridge.h)
- Purpose: Public type/macro declarations for `NMDeviceOvsBridge`.
- Important symbols/configuration: GObject type macros and `nm_device_ovs_reapply_connection(...)` declaration.
- Dependencies: Depends on NM core types (`NMDevice`, `NMConnection`) via included headers elsewhere.
- Integration role: Shared header used by other OVS device classes and factory code.
- Risks: Minimal; mostly ABI/type wiring.
- Study notes: Useful map of what bridge-specific API is intentionally exposed (very little).

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-interface.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-interface.c)
- Purpose: Implements OVS interface device behavior, including activation timing, link readiness, MTU handling, and safe deactivation.
- Important symbols/configuration: private `wait_link` state (`waiting`, `tun_ifindex`, cloned MAC tracking), `_netdev_tun_link_cb*` handlers, `act_stage3_ip_config()`, `deactivate_async()`, `check_connection_compatible()` allowing only `dpdk/internal/patch`.
- Dependencies: `NMOvsdb`, platform link events (`NM_PLATFORM_SIGNAL_LINK_CHANGED`), OVS and wired settings, active-connection controller chain.
- Integration role: Bridges OVSDB intent and kernel link reality, especially for `internal` interfaces and netdev datapath (TUN/TAP link appearance timing).
- Risks: Race-heavy area (OVSDB updates vs kernel link creation/removal); async callbacks require careful cancellation and source/signal cleanup; comments note shutdown cancellability FIXME.
- Study notes: Key file for understanding why OVS interface activation is delayed until link + cloned MAC are both ready.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-interface.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-interface.h)
- Purpose: Public type/macro declarations for `NMDeviceOvsInterface`.
- Important symbols/configuration: GObject type macros and `nm_device_ovs_interface_get_type()`.
- Dependencies: GObject/NM type system.
- Integration role: Interface class identity for factory and controller logic.
- Risks: Minimal.
- Study notes: No extra API surface; behavior is intentionally encapsulated in `.c`.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-port.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-port.c)
- Purpose: Implements OVS port device as controller over interfaces; owns add/remove interface operations in OVSDB.
- Important symbols/configuration: `attach_port()` calls `nm_ovsdb_add_interface(...)`; `detach_port()` calls `nm_ovsdb_del_interface(...)`; DPDK-specific MTU write through `nm_ovsdb_set_interface_mtu(...)`; reapply whitelist for port VLAN/bond/LACP/trunks plus external-ids/other-config.
- Dependencies: OVSDB API, active-connection chain (port -> bridge), OVS port/interface settings, wired MTU setting.
- Integration role: Middle layer in bridge->port->interface topology; translates NM attach/detach into OVSDB transactions.
- Risks: Async attach/detach error paths can force device failure; detached unmanaged/external cases require explicit OVSDB cleanup to avoid stale entries.
- Study notes: This is the main place where topology mutations are initiated.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-port.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-device-ovs-port.h)
- Purpose: Public type/macro declarations for `NMDeviceOvsPort`.
- Important symbols/configuration: GObject type macros and `nm_device_ovs_port_get_type()`.
- Dependencies: GObject/NM type system.
- Integration role: Class identity used by bridge logic and factory.
- Risks: Minimal.
- Study notes: Pure declaration header.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-ovs-factory.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-ovs-factory.c)
- Purpose: OVS device factory plugin: creates OVS devices from settings/platform and reacts to OVSDB monitor events.
- Important symbols/configuration: `NM_DEVICE_FACTORY_DECLARE_TYPES(...)`, `nm_device_factory_create()` sets `NM_CAPABILITY_OVS`, `create_device()`, and OVSDB signal handlers (`device-added`, `device-removed`, `interface-failed`).
- Dependencies: NM manager/settings/factory APIs, OVSDB singleton, OVS device classes.
- Integration role: Entry point that materializes/removes NM devices and propagates OVSDB failures into device/autoconnect state decisions.
- Risks: Subtype filtering is subtle (`internal/patch/system` distinctions); wrong filtering could create duplicate or missing devices.
- Study notes: Best file to understand discovery policy: when NM creates virtual OVS devices vs reuses existing kernel devices (`system` interface subtype).

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-ovsdb.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-ovsdb.c)
- Purpose: Core OVSDB client/transaction engine for NetworkManager OVS integration.
- Important symbols/configuration: command queue (`OvsdbMethodCall`, `OvsdbCommand`), monitor/update synchronization, JSON-RPC read/write loop, transaction builders (`_add_interface`, `_delete_interface`, `_j_create_strdict_new`, reapply mutation helpers), readiness/cleanup logic, and signals (`DEVICE_ADDED/REMOVED`, `INTERFACE_FAILED`, `READY`).
- Dependencies: `jansson` JSON library, NM platform and manager, OVS setting types, privileged FD helper (`nm_priv_helper_call_get_fd`).
- Integration role: Single source of truth for OVSDB state in NM; mediates all bridge/port/interface CRUD, emits model-change signals consumed by factory/devices, and gates readiness until stale NM-created OVS interfaces are cleaned up.
- Risks: High complexity and race sensitivity (OVSDB vs kernel link timing); partial JSON/incomplete socket data handling can trigger reconnects; several `FIXME(shutdown)` and cancellation limitations indicate potential shutdown edge cases.
- Study notes: Critical to study call ordering: monitor is queued first to synchronize state before transact operations; add/delete use optimistic concurrency via `wait` expectations to detect races with other OVSDB clients.

### [sources/base-system/networkmanager/src/core/devices/ovs/nm-ovsdb.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/devices/ovs/nm-ovsdb.h)
- Purpose: Public API for the OVSDB singleton service used by OVS device classes/factory.
- Important symbols/configuration: signal names (`NM_OVSDB_DEVICE_ADDED`, etc.), CRUD/reapply APIs (`nm_ovsdb_add_interface`, `nm_ovsdb_del_interface`, `nm_ovsdb_set_interface_mtu`, `nm_ovsdb_set_reapply`), readiness query `nm_ovsdb_is_ready`.
- Dependencies: NM core types (`NMConnection`, `NMDevice`, OVS setting structs, `NMDeviceType`).
- Integration role: Defines the contract between device/factory layers and OVSDB transport/state engine.
- Risks: API exposes async callbacks without explicit cancellable in signatures for most methods, so caller lifecycle discipline matters.
- Study notes: Treat as stable boundary; implementation complexity is intentionally hidden in `nm-ovsdb.c`.

