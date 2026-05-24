# Research: sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-p2p-peer.c

Source group: `group-003958-2c40087f5e49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-iwd-manager.c`
- **Purpose:** Singleton bridge between NetworkManager and IWD: tracks IWD D-Bus objects, exports IWD agent/netconfig agent, mirrors KnownNetwork state to `NMSettingsConnection`, mirrors NM Wi-Fi profiles to IWD config files, and manages IWD P2P/WFD coordination.
- **Important symbols/config:** `NMIwdManagerPrivate`, `KnownNetworkId`, `KnownNetworkData`, `RecentlyMirroredData`; callbacks `agent_dbus_method_cb`, `netconfig_agent_dbus_method_cb`, `interface_added/removed`, `connection_added/removed`; mirror flow `mirror_connection()`, `sett_conn_changed()`; config path logic `get_config_path()` and `nm_config_data_get_iwd_config_path(...)`; signal `NM_IWD_MANAGER_P2P_DEVICE_ADDED`.
- **Dependencies:** GLib/GObject/GDBus object manager, `NMManager`, `NMSettings`, `NMDeviceIwd`, `NMDeviceIwdP2P`, and conversion helpers in `nm-wifi-utils.c`.
- **Integration role:** Core IWD backend control plane for Wi-Fi and P2P devices; keeps NM internal connection model and IWD-known networks loosely synchronized.
- **Risks:** Heavy async/event-order complexity; relies on cached D-Bus properties being present; mirrored-profile file conflict handling can skip updates; 802.1x “recently mirrored” behavior is time-window heuristic (2s).
- **Study notes:** Read lifecycle in order: `nm_iwd_manager_init()` -> `prepare_object_manager()` -> `got_object_manager()` -> interface/object callbacks -> `dispose()`.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-iwd-manager.h`
- **Purpose:** Public/internal contract for the IWD manager singleton.
- **Important symbols/config:** IWD service/interface/path constants (`NM_IWD_SERVICE`, `NM_IWD_*_INTERFACE`, `NM_IWD_AGENT_PATH`), type macros, APIs for known-network lookup, AP mirror connection lookup, netconfig state, WFD registration, and recent-mirror check.
- **Dependencies:** `nm-wifi-utils.h` for `NMIwdNetworkSecurity`/`NMIwdWfdInfo`; `nm-wifi-ap.h`; core device/settings types.
- **Integration role:** Shared header used by IWD device, factory, and P2P code to talk to the central manager.
- **Risks:** Constants must stay aligned with IWD D-Bus API names.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-ap.c`
- **Purpose:** GObject/DBus model for one Wi-Fi access point (scanned or synthesized).
- **Important symbols/config:** `NMWifiAPPrivate` fields (SSID/BSSID/freq/security flags/strength/etc.); update path `nm_wifi_ap_update_from_properties()`; compatibility path `nm_wifi_ap_check_compatible()`; completion path `nm_wifi_ap_complete_connection()`; synthetic AP creation `nm_wifi_ap_new_fake_from_connection()`.
- **Dependencies:** Supplicant BSS info, wireless setting/security APIs, `nm_wifi_utils_complete_connection()`, DBus object framework.
- **Integration role:** Canonical AP representation used by both wpa_supplicant and IWD-backed device flows.
- **Risks:** Some fields intentionally never cleared once learned (SSID/BSSID); fake AP security inference may be approximate for uncommon profiles.
- **Study notes:** Security flag synthesis helpers `has_proto()`, `add_pair_ciphers()`, `add_group_ciphers()` explain how profile security is projected into AP capabilities.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-ap.h`
- **Purpose:** API surface for AP object creation, mutation, compatibility checks, string/debug output, and AP-list helpers.
- **Important symbols/config:** property-name macros (`NM_WIFI_AP_*`), list helpers (`nm_wifi_aps_get_paths`, `nm_wifi_aps_find_first_compatible`), lookup helper (`nm_wifi_ap_lookup_for_device`).
- **Dependencies:** DBus object layer, NM connection/settings/public wifi enums.
- **Integration role:** Shared AP contract across Wi-Fi device implementations and DBus handlers.
- **Risks:** Callers must obey object ownership/lifetime and ensure device association consistency.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-common.c`
- **Purpose:** Shared Wi-Fi DBus interface implementation for both classic `NMDeviceWifi` and `NMDeviceIwd`.
- **Important symbols/config:** dispatchers `_dispatch_get_aps()` and `_dispatch_request_scan()` with `#if WITH_IWD`; DBus method handlers for `GetAccessPoints`, `GetAllAccessPoints`, `RequestScan`; exported interface/signal descriptors (`nm_interface_info_device_wireless`, `nm_signal_info_wireless_access_point_added/removed`).
- **Dependencies:** `nm-wifi-ap`, `nm-device-wifi`, optional `nm-device-iwd`, dbus manager utilities.
- **Integration role:** Normalizes DBus behavior regardless of backend.
- **Risks:** Backend divergence must remain hidden behind dispatchers or DBus behavior drifts.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-common.h`
- **Purpose:** Declarations for shared Wi-Fi DBus interface metadata and AP-added/removed signal helper.
- **Important symbols/config:** `nm_device_wifi_emit_signal_access_point()`, external DBus interface/signal info objects.
- **Dependencies:** DBus utility types and `nm-wifi-ap.h`.
- **Integration role:** Glue header used by device implementations exposing wireless DBus API.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-factory.c`
- **Purpose:** Device factory for Wi-Fi and OLPC mesh links; selects Wi-Fi backend (`wpa_supplicant` vs `iwd`) per config.
- **Important symbols/config:** `create_device()` backend selection via `NM_CONFIG_KEYFILE_KEY_DEVICE_WIFI_BACKEND`; ignores unsupported interface modes; P2P device-added callbacks (`p2p_device_created`, `iwd_p2p_device_added`).
- **Dependencies:** platform link/mode/capability APIs, config layer, device classes (`nm-device-wifi`, `nm-device-iwd`, mesh/P2P classes), `nm-iwd-manager`.
- **Integration role:** Entry point (`nm_device_factory_create`) wiring kernel links to correct NM device object implementation.
- **Risks:** Misconfigured backend string yields no device; compile-time `WITH_IWD` gates availability.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-p2p-peer.c`
- **Purpose:** GObject/DBus model for Wi-Fi Direct peer objects, from either supplicant data or IWD D-Bus objects.
- **Important symbols/config:** `NMWifiP2PPeerPrivate`; constructors `nm_wifi_p2p_peer_new_from_properties()` / `..._from_iwd_object()`; update functions `nm_wifi_p2p_peer_update_from_properties()` / `..._from_iwd_object()`; compatibility check `nm_wifi_p2p_peer_check_compatible()`.
- **Dependencies:** supplicant peer structs, IWD interface constants, DBus object framework, WFD IE builder in `nm-wifi-utils.c`.
- **Integration role:** Shared peer abstraction consumed by Wi-Fi P2P device logic and exposed on D-Bus.
- **Risks:** IWD constructor notes `TODO` for flags population; compatibility checks are intentionally minimal (address + optional WFD presence).
- **Study notes:** `nm_wifi_p2p_peer_update_from_iwd_object()` maps IWD WFD properties into synthetic WFD IEs for NM-side consistency.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-p2p-peer.h`
- **Purpose:** Public/internal API for P2P peer object operations and peer-list utilities.
- **Important symbols/config:** property macros (`NM_WIFI_P2P_PEER_*`), constructors/update/check methods, list/lookup helpers.
- **Dependencies:** DBus object/types and NM connection.
- **Integration role:** Contract used by device code that manages peer discovery/selection/activation.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-utils.c`
- **Purpose:** Core Wi-Fi utility layer for connection completion/validation, NM<->IWD profile conversion, WFD IE parse/build, and misc helpers.
- **Important symbols/config:** validation pipeline in `nm_wifi_utils_complete_connection()` plus `verify_*` helpers; IWD conversion (`nm_wifi_connection_get_iwd_ssid_and_security`, `nm_wifi_utils_get_iwd_config_filename`, `nm_wifi_utils_connection_to_iwd_config`); EAP/PSK/IP conversion helpers; WFD helpers (`nm_wifi_utils_parse_wfd_ies`, `nm_wifi_utils_build_wfd_ies`, `nm_wifi_utils_wfd_info_eq`).
- **Dependencies:** NM setting classes (`wireless`, `wireless-security`, `8021x`, `ip-config`), GLib keyfile, IP/address helpers, NM core utility libs.
- **Integration role:** Shared policy engine used by AP logic and IWD manager mirroring paths; centralizes security semantics and IWD file rendering.
- **Risks:** Many 802.1x features intentionally unsupported for IWD conversion (cert/key schemes, subject match variants, etc.); conversion may fail on valid NM profiles that cannot be represented in IWD config format.
- **Study notes:** Key mapping points to memorize are key-mgmt -> `NMIwdNetworkSecurity`, and how ad-hoc/mesh/WPA-EAP/WPA-PSK branches enforce mutually exclusive constraints.

## `sources/base-system/networkmanager/src/core/devices/wifi/nm-wifi-utils.h`
- **Purpose:** Declarations for Wi-Fi utility APIs and IWD-related shared types.
- **Important symbols/config:** `NMIwdNetworkSecurity`, `NMIwdWfdInfo`, connection completion API, IWD config conversion APIs, WFD parse/build/equality APIs.
- **Dependencies:** NM connection/setting headers and DBus interface enums.
- **Integration role:** Shared header across AP, IWD manager, P2P peer, and device code paths.
- **Risks:** Type/API stability is important because multiple backend-specific modules depend on these helpers.

