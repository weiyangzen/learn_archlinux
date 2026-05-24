# Research: sources/base-system/networkmanager/src/core/devices/nm-device-infiniband.c

Source group: `group-003947-6a6c594fe323`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-geneve.c`
- **Purpose:** `NMDeviceGeneve` implementation for Geneve tunnel devices (`NM_LINK_TYPE_GENEVE`), including runtime property sync, connection compatibility checks, and link creation.
- **Important symbols/config:** `NMPlatformLnkGeneve` cache (`id`, `remote`/`remote6`, `tos`, `ttl`, `df`, `dst_port`), `update_properties()`, `create_and_realize()`, `address_matches()`, D-Bus props (`Id`, `Remote`, `Tos`, `Ttl`, `Df`, `DstPort`).
- **Dependencies:** `nm-setting-geneve`, `libnm-platform` (`nm_platform_link_geneve_add/get_lnk_geneve`), base `NMDevice` lifecycle hooks, `nm-device-factory`.
- **Integration role:** Bridges setting values <-> kernel link state; factory registration enables auto-instantiation for Geneve links and profiles.
- **Risks/study notes:** Remote address handling is dual-stack and mutually exclusive; compatibility checks are strict and will reject small runtime/profile drift. Uses assert-style unreachable path if remote parse fails (expects prior validation).

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-geneve.h`
- **Purpose:** Public/internal type and property-name declarations for `NMDeviceGeneve`.
- **Important symbols/config:** GObject type macros and property keys (`"id"`, `"remote"`, `"tos"`, `"ttl"`, `"df"`, `"dst-port"`).
- **Dependencies:** `nm-device.h`.
- **Integration role:** Contract used by implementation, D-Bus property mapping, and callers retrieving properties.
- **Risks/study notes:** Lightweight header; changes to property strings are ABI/API sensitive.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-hsr.c`
- **Purpose:** `NMDeviceHsr` for HSR/PRP interfaces, exposing port and protocol-related link properties and creating HSR links.
- **Important symbols/config:** `NMPlatformLnkHsr` (`port1`, `port2`, `supervision_address`, `multicast_spec`, `prp`, `protocol_version`), `create_and_realize()`, D-Bus props (`Port1`, `Port2`, `SupervisionAddress`, `MulticastSpec`, `Prp`).
- **Dependencies:** `nm-setting-hsr`, `libnm-platform` HSR APIs, `nm_manager_get_device_by_ifindex()` for object-path exposure.
- **Integration role:** Converts HSR profile into kernel link create call and mirrors live link state to NM properties.
- **Risks/study notes:** Interlink interface must exist by name at creation time; port lookups use ifindex resolution, so namespace/device timing issues can fail create.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-hsr.h`
- **Purpose:** Type/property declarations for HSR device class.
- **Important symbols/config:** Type macros and property keys (`port1`, `port2`, `supervision-address`, `multicast-spec`, `prp`).
- **Dependencies:** `nm-device.h`.
- **Integration role:** Shared compile-time interface for HSR device users.
- **Risks/study notes:** Mostly stable declarative header.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-infiniband.c`
- **Purpose:** Handles InfiniBand links with special logic for partitions (P_Key interfaces), transport mode prep, and teardown.
- **Important symbols/config:** Private fields `is_partition`, `parent_ifindex`, `p_key`; `act_stage1_prepare()` writes sysctl `mode`; `create_and_realize()` only permits partition creation; `unrealize()` deletes partition; `can_reapply_change()` whitelists MTU-only reapply in IB setting.
- **Dependencies:** `nm-setting-infiniband`, `libnm-platform` IB add/delete/property APIs, sysctl helpers, base activation stages.
- **Integration role:** Enforces IB semantics (parent-required partition creation, MAC compatibility checks, transport mode management) in NM activation pipeline.
- **Risks/study notes:** Non-partition creation is explicitly rejected; transport-mode write may fail on driver/kernel paths; parent type/ifindex must be valid IB.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-infiniband.h`
- **Purpose:** Infiniband device type declarations.
- **Important symbols/config:** Standard `NMDeviceInfiniband` GType macros.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Header-level identity for factory/class wiring.
- **Risks/study notes:** No tunables here.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-ip-tunnel.c`
- **Purpose:** Unified implementation for multiple tunnel families (GRE/GRETAP/SIT/IPIP/IP6TNL/IP6GRE/IP6GRETAP/VTI/VTI6).
- **Important symbols/config:** Large private state (`mode`, `local/remote`, TTL/TOS, PMTUD, keys, encap limit, flow label, fwmark, flags); mode<->link mapping helpers; `update_properties_from_ifindex()` mode-specific platform reads; `create_and_realize()` switch per mode; compatibility/reapply checks and D-Bus exposure.
- **Dependencies:** Linux tunnel headers, `nm-setting-ip-tunnel`, `libnm-platform` tunnel APIs, parent matching helpers, cloned-MAC support for L2 tunnel modes.
- **Integration role:** Core tunnel adapter layer between NM connection model and kernel link APIs, with runtime reconciliation and factory detection from link type.
- **Risks/study notes:** High branch complexity across modes; mode-specific field relevance is easy to regress. There is a documented FIXME around cloned MAC handling timing on unrealized devices.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-ip-tunnel.h`
- **Purpose:** Type/property declarations for IP tunnel devices.
- **Important symbols/config:** Property keys for mode, endpoints, keys, PMTUD, encapsulation, flow label, flags, fwmark.
- **Dependencies:** `nm-core-types.h`, `nm-device.h`.
- **Integration role:** Shared contract for D-Bus/property access and construction.
- **Risks/study notes:** Property naming must stay aligned with implementation and setting schema.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-ipvlan.c`
- **Purpose:** `NMDeviceIpvlan` management (create, sync, validate) for IPVLAN links.
- **Important symbols/config:** Mode translation table (`L2/L3/L3S`), props (`mode`, `private_flag`, `vepa`), parent tracking, compatibility checks including parent by name/UUID or MAC fallback.
- **Dependencies:** `nm-setting-ipvlan`, optional `nm-setting-wired` parent-MAC path, `libnm-platform` ipvlan add/get APIs.
- **Integration role:** Applies IPVLAN setting onto kernel link, exports live properties over D-Bus, keeps connection updated from runtime.
- **Risks/study notes:** Unknown platform mode maps to `0`/`unknown`; parent resolution fallback to wired MAC can be subtle in multi-NIC setups.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-ipvlan.h`
- **Purpose:** IPVLAN type and property identifiers.
- **Important symbols/config:** `"parent"`, `"mode"`, `"private"`, `"vepa"` keys and type macros.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Shared interface for device and D-Bus code.
- **Risks/study notes:** Minimal, declarative.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-logging.h`
- **Purpose:** Device-scoped logging macro layer with optional compile-time type checks.
- **Important symbols/config:** `_NM_DEVICE_CAST`, `_NMLOG_ENABLED`, `_NMLOG(...)`; uses `_NMLOG_DEVICE_TYPE` when set for `_Generic` casting safety.
- **Dependencies:** `nm-device.h`, global logging subsystem (`nm_logging_enabled`, `nm_log_obj`), `_nm_device_get_iface()`.
- **Integration role:** Standardizes per-device log prefixing with interface/type context.
- **Risks/study notes:** Macros assume `self` is in scope; misuse or missing `_NMLOG_DEVICE_TYPE` typing can produce hard-to-read compile errors.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-loopback.c`
- **Purpose:** Specialized loopback device behavior/profile handling.
- **Important symbols/config:** No software capability flag despite software nature (cannot create/delete loopback); manual auto-IP methods for v4/v6; loopback setting completion/update; MTU-only reapply whitelist.
- **Dependencies:** `nm-setting-loopback`, base MTU/config helpers, factory registration.
- **Integration role:** Ensures loopback profiles activate with expected policy and minimal special handling.
- **Risks/study notes:** Intentional capability behavior differs from other virtual devices; avoid assuming loopback is creatable.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-loopback.h`
- **Purpose:** Loopback type declaration header.
- **Important symbols/config:** Type macros for `NMDeviceLoopback`.
- **Dependencies:** `nm-device-generic.h`.
- **Integration role:** Compile-time identity for loopback class/factory.
- **Risks/study notes:** No dynamic behavior here.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-macsec.c`
- **Purpose:** MACsec device implementation with kernel link management plus supplicant-driven authentication (including EAP/802.1X flows).
- **Important symbols/config:** `NMPlatformLnkMacsec` props; supplicant state bundle (`mgr`, `iface`, timeouts, association state); secret request lifecycle (`macsec_secrets_*`); `act_stage2_config()` orchestration; `create_and_realize()` computes SCI from parent MAC + port; `mtu_parent_delta = 32`.
- **Dependencies:** `nm-setting-macsec`, `nm-setting-8021x` via supplicant config, `NMSupplicantManager/Interface/Config`, `NMActRequest`, `nm-config` default `macsec.offload`.
- **Integration role:** Connects connection security material to supplicant and transitions activation based on auth outcomes; also keeps kernel MACsec link props synced.
- **Risks/study notes:** Asynchronous state machine with multiple timeout/error paths is complex; secret retry policy and cancellation correctness are critical to avoid stuck/failing activations.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-macsec.h`
- **Purpose:** MACsec type/property declarations.
- **Important symbols/config:** Property keys for SCI, cipher suite, validation, replay settings, encrypt/protect toggles.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Interface contract for `nm-device-macsec.c` and D-Bus property consumers.
- **Risks/study notes:** Keep string keys stable for API compatibility.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-macvlan.c`
- **Purpose:** Handles both MACVLAN and MACVTAP devices (creation, parent coupling, property sync, compatibility).
- **Important symbols/config:** Mode translation table (`vepa/bridge/private/passthru`), `tap` construct-only flag, `no_promisc` inversion logic, parent MTU change signal handling, deprecated D-Bus alias `"Tab"` for `"Tap"`.
- **Dependencies:** `nm-setting-macvlan`, optional `nm-setting-wired` MAC parent fallback, `libnm-platform` macvlan/macvtap APIs.
- **Integration role:** NM profile <-> runtime link mediation for MACVLAN-family devices; factory decides link type from `tap`.
- **Risks/study notes:** Promiscuous vs `no_promisc` inversion is easy to misread; parent matching can be by interface, UUID, or MAC.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-macvlan.h`
- **Purpose:** MACVLAN device type and property key declarations.
- **Important symbols/config:** `"mode"`, `"no-promisc"`, `"tap"` keys and GType macros.
- **Dependencies:** `nm-device.h`.
- **Integration role:** Shared interface for implementation and consumers.
- **Risks/study notes:** Small declarative header.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-ppp.c`
- **Purpose:** PPP device implementation focused on PPPoE activation via `NMPppMgr` and staged IP readiness handoff.
- **Important symbols/config:** PPP manager lifecycle (`_ppp_mgr_cleanup`, `_ppp_mgr_callback`), stage 2 start (`nm_ppp_mgr_start` with parent iface/user/timeout), stage 3 IP readiness bridging into `nm_device_devip_set_state`, temporary L3 pruning blocks to avoid pppd races.
- **Dependencies:** `nm-setting-pppoe`, `ppp/nm-ppp-mgr.h`, `nm-l3-config-data`, base device activation/state APIs.
- **Integration role:** Coordinates external PPP daemon state with NM device state machine and IP config transitions.
- **Risks/study notes:** Async callback ordering and link takeover are sensitive; comments document a real race with pppd address ioctls. `get_ip_method_auto()` returns the IPv6 manual constant in IPv4 branch, which is worth double-checking.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-ppp.h`
- **Purpose:** PPP device type declarations.
- **Important symbols/config:** `NMDevicePpp` type macros and `nm_device_ppp_get_type()`.
- **Dependencies:** GObject/NM base types.
- **Integration role:** Header identity for PPP class/factory.
- **Risks/study notes:** Minimal.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-private.h`
- **Purpose:** Internal subclass API surface for `NMDevice` implementations.
- **Important symbols/config:** Activation stage enum (`NMActStageReturn`), internal capability flags, link/iface control (`bring_up`, `take_over_link`), activation schedulers, parent matching, IP state setters, MTU helpers, auth requests, link-type macro helper `NM_DEVICE_DEFINE_LINK_TYPES`.
- **Dependencies:** Core `NMDevice`, `NMConnection`, L3 config, platform and auth subsystems.
- **Integration role:** Central contract all device subclasses in this group rely on for lifecycle, activation, and validation behavior.
- **Risks/study notes:** Very broad API; misuse in subclasses can cause subtle state-machine bugs. Intended strictly for subclass/internal use.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-tun.c`
- **Purpose:** TUN/TAP device support with owner/group/mode/feature flags, creation, and compatibility checks.
- **Important symbols/config:** `NMPlatformLnkTun` with valid bits for owner/group; `update_properties_from_struct()` reset/update logic; `create_and_realize()` parses mode and numeric owner/group; `act_stage1_prepare()` cloned MAC for TAP; factory ignores `ovs-netdev`.
- **Dependencies:** `nm-setting-tun`, `libnm-platform` tun APIs, hardware-address helpers.
- **Integration role:** Synchronizes tun/tap settings with kernel link state and exposes D-Bus properties (`Owner`, `Group`, `Mode`, `NoPi`, `VnetHdr`, `MultiQueue`).
- **Risks/study notes:** Owner/group string parsing treats invalid as unset; older-kernel/sysctl property retrieval path motivated explicit refresh in `update_connection()`.

## FILE: `sources/base-system/networkmanager/src/core/devices/nm-device-tun.h`
- **Purpose:** TUN device type/property declarations.
- **Important symbols/config:** Property keys (`owner`, `group`, `mode`, `no-pi`, `vnet-hdr`, `multi-queue`) and GType macros.
- **Dependencies:** `nm-device-generic.h`.
- **Integration role:** Compile-time contract for tun class and property access.
- **Risks/study notes:** Declarative only.

