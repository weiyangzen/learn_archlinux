# Research: sources/base-system/networkmanager/src/core/devices/nm-device-wireguard.c

Source group: `group-003948-6d86a4b150e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/devices/nm-device-utils.c`
- **Purpose:** Shared device utility implementation: enum-to-string mappings and async reverse-address resolution used by device code.
- **Important symbols/config:** `NM_UTILS_LOOKUP_STR_DEFINE(...)` tables for `NMDeviceState`, `NMDeviceStateReason`, `NMDeviceMtuSource`, `NMDeviceManagedType`, `NMDeviceIPState`; resolver flags `SD_RESOLVED_DNS`, `SD_RESOLVED_NO_SYNTHESIZE`.
- **Dependencies:** `nm-dns-manager`, `nm-dns-systemd-resolved`, GLib async (`GTask`, `GCancellable`), helper launcher `nm_utils_spawn_helper`.
- **Integration role:** `nm_device_resolve_address()` first tries systemd-resolved, then falls back to `nm-daemon-helper resolve-address` (`dns`, `files`) and returns via `nm_device_resolve_address_finish()`.
- **Risks:** Behavior depends on backend availability and remote D-Bus error classes; fallback path intentionally avoids synthesized records first, then queries `/etc/hosts`; async cancellation ordering must remain correct.
- **Study notes:** Good reference for NM’s “prefer resolved, degrade gracefully” pattern and for enum stringification style reused across daemon code.

## `sources/base-system/networkmanager/src/core/devices/nm-device-utils.h`
- **Purpose:** Public utility declarations/constants shared by device implementations.
- **Important symbols/config:** string conversion APIs; pending-action constants (`NM_PENDING_ACTION_*`, queued-state/action prefixes); enums `NMDeviceMtuSource`, `NMDeviceManagedType`, `NMDeviceIPState`; async resolve API prototypes.
- **Dependencies:** pulls NM core types (`NMDeviceState*`, GLib async types).
- **Integration role:** Central header consumed by `nm-device.h` and subclass files for consistent pending-action naming and state reason/string handling.
- **Risks:** New enum values require updating lookup tables in `.c`, or logs/UI may show unknown/assert paths.
- **Study notes:** `nm_device_state_reason_check()` is a grep anchor to find code paths that *act on* reasons (cause/effect tracing aid).

## `sources/base-system/networkmanager/src/core/devices/nm-device-veth.c`
- **Purpose:** `NMDeviceVeth` subtype implementing veth lifecycle and peer exposure.
- **Important symbols/config:** `PROP_PEER`; `update_properties()` discovers peer ifindex via `nm_platform_link_veth_get_properties`; `create_and_realize()` supports dual-profile race by reusing existing pair when matching `veth.peer`.
- **Dependencies:** Ethernet base class, platform link APIs, `NMSettingVeth`, D-Bus property helpers, factory macro.
- **Integration role:** Registers class hooks (`link_changed`, `create_and_realize`, `parent_changed_notify`, capabilities) and internal factory for `NM_LINK_TYPE_VETH`.
- **Risks:** Peer relationship can become stale if platform reports inconsistent ifindex/name; recursion in `update_properties()` assumes finite/mutual pairing.
- **Study notes:** `can_unmanaged_external_down()` hardcoded `FALSE` is deliberate container/udev behavior choice.

## `sources/base-system/networkmanager/src/core/devices/nm-device-veth.h`
- **Purpose:** Type and property declarations for veth device class.
- **Important symbols/config:** GObject type macros; D-Bus-visible property key `NM_DEVICE_VETH_PEER`.
- **Dependencies:** extends `nm-device-ethernet.h`.
- **Integration role:** Lightweight contract used by factory and D-Bus property accessors.
- **Risks:** Minimal; primarily ABI/stability of property naming.
- **Study notes:** No extra config enums here; behavior lives almost entirely in `.c`.

