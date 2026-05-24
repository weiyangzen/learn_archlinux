# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wifi-p2p.c

Source group: `group-004022-2a3d28ed4b07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-vlan.c`
- **Purpose:** Implements `NMSettingVlan` (`NMSetting` subclass) for VLAN profile fields: parent link/controller, VLAN ID, flags, protocol, and ingress/egress QoS priority maps.
- **Important symbols/config:** `NMSettingVlanPrivate`; `nm_setting_vlan_add_priority[_str]`, `get/remove/clear`; `_nm_setting_vlan_set_priorities` (expects pre-sorted unique `from` values); `verify()` enforces `id` in `0..4094`, `flags ⊆ NM_VLAN_FLAGS_ALL`, protocol in `{802.1Q, 802.1ad}`, and parent constraints.
- **Dependencies:** GLib (`GObject`, `GSList`), `nm_utils_vlan_priority_map_parse_str`, interface-name/UUID validators, `NMSettingConnection` + `NMSettingWired` cross-checks.
- **Integration role:** Defines property metadata + D-Bus override behavior; includes ifcfg-rh mapping docs; emits `_notify` on map mutations; normalizes old D-Bus behavior for `flags` default.
- **Risks:** Silent dropping of invalid map entries in `priority_strv_to_maplist`; mixed legacy default handling for `flags` (`missing_from_dbus` forces `0`); internal sorted/unique invariants are assumed by multiple paths.
- **Study notes:** Track distinction between external add/remove API (sorted insert, duplicate replace) vs internal bulk setter (`_nm_setting_vlan_set_priorities`) preconditions.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-vpn.c`
- **Purpose:** Implements `NMSettingVpn` using plugin-defined string dictionaries (`data`, `secrets`) instead of fixed per-plugin properties.
- **Important symbols/config:** `_ensure_strdict`; CRUD/iteration APIs for data+secrets; secret update pipeline (`update_one_secret`, `update_secret_string/dict`); secret hint tags (`NM_SECRET_TAG_DYNAMIC_CHALLENGE*`) map to implied flags; `aggregate()` supports “any secrets/system-secrets” queries.
- **Dependencies:** GLib hash tables/variants, `nm-secret-utils` (secure free), `nm_setting_get/set_secret_flags`, connection serialization flag logic.
- **Integration role:** Core secret transport point for VPN plugins over D-Bus (`a{ss}`), comparison rules (`compare_fcn_secrets`), filtering in `for_each_secret`, and profile verification (`service-type` required, no non-default `connection.multi-connect`).
- **Risks:** Invalid `*-flags` values are tolerated by falling back to `NM_SETTING_SECRET_FLAG_NONE` (may mask config mistakes); `set_property` silently ignores invalid key/value entries; legacy compatibility path accepts string-typed secret updates that are “not correct” but preserved.
- **Study notes:** Important to understand secret inclusion is controlled by serialize flags and per-secret flags, not just presence in `secrets` dict.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-vrf.c`
- **Purpose:** Minimal `NMSettingVrf` for VRF routing table configuration.
- **Important symbols/config:** Single property `table`; `verify()` requires interface-name presence (via `_nm_connection_verify_required_interface_name`) and `table != 0`.
- **Dependencies:** `nm-connection-private`, `nm-setting-connection`, NM property-definition helpers.
- **Integration role:** Adds VRF setting type metadata (`NM_META_SETTING_TYPE_VRF`) and validation hooks.
- **Risks:** Very little local logic; primary risk is relying on external interface-name validation path.
- **Study notes:** Good reference for the simplest modern `NMSetting` implementation pattern.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-vxlan.c`
- **Purpose:** Implements `NMSettingVxlan` for VXLAN tunnel parameters (VNI, endpoints, ports, QoS-ish transport knobs, learning/proxy flags).
- **Important symbols/config:** `DST_PORT_DEFAULT=8472`; properties for `parent`, `id (0..2^24-1)`, `local/remote`, source/destination UDP ports, `ageing`, `limit`, `tos/ttl`, `learning/proxy/rsc/l2_miss/l3_miss`.
- **Dependencies:** `nm_inet_parse_bin` for IP validation/family matching, interface-name/UUID validation helpers, GLib property framework.
- **Integration role:** Exposes VXLAN kernel/device parameters through NM profile model with defaults (`ageing=300`, `learning=TRUE`, destination port default).
- **Risks:** `verify()` checks local/remote validity and source port range relation, but leaves many semantic constraints to lower layers; parent may be UUID or ifname, so resolution failures can occur downstream.
- **Study notes:** Address-family propagation in `verify()` effectively enforces local/remote family consistency when both are present.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wifi-p2p.c`
- **Purpose:** Implements Wi‑Fi P2P (Wi‑Fi Direct) setting: peer device selection + WPS method + optional WFD IEs blob.
- **Important symbols/config:** `peer` (required MAC), `wps_method` (validated by `_nm_utils_wps_method_validate`), `wfd_ies` (`GBytes`).
- **Dependencies:** Ethernet MAC constants (`ETH_ALEN`), `nm_utils_hwaddr_valid`, private WPS validator utility, NM property helpers.
- **Integration role:** Provides NM metadata for P2P connection profiles; mainly validation + serialization plumbing.
- **Risks:** `peer` is mandatory and strict; malformed WFD IEs are not deeply validated here (treated as opaque bytes).
- **Study notes:** `wps_method` is marked fuzzy-ignore, so compare/merge behavior may intentionally downplay it.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wimax.c`
- **Purpose:** Legacy `NMSettingWimax` retained for backward compatibility, despite WiMAX no longer being activatable.
- **Important symbols/config:** `network_name` required and non-empty; optional `mac_address` validated as `ETH_ALEN`.
- **Dependencies:** MAC validation utilities, standard NM setting/property machinery.
- **Integration role:** Keeps old API/schema loadable; properties explicitly marked deprecated.
- **Risks:** Operationally dead-path for activation, but still participates in profile validation and parsing, so stale configs can still fail on strict checks.
- **Study notes:** Useful example of “kept for compatibility but deprecated” setting lifecycle.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wired.c`
- **Purpose:** Large core Ethernet setting implementation covering link config, MAC matching/spoofing, denylist, s390-specific data, WoL, and promiscuous mode control.
- **Important symbols/config:** `NMSettingWiredPrivate`; s390 option table (`valid_s390_opts`, sorted `NMUtilsNamedValue` array); denylist APIs (`mac-address-denylist`) with deprecated alias (`mac-address-blacklist`); cloned/assigned MAC D-Bus duality; WoL flags/password validation; `verify()` with many cross-field constraints.
- **Dependencies:** `nm-utils`/`nm-utils-private` helpers (HWADDR parse/match, mask parse, named-value sorting/search), GLib arrays/hash/strv, NM D-Bus property override framework.
- **Integration role:** Primary Ethernet profile schema in libnm-core; bridges keyfile/ifcfg-rh/dbus naming differences; enforces compatibility behaviors (deprecated aliases, legacy D-Bus fields).
- **Risks:** Compatibility complexity: denylist intentionally not serialized by manager in some contexts, dual property alias notifications, and deprecated/modern D-Bus fields for cloned MAC can diverge in old clients; `speed`/`duplex` mismatch returns `NM_SETTING_VERIFY_NORMALIZABLE` (not hard fail), so normalization behavior matters.
- **Study notes:** Pay attention to aliasing mechanics (`BLACKLIST` vs `DENYLIST`) and s390 options handling (sorted insertion, duplicate pruning, later binary-search assumptions).

