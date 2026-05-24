# Research: sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ovs-interface.c

Source group: `group-004002-b63070b6ac2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ip-tunnel.c`
- **Purpose:** libnm client wrapper for IP tunnel devices; exposes tunnel runtime attributes via GObject properties backed by D-Bus.
- **Important symbols/config:** `NMDeviceIPTunnelPrivate` fields (`mode`, `parent`, endpoints, keys, TTL/TOS, PMTU, flow label, `fwmark`, flags); getters `nm_device_ip_tunnel_get_*`; `connection_compatible()` enforces `NM_SETTING_IP_TUNNEL_SETTING_NAME`; `get_setting_type()` returns `NM_TYPE_SETTING_IP_TUNNEL`; D-Bus meta iface `_nml_dbus_meta_iface_nm_device_iptunnel`.
- **Dependencies:** `nm-setting-ip-tunnel.h`, `nm-setting-connection.h`, `nm-object-private.h`, `nm-core-internal.h`, NM D-Bus meta-property macros.
- **Integration role:** bridges NetworkManager D-Bus `Device.IPTunnel` properties into stable libnm API and generic device matching flow.
- **Risks:** tunnel mode/flag semantics are numeric and easy to misinterpret at call sites; some properties are tunnel-type-specific (IPv6-only, VTI-only), so consumers must gate usage.
- **Study notes:** good reference for a “full” device implementation pattern: private struct + getters + property switch + compatibility checks + meta iface wiring + finalize cleanup.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ipvlan.c`
- **Purpose:** client-side model for IPVLAN devices (newer, since 1.52).
- **Important symbols/config:** private fields `parent`, `mode`, `private_flag`, `vepa`; getters for each; D-Bus mapping in `_nml_dbus_meta_iface_nm_device_ipvlan`.
- **Dependencies:** `nm-setting-ipvlan.h`, `nm-setting-connection.h`, `nm-object-private.h`.
- **Integration role:** read-only runtime exposure of IPVLAN attributes; no custom `connection_compatible()` override here.
- **Risks:** `mode` is raw internal string; compatibility validation against profile mode is not in this file, so higher layers must handle mismatch policy.
- **Study notes:** minimal-property device with object-link (`Parent`) mapping and string ownership/free pattern.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-loopback.c`
- **Purpose:** loopback device specialization with strict profile compatibility.
- **Important symbols/config:** `connection_compatible()` requires type `NM_SETTING_LOOPBACK_SETTING_NAME` and non-null interface name; `get_setting_type()` -> `NM_TYPE_SETTING_LOOPBACK`.
- **Dependencies:** `nm-setting-loopback.h`, `nm-setting-connection.h`, `nm-object-private.h`.
- **Integration role:** ensures loopback profiles are only considered for valid loopback devices.
- **Risks:** no extra properties; behavior relies almost entirely on base device state and compatibility checks.
- **Study notes:** example of “logic-only” subclass (no private fields/properties, only compatibility/setting type overrides).

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-macsec.c`
- **Purpose:** exposes MACsec operational/security parameters from NM D-Bus.
- **Important symbols/config:** fields for `sci`, `cipher_suite`, `icv_length`, `window`, `encoding_sa`, booleans (`encrypt`, `protect`, `include_sci`, `es`, `scb`, `replay_protect`), and `validation` string; corresponding getters and GObject properties.
- **Dependencies:** `nm-device-private.h`, `nm-object-private.h`, `nm-utils.h`.
- **Integration role:** provides libnm API surface for MACsec status/introspection; includes deprecated hw-address passthrough.
- **Risks:** security-sensitive fields are exposed as raw values/strings; callers must understand MACsec semantics and validation modes.
- **Study notes:** clear mapping of mixed numeric/boolean/string cryptographic settings; good place to trace D-Bus property type macros (`_INIT_T`, `_INIT_Y`, `_INIT_B`, etc.).

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-macvlan.c`
- **Purpose:** MACVLAN/MACVTAP runtime representation and profile compatibility checks.
- **Important symbols/config:** `mode`, `no_promisc`, `tap`, `parent`; `connection_compatible()` validates setting type `NM_SETTING_MACVLAN_SETTING_NAME` and `tap` mode match.
- **Dependencies:** `nm-setting-macvlan.h`, `nm-setting-connection.h`, `nm-setting-wired.h`, `nm-object-private.h`.
- **Integration role:** prevents applying MACVLAN profile with mismatched TAP-vs-VLAN behavior.
- **Risks:** compatibility check only compares `tap` (not full mode/no_promisc parity), so subtle config drift may pass this layer.
- **Study notes:** similar structure to IPVLAN but with explicit compatibility logic.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-modem.c`
- **Purpose:** modem device API for capabilities, operator/APN identity, and connection matching.
- **Important symbols/config:** capability bitfields (`modem_capabilities`, `current_capabilities`), string props (`device_id`, `operator_code`, `apn`); macros `MODEM_CAPS_3GPP`/`MODEM_CAPS_3GPP2`; `get_type_description()` returns `"gsm"`, `"cdma"`, or `"modem"`; `connection_compatible()` enforces GSM/CDMA setting-type and capability fit.
- **Dependencies:** `nm-setting-gsm.h`, `nm-setting-cdma.h`, `nm-setting-connection.h`, `nm-enum-types.h`, `nm-object-private.h`.
- **Integration role:** critical gate so activation only targets modems supporting required radio family now (not only after firmware reload).
- **Risks:** capability interpretation is central; incorrect backend flags could mis-route profile selection.
- **Study notes:** strong example of policy-heavy compatibility logic in libnm device subclasses.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-olpc-mesh.c`
- **Purpose:** OLPC mesh device wrapper with companion Wi-Fi reference and active channel.
- **Important symbols/config:** private `companion` object and `active_channel`; compatibility requires `NM_SETTING_OLPC_MESH_SETTING_NAME`; D-Bus `HwAddress` handled via notify callback.
- **Dependencies:** `nm-device-wifi.h`, `nm-setting-olpc-mesh.h`, `nm-setting-connection.h`, `nm-object-private.h`.
- **Integration role:** legacy mesh support; links mesh device to companion Wi-Fi device object.
- **Risks:** niche/legacy tech likely low test coverage; object-link correctness is key for consumers.
- **Study notes:** demonstrates object property with explicit target type (`nm_device_wifi_get_type`).

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ovs-bridge.c`
- **Purpose:** OVS bridge device model exposing attached ports (`slaves`, deprecated naming).
- **Important symbols/config:** `nm_device_ovs_bridge_get_slaves()` delegates to `nm_device_get_ports()`; compatibility requires `NM_SETTING_OVS_BRIDGE_SETTING_NAME` and interface name; `ports_param_spec` assigned for generic port handling.
- **Dependencies:** `nm-setting-ovs-bridge.h`, `nm-setting-ovs-port.h`, `nm-setting-connection.h`, `nm-core-internal.h`.
- **Integration role:** integrates OVS bridge into NM’s generic device/port topology API.
- **Risks:** deprecated “slaves” API can confuse clients if mixed with newer “ports” naming.
- **Study notes:** canonical pattern for list-of-child-devices via FCN property updater `_nm_device_notify_update_prop_ports`.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ovs-interface.c`
- **Purpose:** OVS interface device specialization with type/compatibility metadata only.
- **Important symbols/config:** `get_type_description()` -> `"ovs-interface"`; compatibility requires `NM_SETTING_OVS_INTERFACE_SETTING_NAME` + interface name; setting type `NM_TYPE_SETTING_OVS_INTERFACE`.
- **Dependencies:** `nm-setting-ovs-interface.h`, `nm-setting-ovs-port.h`, `nm-setting-connection.h`, `nm-object-private.h`.
- **Integration role:** lightweight classifier for OVS interface nodes.
- **Risks:** no custom properties means runtime state must be read from base device or related OVS objects.
- **Study notes:** “thin subclass” pattern focused on type identity and profile routing.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ovs-port.c`
- **Purpose:** OVS port representation exposing attached interfaces (deprecated `slaves` name).
- **Important symbols/config:** `nm_device_ovs_port_get_slaves()` -> `nm_device_get_ports()`; compatibility for `NM_SETTING_OVS_PORT_SETTING_NAME` and interface name; `ports_param_spec` set.
- **Dependencies:** `nm-setting-ovs-port.h` (included twice, harmless redundancy), `nm-setting-connection.h`, `nm-core-internal.h`.
- **Integration role:** middle layer in OVS hierarchy (bridge -> port -> interface).
- **Risks:** duplicate include hints minor maintenance debt; deprecated naming same confusion risk as OVS bridge.
- **Study notes:** near-mirror of OVS bridge implementation.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-ppp.c`
- **Purpose:** minimal PPP device type registration and D-Bus interface binding.
- **Important symbols/config:** no custom properties/getters/compatibility overrides; only type definition and `_nml_dbus_meta_iface_nm_device_ppp`.
- **Dependencies:** `nm-device.h`.
- **Integration role:** allows NM to instantiate PPP device objects in libnm type system.
- **Risks:** behavior entirely inherited; PPP-specific state may be inaccessible from this subclass.
- **Study notes:** baseline “empty” subclass example.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-private.h`
- **Purpose:** currently empty in provided snapshot.
- **Important symbols/config:** none.
- **Dependencies:** none visible.
- **Integration role:** likely placeholder/compat include target for private declarations in other build variants.
- **Risks:** accidental reliance on this header for declarations would silently fail until compile-time use.
- **Study notes:** verify whether generated or intentionally kept empty across branches/tags.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-team.c`
- **Purpose:** team device wrapper exposing carrier, attached ports, and JSON team config.
- **Important symbols/config:** private `carrier` + `config`; getters for carrier/slaves/config; compatibility requires `NM_SETTING_TEAM_SETTING_NAME`; setting type `NM_TYPE_SETTING_TEAM`.
- **Dependencies:** `nm-setting-team.h`, `nm-setting-connection.h`, `nm-core-internal.h`, `nm-object-private.h`.
- **Integration role:** integrates team driver state into libnm and generic ports model (`ports_param_spec`).
- **Risks:** compatibility has FIXME for deeper port checks; potential mismatch not rejected here.
- **Study notes:** config is raw JSON string; consumers should treat as opaque unless synced with teamd schema.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-tun.c`
- **Purpose:** TUN/TAP device runtime model with mode and ownership/flag introspection.
- **Important symbols/config:** private `mode`, `owner`, `group`, flags (`no_pi`, `vnet_hdr`, `multi_queue`); `tun_mode_from_string()` maps to `NMSettingTunMode`; compatibility requires tun setting type and mode parity.
- **Dependencies:** `nm-setting-tun.h`, `nm-setting-connection.h`, `nm-utils.h`, `nm-object-private.h`.
- **Integration role:** enforces that TUN profile mode matches kernel device mode (tun vs tap).
- **Risks:** comment for `get_multi_queue` return wording is inconsistent with function behavior; potential documentation confusion.
- **Study notes:** useful for checking signed int64 property ranges with `-1` sentinel for owner/group.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-veth.c`
- **Purpose:** veth device subclass (inherits Ethernet) exposing peer link.
- **Important symbols/config:** private object link `peer`; getter `nm_device_veth_get_peer`; setting type `NM_TYPE_SETTING_VETH`.
- **Dependencies:** `nm-device-ethernet.h`, `nm-setting-veth.h`, `nm-setting-connection.h`, `nm-object-private.h`.
- **Integration role:** enables container/namespace-style peer relationship introspection in libnm.
- **Risks:** no custom compatibility checks beyond base behavior; peer presence may be transient.
- **Study notes:** inheritance from `NMDeviceEthernet` (not plain `NMDevice`) is key for capability reuse.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-vlan.c`
- **Purpose:** VLAN device model with ID/parent/carrier and compatibility checks.
- **Important symbols/config:** private `vlan_id`, `parent`, `carrier`; compatibility requires VLAN setting type, matching VLAN ID, and optional wired MAC match.
- **Dependencies:** `nm-setting-vlan.h`, `nm-setting-wired.h`, `nm-setting-connection.h`, `nm-utils.h`, `nm-object-private.h`.
- **Integration role:** prevents applying VLAN profiles to wrong tagged interface or wrong MAC-targeted interface.
- **Risks:** if hardware address unavailable, MAC mismatch check cannot protect profile selection.
- **Study notes:** good exemplar of multi-setting compatibility (`vlan` + optional `wired`) inside one validator.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-vrf.c`
- **Purpose:** VRF device wrapper exposing routing table ID and validating profile table match.
- **Important symbols/config:** private `table`; getter `nm_device_vrf_get_table`; compatibility requires VRF type and same table value.
- **Dependencies:** `nm-setting-vrf.h`, `nm-setting-connection.h`, `nm-utils.h`, `nm-object-private.h`.
- **Integration role:** enforces stable association between VRF device and connection routing domain.
- **Risks:** strict table equality may reject profiles intended for dynamic table assignment patterns.
- **Study notes:** compact but policy-relevant validator.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-vxlan.c`
- **Purpose:** VXLAN device runtime model with extensive tunneling parameters.
- **Important symbols/config:** fields for `id`, `group`, `local`, `tos`, `ttl`, `limit`, `learning`, `ageing`, source/destination UDP ports, `proxy`, `rsc`, `l2miss`, `l3miss`, plus `parent`; compatibility checks type and VXLAN ID match; `carrier` intentionally stubbed to always `FALSE`.
- **Dependencies:** `nm-setting-vxlan.h`, `nm-setting-connection.h`, `nm-utils.h`, `nm-object-private.h`.
- **Integration role:** complete introspection surface for VXLAN operational tunables from NM D-Bus.
- **Risks:** carrier property is documented as unimplemented; callers relying on link detection may make wrong decisions.
- **Study notes:** broad property map useful for understanding NM D-Bus type macro coverage (`Q`, `Y`, `U`, `B`, `S`, `O`).

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-wifi-p2p.c`
- **Purpose:** Wi-Fi P2P device API with peer list and async find control.
- **Important symbols/config:** `peers` AO property, signals `peer-added`/`peer-removed`; lookup by object path; async D-Bus methods `StartFind`/`StopFind` with finish helpers; compatibility requires `NM_SETTING_WIFI_P2P_SETTING_NAME`; `get_setting_type()` returns `NM_TYPE_SETTING_WIRELESS`.
- **Dependencies:** `nm-wifi-p2p-peer.h`, `nm-setting-wifi-p2p.h`, `nm-dbus-helpers.h`, `nm-core-internal.h`, `nm-object-private.h`.
- **Integration role:** event-driven peer discovery API layered on NM client D-Bus call helpers.
- **Risks:** discovery is asynchronous and time-bounded; clients must handle racey peer add/remove events and stale paths.
- **Study notes:** strong reference for AO property change callbacks that emit queued signals through client event machinery.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-wifi.c`
- **Purpose:** primary Wi-Fi device implementation in libnm: AP list, active AP, scan operations, capabilities, and compatibility logic.
- **Important symbols/config:** properties `perm_hw_address`, `mode`, `bitrate`, `access_points`, `active_access_point`, `wireless_capabilities`, `last_scan`; scan APIs (sync deprecated, async preferred) using D-Bus `RequestScan`; capability constants `WPA_CAPS`/`RSN_CAPS`; `connection_compatible()` validates connection type, permanent MAC match, and WPA/RSN capability requirements.
- **Dependencies:** `nm-access-point.h`, wireless settings/security headers, `nm-dbus-helpers.h`, `nm-core-internal.h`, `linux/if_ether.h`.
- **Integration role:** central Wi-Fi client object that both exposes current radio/network view and gates profile suitability.
- **Risks:** compatibility logic depends on accurate reported capabilities and permanent MAC validity; bad driver/backend data can misclassify connections.
- **Study notes:** key file for understanding libnm async D-Bus invocation patterns and object-array signal propagation (`access-point-added/removed`).

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-wimax.c`
- **Purpose:** deprecated WiMAX stub maintained for ABI/API continuity.
- **Important symbols/config:** all getters and lifecycle/property handlers call `g_return_*_if_reached`; properties/signals still registered, marked deprecated.
- **Dependencies:** `nm-wimax-nsp.h`.
- **Integration role:** keeps symbol surface for old consumers while making runtime use effectively unsupported.
- **Risks:** any runtime path invoking this class hits “unreachable” guards; indicates hard non-support.
- **Study notes:** illustrates deprecation-by-stub strategy rather than full removal.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-wireguard.c`
- **Purpose:** WireGuard device state exposure (public key, listen port, fwmark).
- **Important symbols/config:** private `GBytes *public_key`, `listen_port`, `fwmark`; read-only getters/properties; finalize unrefs `public_key`; D-Bus properties map `PublicKey` (`ay`), `ListenPort`, `FwMark`.
- **Dependencies:** `nm-object-private.h`.
- **Integration role:** lightweight runtime introspection for WireGuard interface parameters.
- **Risks:** public key is binary bytes, so caller formatting/ownership handling must be careful.
- **Study notes:** concise example of boxed binary property (`G_TYPE_BYTES`) in libnm device classes.

## `sources/base-system/networkmanager/src/libnm-client-impl/nm-device-wpan.c`
- **Purpose:** WPAN device subclass with connection-type gating.
- **Important symbols/config:** `connection_compatible()` enforces `NM_SETTING_WPAN_SETTING_NAME`; `get_setting_type()` returns `NM_TYPE_SETTING_WPAN`; D-Bus iface includes `HwAddress` update function callback.
- **Dependencies:** `nm-setting-wpan.h`, `nm-setting-connection.h`, `nm-object-private.h`.
- **Integration role:** activates correct profile/device matching for low-power WPAN interfaces.
- **Risks:** minimal class surface; WPAN-specific runtime details are not represented beyond base device properties.
- **Study notes:** another thin subclass centered on compatibility and D-Bus interface declaration.