## `sources/base-system/networkmanager/src/core/devices/nm-device-vlan.c`
- **Purpose:** `NMDeviceVlan` implementation for VLAN creation, parent coupling, compatibility checks, and connection synchronization.
- **Important symbols/config:** `PROP_VLAN_ID`; tracks `parent_hwaddr_id`/`parent_mtu_id`; protocol selection (`802.1Q`/`802.1ad` via `ETH_P_*`); parent MTU/MAC propagation and QoS map syncing.
- **Dependencies:** NM core/device private APIs, platform VLAN APIs, `NMSettingVlan`, `NMSettingWired`, settings/activation components.
- **Integration role:** Implements full class hooks (`create_and_realize`, stage1 prepare, `check_connection_*`, `complete_connection`, `update_connection`, `parent_changed_notify`) and VLAN factory parent/iface derivation.
- **Risks:** Parent mismatch and MAC inheritance edge cases; changing MAC can drop IPv6 state (explicitly mitigated with `nm_device_l3cfg_commit()`); platform/state divergence can cause temporary incompatibility.
- **Study notes:** Good example of how software device profiles are validated against both static settings and live kernel link metadata.

## `sources/base-system/networkmanager/src/core/devices/nm-device-vlan.h`
- **Purpose:** VLAN type declaration and VLAN-specific D-Bus property key.
- **Important symbols/config:** `NM_DEVICE_VLAN_ID` property name; `NMVlanError` enum (connection-not-vlan/invalid/incompatible).
- **Dependencies:** base `nm-device.h`.
- **Integration role:** Shared include for class registration and external users needing VLAN type/property constants.
- **Risks:** `NMVlanError` appears mostly symbolic here; actual error paths in `.c` use `NM_DEVICE_ERROR` domains.
- **Study notes:** Header is intentionally thin; operational logic and validation detail live in `nm-device-vlan.c`.

## `sources/base-system/networkmanager/src/core/devices/nm-device-vrf.c`
- **Purpose:** `NMDeviceVrf` controller device implementation (table-bound VRF interface + port attach/detach).
- **Important symbols/config:** `PROP_TABLE`; `NMPlatformLnkVrf props`; `attach_port()`/`detach_port()` use platform attach/release calls.
- **Dependencies:** `NMSettingVrf`, platform VRF APIs, controller infrastructure in `NMDeviceClass`.
- **Integration role:** Marks `is_controller=TRUE`; provides create/config/compat/update hooks and VRF factory registration.
- **Risks:** Port attach/detach paths can partly succeed while still returning `TRUE`; relies on link existence checks to avoid stale configure operations.
- **Study notes:** Concise pattern for controller-class devices that mostly mirror one key kernel property (`table`).

## `sources/base-system/networkmanager/src/core/devices/nm-device-vrf.h`
- **Purpose:** VRF device type declaration and property constant.
- **Important symbols/config:** `NM_DEVICE_VRF_TABLE`.
- **Dependencies:** `nm-device-generic.h`.
- **Integration role:** Exposes type info for factory/object creation and D-Bus property naming.
- **Risks:** Minimal.
- **Study notes:** Header follows standard NM subtype macro pattern.

## `sources/base-system/networkmanager/src/core/devices/nm-device-vxlan.c`
- **Purpose:** `NMDeviceVxlan` implementation for VXLAN link creation, property reflection, compatibility checks, and profile sync.
- **Important symbols/config:** Large property set (`ID`, local/remote, TOS/TTL, learning, ageing, limit, source/destination ports, proxy/rsc/l2miss/l3miss); `address_matches()` handles dual-stack comparison semantics.
- **Dependencies:** platform VXLAN link APIs, `NMSettingVxlan`, device parent matching helpers, factory framework.
- **Integration role:** Populates class hooks for create/check/complete/update, exports D-Bus properties, and resolves parent device from `vxlan.parent`.
- **Risks:** Address comparison rules are strict (IPv4 vs IPv6 mutual exclusivity); partial property mismatches mark connection temporarily unavailable; no explicit validation fallback in create path beyond parsed settings assumptions.
- **Study notes:** Useful reference for high-dimensional “setting ↔ kernel link property” synchronization logic.

## `sources/base-system/networkmanager/src/core/devices/nm-device-vxlan.h`
- **Purpose:** VXLAN type/property declarations.
- **Important symbols/config:** full property string key set (`NM_DEVICE_VXLAN_*`) used in D-Bus/object properties.
- **Dependencies:** `nm-device-generic.h`.
- **Integration role:** Shared constants for introspection and class code.
- **Risks:** Property key drift would break D-Bus/API consumers.
- **Study notes:** One of the denser property-key headers among NM device subtypes.

