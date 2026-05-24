# Research: sources/base-system/networkmanager/src/libnm-client-public/nm-device-ovs-interface.h

Source group: `group-004007-8cb4b6183efa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-client-public/NetworkManager.h`
- Purpose: Umbrella public header for `libnm` client-side API; central include point enforced by subheaders.
- Important symbols/configuration: `__NETWORKMANAGER_H_INSIDE__` guard macro; bulk includes for settings/devices/client/VPN/object APIs; optional extra kernel/network headers gated by `NM_NO_INCLUDE_EXTRA_HEADERS`.
- Dependencies: GLib/GIO plus many `libnm` public headers (`nm-connection`, `nm-client`, device/setting families, enum/error/version headers).
- Integration role: Defines the stable consumption surface for external applications and for libnm components that are allowed to use client-public API.
- Risks: Very broad transitive include graph can increase compile time and macro/type collisions; optional Linux headers can leak platform-specific symbols into consumers.
- Study notes: Track which subheaders are truly required per consumer; evaluate use of `NM_NO_INCLUDE_EXTRA_HEADERS` for cleaner builds.

## `sources/base-system/networkmanager/src/libnm-client-public/README.md`
- Purpose: Defines scope and layering of `libnm-client-public`.
- Important symbols/configuration: Splits public API into connection handling (`NMConnection`, from core impl) and D-Bus cache client (`NMClient`, from client impl).
- Dependencies: Conceptual dependency on `libnm-core-impl` and `libnm-client-impl`.
- Integration role: Clarifies that these headers are for libnm users and libnm itself, not daemon or core implementation internals.
- Risks: Misreading boundaries can cause wrong include usage across internal modules.
- Study notes: Use as architecture reference when mapping header ownership and API layering.

## `sources/base-system/networkmanager/src/libnm-client-public/meson.build`
- Purpose: Build/install definitions for client-public headers and enum type generation.
- Important symbols/configuration: `libnm_client_headers`; `gnome.mkenums` for `nm-enum-types`; `install_headers(...)`; `declare_dependency(...)`.
- Dependencies: Meson, `gnome.mkenums`, `glib_dep`, `libnm_core_public_dep`.
- Integration role: Publishes installed headers and generated enum type headers, and exports include/dependency bundle for downstream linking.
- Risks: Header list drift can break installed API completeness; enum generation depends on accurate source list.
- Study notes: Compare this list against actual header set during API additions/removals.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-access-point.h`
- Purpose: Public GObject API for Wi-Fi access point objects.
- Important symbols/configuration: Property keys (`flags`, `ssid`, `bssid`, `strength`, `last-seen`, `bandwidth`); getters and connection filtering/validation helpers.
- Dependencies: `nm-object.h`, enum types (`NM80211ApFlags`, `NM80211Mode`), `NMConnection`.
- Integration role: Consumed via `NMDeviceWifi` to inspect scan/candidate AP metadata.
- Risks: Deprecated alias `HW_ADDRESS`; `ssid` as `GBytes` and not plain string can be mishandled.
- Study notes: Verify ownership/constness expectations of returned arrays/bytes in implementation docs.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-active-connection.h`
- Purpose: API for active runtime connection state snapshots.
- Important symbols/configuration: Properties for connection identity/type/devices/state/IP configs/default routing; controller/master transition APIs.
- Dependencies: `nm-object.h`, `NMRemoteConnection`, `NMIPConfig`, `NMDhcpConfig`, `NMDevice`.
- Integration role: Core object returned by `NMClient` activation/deactivation flows.
- Risks: Deprecated inclusive-language rename (`master` -> `controller`) may cause mixed usage.
- Study notes: Track state/state-reason/state-flags handling for robust activation state machines.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-autoptr.h`
- Purpose: Defines GLib `g_autoptr()` cleanup funcs for libnm object types.
- Important symbols/configuration: Large set of `G_DEFINE_AUTOPTR_CLEANUP_FUNC(..., g_object_unref)` declarations under `#ifdef G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- Dependencies: `<glib.h>` and `<NetworkManager.h>`.
- Integration role: Convenience/RAII-like memory management for C callers.
- Risks: Requires compiler/GLib support; includes `NetworkManager.h` directly, so include-order and transitive load are heavy.
- Study notes: Check whether all newly introduced public GObject types are mirrored here.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-checkpoint.h`
- Purpose: API for checkpoint metadata objects used in rollback workflows.
- Important symbols/configuration: Properties `devices`, `created`, `rollback-timeout`; getters since 1.12.
- Dependencies: `nm-object.h`, `NMDevice` pointers via arrays.
- Integration role: Read-side companion to `NMClient` checkpoint create/destroy/rollback operations.
- Risks: Time fields (`gint64`) and timeout semantics require clear unit handling.
- Study notes: Pair with `nm_client_checkpoint_*` calls to understand lifecycle.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-client.h`
- Purpose: Main high-level client API for NetworkManager D-Bus cache/control operations.
- Important symbols/configuration: `NMClientInstanceFlags`, large property/signal-name macro set, error domain `NM_CLIENT_ERROR`, extensive sync/async methods for device/connection/checkpoint/reload/dbus calls.
- Dependencies: GIO async primitives, most libnm object types (`NMDevice`, `NMRemoteConnection`, `NMActiveConnection`, etc.), enums/flags from core headers.
- Integration role: Central orchestration object applications use to query state and perform network operations.
- Risks: Many sync methods are deprecated; mixed sync/async usage can deadlock UI/main context; permissions auto-fetch flag affects auth freshness.
- Study notes: Prioritize async APIs and inspect `main context` ownership rules (`nm_client_get_main_context`).

