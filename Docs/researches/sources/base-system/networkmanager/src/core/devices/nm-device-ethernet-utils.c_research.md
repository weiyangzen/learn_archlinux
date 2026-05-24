# Research: sources/base-system/networkmanager/src/core/devices/nm-device-ethernet-utils.c

Source group: `group-003946-ccd4626db9d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/devices/meson.build`
- **Purpose:** Build-time composition for `src/core/devices`; includes device submodules by feature flags.
- **Key configuration gates:** `enable_modem_manager` (`wwan`, `bluetooth`), `enable_wifi`, `enable_teamdctl`, `enable_ovs`, `enable_tests`; `adsl` always included.
- **Dependencies:** Meson options defined elsewhere in the project.
- **Integration role:** Controls which device backends are compiled into NetworkManager core.
- **Risks/study notes:** Missing/incorrect feature flags silently exclude major device support at build time.

### `sources/base-system/networkmanager/src/core/devices/nm-device-6lowpan.c`
- **Purpose:** Implements `NMDevice6Lowpan` lifecycle, connection completion, parent tracking, and factory registration.
- **Important symbols:** `create_and_realize()`, `link_changed()`, `complete_connection()`, `update_connection()`, `parent_changed_notify()`, `NM_DEVICE_FACTORY_DEFINE_INTERNAL(6LOWPAN, ...)`.
- **Dependencies:** `NMSetting6Lowpan`, `nm_platform_link_6lowpan_add/get_properties`, generic `NMDevice` activation/state APIs.
- **Integration role:** Adds 6LoWPAN virtual link creation with strict parent-interface dependency; exports D-Bus interface `NM_DBUS_INTERFACE_DEVICE_6LOWPAN`.
- **Risks/study notes:** Creation fails hard without valid parent ifindex; parent/property refresh timing is critical for availability and activation correctness.

### `sources/base-system/networkmanager/src/core/devices/nm-device-6lowpan.h`
- **Purpose:** Public internal type declarations/macros for `NMDevice6Lowpan`.
- **Important symbols:** `NM_TYPE_DEVICE_6LOWPAN`, cast/check macros, `nm_device_6lowpan_get_type()`.
- **Dependencies:** Base `nm-device.h`.
- **Integration role:** Enables GObject typing and cross-module usage.
- **Risks/study notes:** Standard boilerplate; no behavior.

### `sources/base-system/networkmanager/src/core/devices/nm-device-bond.c`
- **Purpose:** Full bond controller implementation: creation, option sync/apply/reapply, port attach/detach, SLB orchestration.
- **Important symbols/config:** `OPTIONS_APPLY_SUBSET`, `OPTIONS_REAPPLY_SUBSET/FULL`, `_platform_lnk_bond_init_from_setting()`, `act_stage1_prepare()`, `can_reapply_change()`, `reapply_connection()`, `nm_device_bond_is_slb()`, `nm_device_bond_announce_ports_on_slb()`.
- **Dependencies:** `nm_platform` netlink/sysctl bond APIs, `NMSettingBond`/`NMSettingBondPort`, `NMBondManager` (balance-slb), controller APIs in `NMDevice`.
- **Integration role:** Acts as controller device for bond links, including live reconfiguration constraints and per-port option programming.
- **Risks/study notes:** Mixed netlink/sysctl paths and kernel capability checks can diverge; ARP target normalization/diff logic is subtle; reapply supports only whitelisted options.

### `sources/base-system/networkmanager/src/core/devices/nm-device-bond.h`
- **Purpose:** Type declarations plus bond-specific helper API.
- **Important symbols:** `nm_device_bond_is_slb()`, `nm_device_bond_announce_ports_on_slb()`.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Exposes SLB-related checks/actions to other core modules.
- **Risks/study notes:** Thin header; behavior lives in `.c`.

### `sources/base-system/networkmanager/src/core/devices/nm-device-bridge.c`
- **Purpose:** Bridge controller implementation with sysfs/netlink option mapping, VLAN management, and Bluetooth NAP support.
- **Important symbols/config:** `controller_options[]` mapping table; conversion helpers (`to/from_sysfs_*`); `bridge_set_vlan_options()`, `nm_device_reapply_bridge_port_vlans()`, `act_stage2_config()` (BT NAP async), `match_connection()` accepts bridge + bluetooth NAP.
- **Dependencies:** `nm_platform` bridge APIs, `NMSettingBridge`/`BridgePort`/`Bluetooth`, optional `nm_bt_vtable_network_server`.
- **Integration role:** Core bridge device backend handling both normal bridge profiles and Bluetooth NAP bridging.
- **Risks/study notes:** VLAN default PVID reset/recreate flow is order-sensitive; async BT registration state machine (`bt_cb_state`) can fail activation paths; relies on plugin availability for NAP.

### `sources/base-system/networkmanager/src/core/devices/nm-device-bridge.h`
- **Purpose:** Type declarations and bridge-specific exported hooks.
- **Important symbols:** `nm_bt_vtable_network_server` extern, `_nm_device_bridge_notify_unregister_bt_nap()`, `nm_device_reapply_bridge_port_vlans()`.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Connects bridge backend with Bluetooth plugin and port VLAN reapply calls.
- **Risks/study notes:** Extern vtable requires careful plugin lifecycle coordination.

### `sources/base-system/networkmanager/src/core/devices/nm-device-dummy.c`
- **Purpose:** Minimal software dummy interface backend.
- **Important symbols:** `create_and_realize()` via `nm_platform_link_dummy_add`, `complete_connection()`, `update_connection()`, internal factory macro.
- **Dependencies:** `NMSettingDummy`, `nm_platform`.
- **Integration role:** Supports dummy links as simple software devices.
- **Risks/study notes:** Low complexity; mostly creation/error plumbing.