## `sources/base-system/networkmanager/src/core/devices/nm-device-wireguard.c`
- **Purpose:** Full WireGuard device implementation: link configuration, peer tracking, endpoint DNS resolution/retry, policy-routing defaults, firewall integration, secrets flow, and reapply behavior.
- **Important symbols/config:**  
  `LinkConfigMode` (`FULL/REAPPLY/ASSUME/ENDPOINTS`); peer state structs (`PeerData`, `PeerEndpointResolveData`); retry constants (`RETRY_IN_MSEC_MAX`, exponential backoff); auto-default-route fwmark/priority derivation from UUID; class hooks for extra rules and route-table coercion.
- **Dependencies:** `NMSettingWireGuard`, platform WG APIs, resolver/dns manager, firewall helper, activation/secrets framework, L3 config/routing objects.
- **Integration role:** During activation it configures interface keys/port/fwmark and peers, may postpone stage2 until peer hostnames resolve, injects policy rules and peer routes, and updates kernel config on reapply/endpoints changes.
- **Risks:**  
  DNS/endpoint churn is complex (async retries, deferred reconfig); secret handling failures move to `NEED_AUTH`/`FAILED`; TODOs in file document known gaps (endpoint route injection, DNS TTL handling, address-family selection for resolved peers).
- **Study notes:** This is the most behavior-heavy software-device backend in this group and a key example of NM’s staged activation + asynchronous reconciliation model.

## `sources/base-system/networkmanager/src/core/devices/nm-device-wireguard.h`
- **Purpose:** WireGuard type declaration and exported property names.
- **Important symbols/config:** `NM_DEVICE_WIREGUARD_PUBLIC_KEY`, `..._LISTEN_PORT`, `..._FWMARK`.
- **Dependencies:** base `nm-device.h`.
- **Integration role:** ABI surface for D-Bus/introspection and object property access.
- **Risks:** Minimal in header; secrecy-sensitive handling is in `.c`.
- **Study notes:** LGPL-licensed file unlike most GPL device backends here.

## `sources/base-system/networkmanager/src/core/devices/nm-device-wpan.c`
- **Purpose:** WPAN device subtype implementing connection completion/compatibility and stage1 low-level radio parameter programming.
- **Important symbols/config:** `act_stage1_prepare()` sets PAN ID, short address, channel/page; intentionally brings WPAN and matching 6LoWPAN device down before writes, then restores link state.
- **Dependencies:** platform WPAN APIs, `NMSettingWpan`, manager lookup for dependent 6LoWPAN device.
- **Integration role:** Registers WPAN class hooks and factory; ensures profile constraints (optional MAC match) and runtime radio config.
- **Risks:** Kernel/platform operations may fail mid-sequence; failure leaves activation failed though link-up restoration is attempted; depends on hardware address-based 6LoWPAN association.
- **Study notes:** Good case of pre-activation hardware programming requirements that differ from typical Ethernet-like devices.

## `sources/base-system/networkmanager/src/core/devices/nm-device-wpan.h`
- **Purpose:** WPAN type declaration header.
- **Important symbols/config:** standard NM type macros only.
- **Dependencies:** implicit GLib/NM base types from included context.
- **Integration role:** Used by factory and class registration.
- **Risks:** Minimal.
- **Study notes:** No extra WPAN property constants declared here.

## `sources/base-system/networkmanager/src/core/devices/nm-device.h`
- **Purpose:** Core `NMDevice` public/internal contract for all device subclasses in daemon core.
- **Important symbols/config:**  
  Massive property/signal key set; availability flag enums (`NMDeviceCheckConAvailableFlags`, `NMDeviceCheckDevAvailableFlags`); unmanaged/autoconnect block flags; `NMDeviceClass` virtual method table (creation, activation stages, routing, reapply, controller/port operations, etc.).
- **Dependencies:** wide core surface (`nm-connection`, dbus object model, l3cfg, rfkill, settings, utils).
- **Integration role:** Central abstraction layer every concrete backend (VLAN/VRF/VXLAN/WireGuard/WPAN/etc.) plugs into via class overrides and shared helpers.
- **Risks:** High coupling and broad API surface; subclass hook contracts must stay consistent (stage callbacks, reapply semantics, routing hooks) or behavior regressions can be subtle.
- **Study notes:** For architecture study, map a backend’s overridden vfuncs against this header first; it explains activation lifecycle and where each subtype can customize behavior.

