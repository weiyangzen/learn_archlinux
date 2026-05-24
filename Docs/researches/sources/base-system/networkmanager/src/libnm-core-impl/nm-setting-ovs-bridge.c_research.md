# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ovs-bridge.c

Source group: `group-004019-a227ed0dfdd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ip-tunnel.c`
- **Purpose:** Implements `NMSettingIPTunnel`, the profile model for IP tunnel links (IPIP/SIT/GRE/VTI and IPv6 variants), with getters, property schema, and connection validation.
- **Important symbols/config:** `NMSettingIPTunnelPrivate` fields (`parent`, `mode`, `local/remote`, keys, TTL/TOS, PMTU, IPv6 flags, `fwmark`, `mtu`); `_nm_ip_tunnel_mode_is_layer2()`; `verify()` enforces mode-family pairing, required `remote`, mode-gated key usage, TTL/PMTU coupling, per-mode flag legality, and VTI-only `fwmark`.
- **Dependencies:** `nm_utils_ifname_valid_kernel`, `nm_utils_is_uuid`, `nm_inet_is_valid`, `_nm_utils_ascii_str_to_int64`, `nm_connection_get_setting_wired`, enum-to-string helpers for error text.
- **Integration role:** Canonical validation barrier before profile activation/serialization; maps user-facing `nmcli`/libnm properties to internal setting metadata.
- **Risks:** Mode/flag/key constraints are tightly coupled and easy to misconfigure; tunnel keys are parsed as decimal integers only; wired setting allowed only for L2 tunnel modes (`gretap`/`ip6gretap`).

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ip4-config.c`
- **Purpose:** IPv4-specific subclass of `NMSettingIPConfig`; adds DHCP/link-local/CLAT controls plus IPv4 DBus (legacy + modern) serialization paths.
- **Important symbols/config:** `verify()` method-policy matrix (`manual`, `auto`, `link-local`, `shared`, `disabled`), `link-local` enum checks, `dhcp-fqdn` validation/mutual exclusion with `dhcp-hostname`, DHCP hostname-flag dependency, `dhcp_vendor_class_identifier` validation, CLAT override for `manual`.
- **Dependencies:** Parent class verify, IP config getters, `_nm_setting_use_legacy_property`, IPv4 variant converters (`nm_utils_ip4_*`, `_nm_utils_ip4_*`), strict parse flag handling.
- **Integration role:** Maintains compatibility between deprecated DBus fields (`dns`, `addresses`, `routes`) and newer `*-data` forms; defines nmcli/ifcfg/keyfile behavior contracts via metadata comments.
- **Risks:** Legacy-vs-modern property precedence can surprise callers; several failures are `NORMALIZABLE(_ERROR)`, so behavior may differ between strict validation and auto-normalization flows.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ip6-config.c`
- **Purpose:** IPv6-specific `NMSettingIPConfig` subclass with privacy/address-generation/DHCPv6 extensions and IPv6 DBus conversion glue.
- **Important symbols/config:** `verify()` validates method compatibility, `addr-gen-mode`, token legality (EUI64-only), canonical-token normalization signaling, `dhcp-duid` validity, `dhcp-pd-hint` prefix parsing, and explicit rejection of IPv4-only shared-DHCP/DSCP fields.
- **Dependencies:** Parent verify, inet parsing (`inet_pton`, `nm_inet_parse_with_prefix_bin`), DHCP DUID helpers, IPv6 variant converters (`nm_utils_ip6_*`, `_nm_utils_ip6_*`), custom setter `_set_string_fcn_dhcp_pd_hint()` for normalization.
- **Integration role:** Encodes nuanced default/fallback semantics (per-profile vs global config vs kernel/sysctl) for IPv6 privacy and SLAAC behavior.
- **Risks:** Same-value token strings may fail as non-canonical and need normalization; defaults differ by interface layer (libnm vs D-Bus vs keyfile semantics noted in docs).

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ipvlan.c`
- **Purpose:** Implements `NMSettingIpvlan` for IPVLAN interface profiles.
- **Important symbols/config:** Private fields `parent`, `mode`, `private_flag`, `vepa`; `verify()` requires parent UUID/ifname or fallback wired MAC, allows only `L2/L3/L3S`, forbids `private`+`vepa`, and requires interface name via `_nm_connection_verify_required_interface_name()`.
- **Dependencies:** `nm_connection_get_setting_wired`, `nm_setting_wired_get_mac_address`, `nm_utils_is_uuid`, `nm_utils_ifname_valid_kernel`.
- **Integration role:** Enforces preconditions for creating kernel IPVLAN links and consistent profile linkage to a lower device.
- **Risks:** Parent omission path depends on wired MAC presence in the same connection, which can be overlooked in profile composition.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-link.c`
- **Purpose:** Generic link-tuning setting (`NMSettingLink`) for queue/offload size knobs.
- **Important symbols/config:** Properties `tx-queue-length`, `gso-max-size`, `gso-max-segments`, `gro-max-size`; each accepts `-1` sentinel (“preserve existing”) or `0..UINT32_MAX`.
- **Dependencies:** Core setting/property framework only; no custom verify logic.
- **Integration role:** Central place to carry low-level NIC tuning values independent of specific link type settings.
- **Risks:** No semantic cross-checks here; invalid combinations are likely deferred to lower layers/kernel apply path.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-loopback.c`
- **Purpose:** `NMSettingLoopback` model for loopback-device profiles with optional MTU.
- **Important symbols/config:** `verify()` restricts IPv4/IPv6 methods to `auto`/`manual`; forbids enabled/fallback `ipv4.link-local`; rejects loopback profiles acting as ports/controllers.
- **Dependencies:** Cross-setting checks against `NMSettingIP4Config`, `NMSettingIP6Config`, `NMSettingConnection`.
- **Integration role:** Guards loopback profiles from unsupported L3 modes and from controller/port graph misuse.
- **Risks:** Strict method gating may invalidate reused generic profiles; errors depend on presence of other settings in the same connection object.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-macsec.c`
- **Purpose:** Implements MACsec connection setting with PSK/EAP key-management modes and secret handling.
- **Important symbols/config:** `need_secrets()` requests `mka-cak` when PSK and required; `verify_macsec_key()` enforces hex format and CAK/CKN length rules; `verify()` checks parent resolution rules, PSK vs EAP requirements (`802-1x` required for EAP), and mode legality.
- **Dependencies:** Secret flag API, wired/connection/802.1x settings, interface/UUID validators.
- **Integration role:** Security-critical validation gate before MACsec activation; integrates with secret-agent flows.
- **Risks:** CAK may be unavailable at verify time (agent-owned/not permitted), so acceptance can defer failure to activation; non-PSK with PSK fields returns normalizable result, implying cleanup may be required.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-macvlan.c`
- **Purpose:** Implements MACVLAN/MACVTAP profile settings (`parent`, `mode`, `promiscuous`, `tap`).
- **Important symbols/config:** `verify()` enforces parent UUID/ifname or wired MAC fallback; disallows `promiscuous=false` unless `mode=passthru`.
- **Dependencies:** Wired setting for parent fallback; interface/UUID validators.
- **Integration role:** Models MACVLAN link creation constraints and parent-device association.
- **Risks:** Mode-specific validation is minimal here (aside from promiscuous rule); invalid/unknown mode handling relies on broader framework or downstream components.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-match.c`
- **Purpose:** `NMSettingMatch` provides profile-to-device matching criteria lists: `interface-name`, `kernel-command-line`, `driver`, `path`.
- **Important symbols/config:** Full add/remove/clear/get APIs per list with property notifications; `verify()` only rejects empty strings; docs define special match operators (`|`, `&`, `!`, `\`) and wildcard behavior.
- **Dependencies:** `NMValueStrv` helpers (`nm_strvarray_*`), core notify/property machinery.
- **Integration role:** Supplies declarative match filters used during device/profile selection.
- **Risks:** Validation is intentionally shallow (non-empty only), so malformed semantics are largely deferred to matcher runtime; historical ABI note: `nm_setting_match_new()` symbol usability started effectively at 1.32.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-olpc-mesh.c`
- **Purpose:** Legacy OLPC mesh setting with SSID/channel/anycast DHCP MAC.
- **Important symbols/config:** `verify()` requires SSID (1..32 bytes), channel in `1..13`, and optional `dhcp-anycast-address` as valid 6-byte MAC.
- **Dependencies:** `nm_utils_hwaddr_valid`, Linux `ETH_ALEN`, bytes property handling.
- **Integration role:** Specialized profile support for OLPC mesh hardware behavior and DHCP anycast selection.
- **Risks:** Hard-coded channel range is narrow (2.4GHz-style), appropriate for OLPC mesh but restrictive outside that scope.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ovs-bridge.c`
- **Purpose:** Implements Open vSwitch bridge setting (`fail-mode`, STP/RSTP, multicast snooping, datapath type).
- **Important symbols/config:** `verify()` requires interface name, requires `connection` setting presence, forbids having a controller on bridge profiles, restricts `fail-mode` to `secure|standalone|empty`, and `datapath-type` to `system|netdev|empty`.
- **Dependencies:** `NMSettingConnection` linkage checks and shared connection verify helper.
- **Integration role:** Validates OVS bridge profile shape before OVS-specific port/bridge composition.
- **Risks:** No extra cross-validation of boolean protocol toggles (e.g., STP/RSTP combinations) in this layer; such conflicts, if any, are deferred downstream.