## `sources/base-system/networkmanager/src/libnm-client-public/nm-conn-utils.h`
- Purpose: Utility header currently exposing WireGuard import helper.
- Important symbols/configuration: `nm_conn_wireguard_import(const char *filename, GError **error)`.
- Dependencies: `nm-object.h` for `NMConnection` type visibility.
- Integration role: Entry-point for converting wg config files into `NMConnection`.
- Risks: Header guard name (`__NM_WIREGUARD_IMPORT_H__`) does not match filename pattern; could confuse greps/tools.
- Study notes: Check parser behavior and limitations in implementation for non-standard wg files.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-6lowpan.h`
- Purpose: Specialized device API for 6LoWPAN interfaces.
- Important symbols/configuration: Properties `parent`, `hw-address`; getter for parent device.
- Dependencies: `nm-device.h`.
- Integration role: Type-safe downcast for `NMDeviceType` 6LoWPAN with extra topology data.
- Risks: `hw-address` property exists but no direct getter here (rely on base API).
- Study notes: Confirm parent relation updates during device renames/recreation events.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-adsl.h`
- Purpose: ADSL device-specific API.
- Important symbols/configuration: Property `carrier`; getter `nm_device_adsl_get_carrier`.
- Dependencies: `nm-device.h`.
- Integration role: Minimal specialization above `NMDevice` for link status.
- Risks: Very narrow API surface; consumers may assume richer DSL stats that are not exposed.
- Study notes: Check whether newer modem APIs supersede practical use.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-bond.h`
- Purpose: Bond device-specific API.
- Important symbols/configuration: Properties `hw-address`, `carrier`, `slaves`; deprecated getters for hw/slaves.
- Dependencies: `nm-device.h`, `GPtrArray`.
- Integration role: Legacy bond-specific access; now generally replaced by base `nm_device_get_hw_address` and `nm_device_get_ports`.
- Risks: Deprecated API use can lock callers to old semantics/naming.
- Study notes: Migrate callers to `ports` to align with inclusive/general model.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-bridge.h`
- Purpose: Linux bridge device API.
- Important symbols/configuration: Same pattern as bond: `hw-address`, `carrier`, `slaves`; deprecated hw/slaves getters.
- Dependencies: `nm-device.h`.
- Integration role: Bridge-specific status access layered atop `NMDevice`.
- Risks: Deprecated `slaves` terminology/API.
- Study notes: Validate behavioral differences between bridge ports and generic `nm_device_get_ports`.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-bt.h`
- Purpose: Bluetooth network device API.
- Important symbols/configuration: Properties `hw-address`, `name`, `bt-capabilities`; getters for name/capabilities.
- Dependencies: `nm-device.h`, `NMBluetoothCapabilities`.
- Integration role: Exposes BT PAN/DUN capability metadata for client UIs and policy logic.
- Risks: Deprecated direct hw-address getter.
- Study notes: Confirm capability flag mapping to supported connection types.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-dummy.h`
- Purpose: Dummy interface device type.
- Important symbols/configuration: Property `hw-address`; deprecated getter.
- Dependencies: `nm-device.h`.
- Integration role: Represents software dummy links managed by NM.
- Risks: Minimal API may tempt direct netlink use outside NM for extra data.
- Study notes: Use base device API for most state.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ethernet.h`
- Purpose: Ethernet device-specific API.
- Important symbols/configuration: Properties for current/permanent MAC, speed, carrier, `s390-subchannels`; corresponding getters.
- Dependencies: `nm-device.h`.
- Integration role: Richer L2 status for wired network tooling.
- Risks: Deprecated hw getter; speed semantics (unknown/0) require caller checks.
- Study notes: Clarify units of speed and platform-specific `s390` handling.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-generic.h`
- Purpose: Generic fallback device type API.
- Important symbols/configuration: Properties `hw-address`, `type-description`; only hw getter exposed (deprecated).
- Dependencies: `nm-device.h`.
- Integration role: Catch-all for unsupported/opaque link types.
- Risks: Sparse typing information; feature detection must rely on base properties.
- Study notes: Prefer `nm_device_get_type_description()` from base type.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-geneve.h`
- Purpose: GENEVE tunnel device API.
- Important symbols/configuration: ID/remote/TOS/TTL/dst-port/DF properties and getters; all marked `NM_AVAILABLE_IN_1_58`.
- Dependencies: `nm-device.h`.
- Integration role: Newer encapsulation tunnel introspection.
- Risks: Strict version gating; older libnm consumers must guard symbol use.
- Study notes: Compare with IP tunnel/VXLAN fields for shared abstraction potential.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-hsr.h`
- Purpose: HSR/PRP redundant network device API.
- Important symbols/configuration: Port1/Port2/supervision address/multicast-spec/prp getters and properties (`Since: 1.46`).
- Dependencies: `nm-device.h`.
- Integration role: Industrial network redundancy topology exposure.
- Risks: Macro typo likely present: `NMDeviceHsClass` in `NM_DEVICE_HSR_CLASS` cast macro appears inconsistent with `NMDeviceHsrClass`.
- Study notes: Verify whether this is mirrored in upstream/fixed elsewhere; could break compile/use of class-cast macro.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-infiniband.h`
- Purpose: Infiniband device API.
- Important symbols/configuration: Properties `hw-address`, `carrier`; deprecated hw getter and carrier getter.
- Dependencies: `nm-device.h`.
- Integration role: Legacy transport-specific accessor for IB links.
- Risks: Deprecated direct hw accessor; limited visibility into IB-specific attributes.
- Study notes: Evaluate if higher-level IP config suffices for current tooling.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ip-tunnel.h`
- Purpose: Generic IP tunnel device API (GRE/IPIP/SIT/etc modes).
- Important symbols/configuration: Extensive tunnel properties including mode/local/remote/keys/flow-label/fwmark/flags; typed getters.
- Dependencies: `nm-device.h`, `nm-setting-ip-tunnel.h` for `NMIPTunnelMode/Flags`.
- Integration role: Runtime state mirror for settings-based tunnel profiles.
- Risks: Multiple numeric/string fields with mode-dependent validity; callers must not assume all fields are meaningful for all tunnel modes.
- Study notes: Map fields against corresponding setting keys for config/state diffing.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ipvlan.h`
- Purpose: IPVLAN device API.
- Important symbols/configuration: Properties `parent`, `mode`, `private`, `vepa`; getters since 1.52.
- Dependencies: `nm-device.h`.
- Integration role: Container/virtual networking introspection for IPVLAN links.
- Risks: `mode` returned as string, not enum, so callers need string-safe comparisons.
- Study notes: Check allowed mode strings in setting docs.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-loopback.h`
- Purpose: Loopback device type marker API.
- Important symbols/configuration: Type macros and `get_type` only.
- Dependencies: `nm-device.h`.
- Integration role: Distinct GType for loopback links in device lists.
- Risks: No extra methods; all state comes from base `NMDevice`.
- Study notes: Useful mostly for type checks/filtering.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-macsec.h`
- Purpose: MACsec device security parameter API.
- Important symbols/configuration: Parent/mac/sci/icv/cipher/window/validation and booleans for encrypt/protect/replay/etc.
- Dependencies: `nm-device.h`.
- Integration role: Exposes active MACsec link parameters for audit/UI.
- Risks: Validation value returned as string; policy code must handle unknown future values.
- Study notes: Correlate with `NMSettingMacsec` for configured vs active state.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-macvlan.h`
- Purpose: MACVLAN/MACVTAP device API.
- Important symbols/configuration: Parent/mode/no-promisc/tap/hw-address properties and getters.
- Dependencies: `nm-device.h`.
- Integration role: Virtual L2 endpoint introspection.
- Risks: Deprecated hw getter; mode string semantics must be validated externally.
- Study notes: Understand interaction between `tap` and mode when constructing UI summaries.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-modem.h`
- Purpose: Modem device capabilities/identity API.
- Important symbols/configuration: Modem/current capabilities, device-id, operator-code, APN getters.
- Dependencies: `nm-device.h`, modem capability enums.
- Integration role: Runtime cellular metadata provider for WWAN management tools.
- Risks: Operator/APN availability depends on modem state and may be null/empty.
- Study notes: Cross-check with ModemManager integration if deeper radio data is required.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-olpc-mesh.h`
- Purpose: OLPC mesh device API.
- Important symbols/configuration: `companion` wifi device, active channel, deprecated hw getter.
- Dependencies: `nm-device.h`, `NMDeviceWifi`.
- Integration role: Legacy mesh networking support.
- Risks: Niche/legacy technology; likely low test surface.
- Study notes: Treat as legacy path; verify if still active in current deployments.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ovs-bridge.h`
- Purpose: Open vSwitch bridge device API.
- Important symbols/configuration: Property `slaves`; deprecated getter for slave list.
- Dependencies: `nm-device.h`.
- Integration role: OVS topology exposure at bridge layer.
- Risks: Deprecated `slaves` API; should move to generic `ports`.
- Study notes: Align with OVS interface/port object model.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ovs-interface.h`
- Purpose: OVS interface device type marker.
- Important symbols/configuration: Type macros and `get_type` only.
- Dependencies: `nm-device.h`.
- Integration role: Distinguishes OVS interface endpoints in device inventory.
- Risks: No dedicated getters; callers must use base properties.
- Study notes: Pair with connection settings (`ovs-interface`) for details.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ovs-port.h`
- Purpose: OVS port device API.
- Important symbols/configuration: Property `slaves`; deprecated getter.
- Dependencies: `nm-device.h`.
- Integration role: Middle layer between OVS bridge and member interfaces.
- Risks: Deprecated terminology/API and possible ambiguity vs bridge ports.
- Study notes: Prefer `nm_device_get_ports` where available.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-ppp.h`
- Purpose: PPP device type marker API.
- Important symbols/configuration: Type macros + `get_type`.
- Dependencies: GLib type system (no direct include of `nm-device.h` here).
- Integration role: Identifies PPP devices in object model.
- Risks: Sparse API; header relies on broader include context from umbrella header.
- Study notes: Inspect implementation for any PPP-specific properties exposed via base object.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-team.h`
- Purpose: Teaming device API.
- Important symbols/configuration: `hw-address`, `carrier`, `slaves`, `config`; deprecated hw/slaves getters; `config` since 1.4.
- Dependencies: `nm-device.h`.
- Integration role: Team link status and JSON/teamd config retrieval.
- Risks: Deprecated member APIs; config blob format expectations may vary.
- Study notes: Validate config string schema against teamd versions.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-tun.h`
- Purpose: TUN/TAP-style virtual tunnel device API.
- Important symbols/configuration: owner/group/mode/no-pi/vnet-hdr/multi-queue properties and getters; deprecated hw getter.
- Dependencies: `nm-device.h`.
- Integration role: Exposes kernel tun interface runtime flags useful for VPN/container tooling.
- Risks: Owner/group as `gint64` may require careful formatting/casting.
- Study notes: Confirm mode string values and how they map to setting options.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-veth.h`
- Purpose: VETH device API.
- Important symbols/configuration: Property `peer`; getter returns peer `NMDevice` (since 1.42).
- Dependencies: `nm-device.h`.
- Integration role: Container namespace topology linking.
- Risks: Peer may disappear/recreate asynchronously; stale object handling needed.
- Study notes: Track peer identity via path/interface rather than pointer equality only.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-vlan.h`
- Purpose: VLAN device API.
- Important symbols/configuration: parent/vlan-id/carrier/hw-address properties and getters.
- Dependencies: `nm-device.h`.
- Integration role: L2 tagged subinterface introspection.
- Risks: Deprecated hw getter; parent may be null during transitions.
- Study notes: Use with `NMSettingVlan` for configuration validation.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-vrf.h`
- Purpose: VRF device API.
- Important symbols/configuration: Property `table`; getter `nm_device_vrf_get_table` (since 1.24).
- Dependencies: `nm-device.h`.
- Integration role: Routing-table namespace mapping in device model.
- Risks: Only table ID exposed; no richer VRF policy metadata.
- Study notes: Combine with route/IP config APIs for full VRF analysis.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-vxlan.h`
- Purpose: VXLAN device API.
- Important symbols/configuration: Large property set (id/group/local/ports/learning/ageing/tos/ttl/proxy/rsc/l2miss/l3miss); typed getters.
- Dependencies: `nm-device.h`.
- Integration role: Overlay tunnel runtime state inspection.
- Risks: Mode-dependent field interpretation; deprecated hw getter remains.
- Study notes: Compare with GENEVE/IP tunnel APIs for shared client abstractions.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-wifi-p2p.h`
- Purpose: Wi-Fi P2P device API including discovery operations.
- Important symbols/configuration: Properties `hw-address`, `peers`, `wfdies`; peer lookup; async start/stop find methods.
- Dependencies: `nm-device.h`, `NMWifiP2PPeer`, GIO async types.
- Integration role: P2P discovery/control surface for applications.
- Risks: Discovery APIs are async and stateful; callers must serialize start/stop and handle cancellation.
- Study notes: Inspect expected `options` `GVariant` schema for `start_find`.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-wifi.h`
- Purpose: Core Wi-Fi device API.
- Important symbols/configuration: mode/bitrate/capabilities/AP lists/last scan properties; scan request sync+async APIs.
- Dependencies: `nm-device.h`, `NMAccessPoint`.
- Integration role: Primary Wi-Fi runtime object used by network UIs and automation.
- Risks: Sync scan methods deprecated; frequent scan requests can conflict with regulatory/driver limits.
- Study notes: Prefer async scan path and track `last-scan` for throttling.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-wimax.h`
- Purpose: WiMAX device API (legacy/deprecated).
- Important symbols/configuration: All methods marked deprecated; properties include active NSP and signal metrics.
- Dependencies: `nm-device.h`, `NMWimaxNsp`.
- Integration role: Backward compatibility for removed WiMAX support.
- Risks: Explicitly unsupported since NM 1.2.0; functionality likely stubbed or absent in modern systems.
- Study notes: Treat as compatibility-only surface.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-wireguard.h`
- Purpose: WireGuard device runtime API.
- Important symbols/configuration: Public key (`GBytes`), listen port, fwmark properties/getters.
- Dependencies: `nm-device.h`.
- Integration role: Read-side interface for WG operational parameters.
- Risks: Key material returned as bytes requires careful handling/log redaction.
- Study notes: Pair with `nm_conn_wireguard_import` and `NMSettingWireGuard` for full workflow.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device-wpan.h`
- Purpose: WPAN device type declaration.
- Important symbols/configuration: Type macros and `get_type`; property macro for `hw-address`.
- Dependencies: `nm-device.h`.
- Integration role: Type identification for 802.15.4-like devices.
- Risks: No specific getters despite property macro; callers rely on base APIs.
- Study notes: Check corresponding setting/device impl for richer WPAN attributes.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-device.h`
- Purpose: Base device abstraction for all network interfaces.
- Important symbols/configuration: Extensive property macros; getters for identity/state/IP/DHCP/capabilities/ports/LLDP; management/autoconnect/reapply/disconnect/delete APIs; LLDP neighbor helper API.
- Dependencies: `nm-object.h`, related object types (`NMIPConfig`, `NMDhcpConfig`, `NMActiveConnection`, `NMConnection`), enums/flags.
- Integration role: Core polymorphic interface underlying all device subclasses.
- Risks: Significant deprecated sync methods; async conversion incomplete in older callers; LLDP attributes are variant-typed and easy to misuse.
- Study notes: Build a mapping of deprecated-to-modern methods (`set_managed_async`, `get_ports`, etc.) before refactors.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-dhcp-config.h`
- Purpose: DHCP lease/options object API.
- Important symbols/configuration: `family` and `options` properties; getters for option map and single option lookup.
- Dependencies: `nm-object.h`, `GHashTable`.
- Integration role: Accessor for DHCP-derived runtime config attached to devices/active connections.
- Risks: Option value typing is string-based; callers must parse per-option semantics.
- Study notes: Confirm ownership/lifetime of returned `GHashTable` in implementation docs.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-enum-types.c.template`
- Purpose: `glib-mkenums` C template generating `GType` registration functions for enums/flags.
- Important symbols/configuration: `g_once_init_enter/leave` pattern; `g_@type@_register_static`; includes `NetworkManager.h` plus legacy headers.
- Dependencies: Generated from header scan; relies on `nm-version-macros.h`.
- Integration role: Provides runtime type metadata used by GObject introspection/property systems.
- Risks: Template include list pulls legacy headers, so symbol availability/deprecation can affect generation.
- Study notes: Verify thread-safe init pattern and naming consistency of generated types.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-enum-types.h.template`
- Purpose: Header template for generated enum `GType` declarations/macros.
- Important symbols/configuration: `@enum_name@_get_type()` and `@ENUMPREFIX@_TYPE_@ENUMSHORT@` macro pattern.
- Dependencies: `nm-core-enum-types.h`, `glib-object.h`.
- Integration role: Compile-time bridge from plain enums to runtime `GType`.
- Risks: Contains a standalone `#` line in provided snippet, which looks suspicious and may rely on preprocessor-tolerant generation context.
- Study notes: Inspect generated output to confirm this template line is harmless or cleaned.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-ethtool-utils.h`
- Purpose: Canonical string constants for ethtool option names used in NM settings/APIs.
- Important symbols/configuration: Large macro set across features/coalesce/ring/pause/channels/FEC/EEE option namespaces.
- Dependencies: None beyond GLib declaration guards.
- Integration role: Prevents string literal drift when setting/querying ethtool-related configuration.
- Risks: Pure string API lacks compile-time validation of option applicability per NIC/driver.
- Study notes: Map these names to `NMSettingEthtool` keys and supported kernel ethtool knobs.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-ip-config.h`
- Purpose: IP config object API for applied L3 state.
- Important symbols/configuration: Properties gateway/addresses/routes/dns/domains/searches/wins/clat; family getter and list getters.
- Dependencies: `nm-object.h`, list/variant support types.
- Integration role: Runtime IP data source for both devices and active connections.
- Risks: Returned arrays/string vectors require careful lifetime handling; dual-stack handling via `family` essential.
- Study notes: `clat` accessors (`since 1.58`) indicate 464XLAT support; check downstream consumer awareness.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-object.h`
- Purpose: Root base object type for libnm D-Bus mirrored objects.
- Important symbols/configuration: Properties `path` and `client`; getters for object path and owning `NMClient`.
- Dependencies: GObject and forward declaration of `NMClient`.
- Integration role: Common ancestry enabling generic object-path based lookups and client backreference.
- Risks: Client backreference available only since 1.24; version guards needed for portable code.
- Study notes: Important for generic utility code operating across mixed NM object subclasses.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-remote-connection.h`
- Purpose: Remote persistent connection profile object API.
- Important symbols/configuration: Properties for unsaved/flags/filename/version/visible; update/save/delete/get_secrets APIs (mostly async variants).
- Dependencies: `nm-object.h`, `GVariant`, connection flags enums.
- Integration role: Editable server-side profile representation obtained from `NMClient`.
- Risks: Deprecated sync methods still present; secrets retrieval can expose sensitive material if mishandled.
- Study notes: Prefer `update2` and async flows; inspect flag semantics (`NMSettingsConnectionFlags`).