### `sources/base-system/networkmanager/src/core/devices/nm-device-dummy.h`
- **Purpose:** Type declarations/macros for `NMDeviceDummy`.
- **Important symbols:** `NM_TYPE_DEVICE_DUMMY`, `nm_device_dummy_get_type()`.
- **Dependencies:** `nm-device-generic.h`.
- **Integration role:** GObject integration point.
- **Risks/study notes:** Boilerplate only.

### `sources/base-system/networkmanager/src/core/devices/nm-device-ethernet-utils.c`
- **Purpose:** Utility for generating default wired connection IDs.
- **Important symbols:** `nm_device_ethernet_utils_get_default_wired_name()`.
- **Dependencies:** GLib hash table and i18n string formatting.
- **Integration role:** Used by ethernet default-profile creation.
- **Risks/study notes:** Linear scan up to `G_MAXINT`; practical but theoretically unbounded.

### `sources/base-system/networkmanager/src/core/devices/nm-device-ethernet-utils.h`
- **Purpose:** Declaration for wired default-name utility.
- **Important symbols:** `nm_device_ethernet_utils_get_default_wired_name`.
- **Dependencies:** `GHashTable` type consumers.
- **Integration role:** Shared helper interface.
- **Risks/study notes:** None beyond `.c` behavior.

### `sources/base-system/networkmanager/src/core/devices/nm-device-ethernet.c`
- **Purpose:** Main wired backend with broad feature surface: plain ethernet, PPPoE, veth-compat handling, 802.1X/supplicant, DCB/FCoE, WOL, link negotiation, s390 metadata.
- **Important symbols/config:** large private state (`supplicant`, `ppp_data`, `dcb_wait`, ethtool restore); `act_stage1_prepare/act_stage2_config/act_stage3_ip_config`; `supplicant_*` flow; `_ppp_mgr_*` callbacks; `dcb_state()` state machine; `new_default_connection()` stable UUID strategy; `can_reapply_change()` whitelist.
- **Dependencies:** supplicant manager/interface, PPP manager, DCB helpers, platform ethtool/sysfs/netlink, settings (`wired`, `pppoe`, `802.1x`, `dcb`, `veth`), udev for s390.
- **Integration role:** Central physical wired device implementation and fallback for PPPoE (when no explicit parent).
- **Risks/study notes:** Complex async/timer-driven state machines (supplicant, PPP, DCB) are failure-prone; stage2 has explicit FIXME about re-entrancy; restoring ethtool/DCB on deactivate is critical to avoid persistent side effects.

### `sources/base-system/networkmanager/src/core/devices/nm-device-ethernet.h`
- **Purpose:** Type and property declarations for ethernet device class.
- **Important symbols:** `NM_DEVICE_ETHERNET_SPEED`, `NM_DEVICE_ETHERNET_S390_SUBCHANNELS`, struct with private pointer.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Exposes DBus/property-facing identifiers and type metadata.
- **Risks/study notes:** No runtime logic.

### `sources/base-system/networkmanager/src/core/devices/nm-device-factory.c`
- **Purpose:** Factory manager runtime: load/register factories, map by link type and setting type, instantiate devices.
- **Important symbols:** `nm_device_factory_create_device()`, `nm_device_factory_manager_find_factory_for_link_type/connection()`, `_add_factory()`, `nm_device_factory_manager_load_factories()`.
- **Dependencies:** GLib object/module system, plugin loader (`gmodule`), platform link types, internal factory get_type symbols.
- **Integration role:** Dispatch hub between discovered links/connections and specific device backends; loads both built-ins and plugin `.so` factories.
- **Risks/study notes:** Ordering in `factories_by_setting` list affects match resolution; plugin load errors degrade support silently except logs.

### `sources/base-system/networkmanager/src/core/devices/nm-device-factory.h`
- **Purpose:** Private API contract for internal device factories and manager helpers/macros.
- **Important symbols:** `NMDeviceFactoryClass` virtuals, `NM_DEVICE_FACTORY_DEFINE_INTERNAL`, `DECLARE_*_TYPES` macros, manager query/load APIs.
- **Dependencies:** `nm-device.h`, `nm-dbus-interface.h`.
- **Integration role:** Standardizes how each device backend advertises support and creates devices.
- **Risks/study notes:** Marked unstable/private; API changes are expected across NM versions.

### `sources/base-system/networkmanager/src/core/devices/nm-device-generic.c`
- **Purpose:** Generic device backend; supports dispatcher-provided device handlers for dynamic add/delete and unknown link fallback.
- **Important symbols:** `act_stage1_prepare()` async `device-add`, `deactivate_async()` async `device-delete`, `NM_DEVICE_GENERIC_HAS_DEVICE_HANDLER`, `nm_device_generic_new()`.
- **Dependencies:** dispatcher subsystem, platform link lookup, generic setting, base activation APIs.
- **Integration role:** Catch-all for links without specialized plugin; can behave as software-managed interface when handler exists.
- **Risks/study notes:** Activation/deactivation correctness depends on dispatcher responses (`IFINDEX`, name match); cancellation paths must avoid dangling callbacks.

### `sources/base-system/networkmanager/src/core/devices/nm-device-generic.h`
- **Purpose:** Type/property declarations for generic device.
- **Important symbols:** `NM_DEVICE_GENERIC_TYPE_DESCRIPTION`, `NM_DEVICE_GENERIC_HAS_DEVICE_HANDLER`, `nm_device_generic_new()`.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Interface surface for creating generic devices and querying properties.
- **Risks/study notes:** Behavior is in `.c`; header is straightforward.