## `sources/base-system/networkmanager/src/libnm-client-public/nm-secret-agent-old.h`
- Purpose: Legacy secret-agent plugin API (old interface).
- Important symbols/configuration: GObject class virtuals for get/cancel/save/delete secrets; registration/enabling APIs; detailed callback contracts and pre/post-1.24 cancellation behavior notes.
- Dependencies: GIO/GObject, `NMConnection`, secret flags/enums.
- Integration role: Backward-compatible secret provider mechanism for older integrations.
- Risks: Legacy API complexity and cancellation contract differences can cause callback misuse/leaks/races.
- Study notes: For new code prefer current secret agent APIs; keep this for compatibility only.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-vpn-connection.h`
- Purpose: Active VPN connection subtype API.
- Important symbols/configuration: VPN state and banner properties/getters.
- Dependencies: `nm-active-connection.h`, `nm-vpn-dbus-interface.h`.
- Integration role: Adds VPN-specific runtime state on top of active connection base.
- Risks: Limited surface; plugin-specific details still require separate channels.
- Study notes: Use alongside `NMActiveConnection` state reason for better diagnostics.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-vpn-editor.h`
- Purpose: Interface contract for VPN editor UI plugins.
- Important symbols/configuration: `NMVpnEditorInterface` with `get_widget`, `update_connection`, `changed` signal method.
- Dependencies: GLib/GObject and `nm-vpn-editor-plugin.h` (plus GTK object via generic `GObject*` return).
- Integration role: Lets plugin UIs edit `NMConnection` data in a host application.
- Risks: Widget typed as `GObject*` for ABI reasons; consumers must know expected toolkit conventions.
- Study notes: Validate error signaling contract from `update_connection` for per-field UI feedback.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-vpn-plugin-old.h`
- Purpose: Deprecated legacy VPN service plugin base API.
- Important symbols/configuration: Old signal/vfunc set (`connect`, `need_secrets`, `ip4_config`, etc.), state/service-name properties.
- Dependencies: GIO, `nm-vpn-dbus-interface.h`, `nm-connection.h`.
- Integration role: Compatibility layer for pre-1.2 style VPN plugins.
- Risks: Entire API deprecated in 1.2; maintaining code against it increases technical debt and potential behavior drift.
- Study notes: Migration target is `NMVpnServicePlugin`.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-vpn-service-plugin.h`
- Purpose: Current VPN service plugin API.
- Important symbols/configuration: Properties (`service-name`, `watch-peer`, `state`), signals/vfuncs for connect/secrets/config updates, utility parsers, shutdown API.
- Dependencies: GIO, VPN D-Bus interface types, `NMConnection`.
- Integration role: Server/plugin-side contract for VPN backends to interact with NM daemon.
- Risks: Asynchronous lifecycle and D-Bus peer watching require careful teardown (`shutdown`).
- Study notes: Compare with old plugin API to identify required migration changes in existing plugins.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-wifi-p2p-peer.h`
- Purpose: Object API for discovered Wi-Fi P2P peers.
- Important symbols/configuration: Identity/vendor/model fields, WFD IEs bytes, signal strength/last-seen, connection filter/validation helpers.
- Dependencies: `nm-object.h`, `NMConnection`, Wi-Fi flags enums.
- Integration role: Peer inventory used by `NMDeviceWifiP2P` discovery flows.
- Risks: Peer metadata may be partial/transient; caller should tolerate missing strings.
- Study notes: Check consistency between peer validity filter and profile setting requirements.

## `sources/base-system/networkmanager/src/libnm-client-public/nm-wimax-nsp.h`
- Purpose: WiMAX NSP object API (deprecated).
- Important symbols/configuration: Name/signal quality/network type properties and connection filter/valid helpers; most methods deprecated in 1.22.
- Dependencies: `nm-object.h`, `NMConnection`, WiMAX enums.
- Integration role: Legacy WiMAX provider abstraction.
- Risks: WiMAX support removed; this remains for ABI compatibility only.
- Study notes: Avoid new dependencies; keep only for old code paths.

