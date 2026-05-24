# Research: sources/base-system/networkmanager/src/libnm-core-public/nm-setting-bridge-port.h

Source group: `group-004032-9495bb83115c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-core-public/README.md`
- **Purpose:** Defines `libnm-core-public` as the installed public header surface for core connection/setting types used by `libnm` clients and core internals.
- **Important config/symbols:** Explains the split: public headers here, implementation in static `libnm-core-impl`; notes generated `nm-core-enum-types.c` co-located for build reasons.
- **Dependencies:** Consumers either link dynamically to `libnm` or statically to `libnm-core-impl`.
- **Integration role:** Documents include-path contract (`#include "nm-setting.h"` unqualified), requiring both source/build include dirs.
- **Risks / study notes:** Build coupling around generated enum files is fragile; follow-up in generation pipeline if files are relocated.

## `sources/base-system/networkmanager/src/libnm-core-public/meson.build`
- **Purpose:** Build manifest for installing public headers, generating enum type glue, and producing docbook enum docs.
- **Important config/symbols:** `libnm_core_headers` list is the canonical header set; `gnome.mkenums_simple('nm-core-enum-types', ...)`; `declare_dependency(...)` exports headers + include dirs + `glib_dep`.
- **Dependencies:** Meson, GNOME `mkenums`, Perl docbook conversion script, GLib.
- **Integration role:** Feeds both compile-time includes and generated type metadata used by public API/GObject introspection flows.
- **Risks / study notes:** Header list drift directly affects installed API; enum generation and gtk-doc dependency comment indicates doc build ordering edge cases.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-connection.h`
- **Purpose:** Declares `NMConnection` interface API for settings containers, serialization, verification, secrets, and typed-setting accessors.
- **Important config/symbols:** Signals (`secrets-updated`, `secrets-cleared`, `changed`), `NM_VARIANT_TYPE_CONNECTION`, `NMConnectionSerializationFlags`, normalize params for default IPv4/IPv6 methods.
- **Dependencies:** GLib/GObject types (`GType`, `GVariant`, `GError`, `GHashTable`) plus `nm-setting.h`.
- **Integration role:** Core abstraction shared by daemon-side and client-side connection objects; central path between in-memory profiles and D-Bus format.
- **Risks / study notes:** Flag aliases/deprecations can cause semantic confusion; secrets serialization flags must be chosen carefully to avoid leaking sensitive data.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-core-types.h`
- **Purpose:** Central forward-declaration header for nearly all public `NMSetting*`/`NMConnection` object types.
- **Important config/symbols:** Includes `nm-version.h`, `nm-dbus-interface.h`, generated `nm-core-enum-types.h`; defines `NMUtilsPredicateStr`.
- **Dependencies:** GLib object system and generated enum headers.
- **Integration role:** Reduces include cycles and compile cost across public API surface.
- **Risks / study notes:** Since it includes generated headers, build ordering must ensure enum headers exist before dependent compilation.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-dbus-interface.h`
- **Purpose:** Stable constants/enums for NetworkManager D-Bus service names, object paths, interfaces, capabilities, state machines, and API flags.
- **Important config/symbols:** `NM_DBUS_SERVICE`, extensive `NM_DBUS_INTERFACE_*`/`PATH_*`; many numeric enums (`NMState`, `NMDeviceType`, `NMDeviceStateReason`, permissions, checkpoint/update flags, etc.).
- **Dependencies:** Intentionally avoids GLib/libnm includes; compatibility stubs for `NM_AVAILABLE_IN_*`.
- **Integration role:** Contract layer for libnm, daemon, and third-party D-Bus consumers (including those not linking libnm).
- **Risks / study notes:** Numeric values are ABI contracts; comments note cross-project value matching (e.g., modem capabilities) and deprecated aliases sharing same integer.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-errors.h`
- **Purpose:** Declares libnm/NM domain-specific error enums and corresponding `GQuark` domains.
- **Important config/symbols:** Error families: `NMAgentManagerError`, `NMConnectionError`, `NMDeviceError`, `NMManagerError`, `NMSettingsError`, `NMVpnPluginError`, etc.
- **Dependencies:** GLib error mechanism (`GQuark`, `GError` conventions).
- **Integration role:** Maps D-Bus namespace errors to typed client-side error domains.
- **Risks / study notes:** Cross-layer translation (e.g., secret-agent vs agent-manager) can hide original source; callers must check both domain and code.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-keyfile.h`
- **Purpose:** Public read/write API for translating `NMConnection` to/from keyfile format with callback hooks.
- **Important config/symbols:** `nm_keyfile_read()`, `nm_keyfile_write()`, handler callbacks, `NMKeyfileHandlerType`, warn severity, context/error helper APIs.
- **Dependencies:** GLib `GKeyFile`, `GError`, `NMConnection`.
- **Integration role:** Extensibility point for custom serialization behavior (notably cert handling) and diagnostics during profile parsing.
- **Risks / study notes:** Handler contract allows aborting parse/write; misuse can produce partial behavior differences from default keyfile semantics.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-6lowpan.h`
- **Purpose:** Setting class for 6LoWPAN connection data.
- **Important config/symbols:** Setting name `"6lowpan"`, property `"parent"`, constructor/getter.
- **Dependencies:** `nm-setting.h` base class, GObject type macros.
- **Integration role:** Attaches 6LoWPAN-specific config into generic `NMConnection` profile composition.
- **Risks / study notes:** Macro family includes a `..._CONFIG` token in cast macro; verify against implementation for typo/compat behavior.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-8021x.h`
- **Purpose:** Large 802.1X/EAP configuration API including cert/key storage, phase1/phase2 auth, and secret flags.
- **Important config/symbols:** Cert scheme/format enums, auth flag bitmask, dozens of property keys (`ca-cert`, `private-key`, `domain-match`, etc.), cert/key setter helpers.
- **Dependencies:** `nm-setting.h`, GLib bytes/errors, secret flag types.
- **Integration role:** Canonical interface for enterprise Wi-Fi/wired 802.1X security profiles and VPN-like EAP flows.
- **Risks / study notes:** Many secret-bearing fields and scheme-specific rules (PKCS#12 duplication requirements) are easy to misuse; validate combinations strictly.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-adsl.h`
- **Purpose:** ADSL profile settings (credentials, encapsulation/protocol, VPI/VCI).
- **Important config/symbols:** Protocol constants (`pppoa`, `pppoe`, `ipoatm`), encapsulation constants (`vcmux`, `llc`), password secret flags.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Legacy DSL profile representation within normal connection setting framework.
- **Risks / study notes:** String-valued protocol/encapsulation fields rely on caller validation; prefer centralized validation paths.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-bluetooth.h`
- **Purpose:** Bluetooth network setting (DUN/PAN roles and device address).
- **Important config/symbols:** `"bdaddr"`, `"type"` with type constants `dun`, `panu`, `nap`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Describes Bluetooth link role for NM device activation logic.
- **Risks / study notes:** Role confusion (`panu` vs `nap`) directly changes connection semantics.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-bond-port.h`
- **Purpose:** Per-port options for interfaces enslaved to a bond.
- **Important config/symbols:** Setting `"bond-port"`, properties `queue-id`, `prio`.
- **Dependencies:** `nm-setting.h`, includes `nm-setting-bond.h` for context.
- **Integration role:** Complements controller-level `bond` options with member-level tuning.
- **Risks / study notes:** Requires consistency with controller mode/driver support to avoid ignored settings.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-bond.h`
- **Purpose:** Bond controller setting and option dictionary API.
- **Important config/symbols:** Option constants (mode, miimon, lacp, arp targets, etc.), option enumeration/add/remove/validate/normalize helpers.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Defines bonding behavior applied by NM to kernel bonding driver.
- **Risks / study notes:** Option validity is mode-dependent; normalization/default APIs should be preferred over raw string manipulation.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-bridge-port.h`
- **Purpose:** Bridge port-specific settings, including STP-like per-port params and VLAN memberships.
- **Important config/symbols:** `priority`, `path-cost`, `hairpin-mode`, `vlans`; VLAN add/remove/query API.
- **Dependencies:** `nm-setting.h`, `nm-setting-bridge.h` (`NMBridgeVlan` type).
- **Integration role:** Attaches port policy to bridge member interfaces.
- **Risks / study notes:** VLAN ranges and PVID/untagged semantics must align with bridge-level VLAN filtering.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-bridge.h`
- **Purpose:** Bridge controller setting plus public `NMBridgeVlan` value type API.
- **Important config/symbols:** STP timings, multicast controls, VLAN filtering/default PVID, VLAN protocol/stats; full `NMBridgeVlan` lifecycle/parse/string conversion helpers.
- **Dependencies:** `nm-setting.h`, GLib types/errors.
- **Integration role:** Core configuration model for Linux bridge devices under NM.
- **Risks / study notes:** Many timing and multicast tunables have kernel constraints; use helper constructors/validators for VLAN range safety.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-cdma.h`
- **Purpose:** CDMA modem setting (dial number, credentials, optional MTU).
- **Important config/symbols:** `number`, `username`, `password`, `password-flags`, `mtu`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Legacy cellular profile type, analogous to GSM but CDMA-specific.
- **Risks / study notes:** Secret handling mirrors other modem settings; avoid logging raw credentials.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-connection.h`
- **Purpose:** Base connection metadata/policy setting used in every profile.
- **Important config/symbols:** Core identity keys (`id`, `uuid`, `type`), activation policy (`autoconnect*`, `multi-connect`), ownership/permissions, controller-port relations, DNS/metered/MPTCP/timeouts.
- **Dependencies:** `nm-setting.h`, enums from core DBus/types headers (`NMMetered`, `NMTernary`, etc.).
- **Integration role:** Anchor setting that ties all specialized settings into a coherent profile lifecycle.
- **Risks / study notes:** Heavy deprecation migration (`master/slave` to `controller/port`); mixed old/new fields can create ambiguous behavior.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-dcb.h`
- **Purpose:** Data Center Bridging (DCB) and FCoE/iSCSI/FIP QoS controls.
- **Important config/symbols:** DCB feature flags, FCoE mode constants, per-priority flow-control/group bandwidth APIs.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Specialized enterprise Ethernet tuning layer for converged fabrics.
- **Risks / study notes:** Per-priority arrays/percent values are error-prone; requires hardware/driver capability alignment.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-dummy.h`
- **Purpose:** Dummy device setting type (minimal properties).
- **Important config/symbols:** Setting name `"dummy"`, type/new functions.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Enables NM management of Linux dummy interfaces.
- **Risks / study notes:** Macro uses `..._DUMMYCONFIG` token in class cast; verify whether intentional alias or typo.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-ethtool.h`
- **Purpose:** API for ethtool-related profile options and option classification helpers.
- **Important config/symbols:** `nm_ethtool_optname_is_*` helpers (feature/coalesce/ring/pause/channels/eee/fec), setting type, FEC mode flags enum.
- **Dependencies:** `nm-setting.h`, `NMTernary` for deprecated feature APIs.
- **Integration role:** Bridges NM profiles to NIC offload/link tuning knobs.
- **Risks / study notes:** Significant API deprecation around 1.26; new code should avoid deprecated feature getters/setters.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-generic.h`
- **Purpose:** Generic fallback setting for unclassified devices.
- **Important config/symbols:** `"generic"` setting and `"device-handler"` property.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Extensibility escape hatch where specialized setting type is unavailable.
- **Risks / study notes:** Generic handlers can hide device-specific assumptions; ensure dispatch logic is documented elsewhere.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-geneve.h`
- **Purpose:** GENEVE tunnel setting.
- **Important config/symbols:** `id`, `remote`, `destination-port`, `tos`, `ttl`, `df`; `NMSettingGeneveDf` enum.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Models overlay tunnel endpoints in NM profiles.
- **Risks / study notes:** Header copyright year (`2026`) is notable for timeline consistency checks; network correctness depends on DF behavior.
  
## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-gsm.h`
- **Purpose:** GSM/WWAN setting with APN/auth, SIM/device matching, MTU, and initial EPS bearer options.
- **Important config/symbols:** `auto-config`, `apn`, `network-id`, `pin/password` + flags, `initial-eps-*`, `device-uid`; deprecated `number`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Primary cellular profile model for modem-based connections.
- **Risks / study notes:** Many optional auth toggles for EPS bearer can conflict; deprecated fields should be avoided in new code.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-hostname.h`
- **Purpose:** Hostname acquisition policy setting.
- **Important config/symbols:** `priority`, `from-dhcp`, `from-dns-lookup`, `only-from-default`.
- **Dependencies:** `nm-setting.h`, `NMTernary`.
- **Integration role:** Influences runtime hostname selection behavior tied to connection activation.
- **Risks / study notes:** Priority + source toggles can produce unexpected hostname changes if multiple active profiles compete.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-hsr.h`
- **Purpose:** HSR/PRP redundancy network setting.
- **Important config/symbols:** `port1`, `port2`, `multicast-spec`, `prp`, `protocol-version`, `interlink`; protocol version enum.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Supports industrial redundant Ethernet topologies in NM.
- **Risks / study notes:** Port pairing and protocol-version mismatches likely fail at runtime; validate against kernel/device support.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-infiniband.h`
- **Purpose:** InfiniBand setting (mode, p-key, parent, MTU, MAC/GUID-like identifiers).
- **Important config/symbols:** `transport-mode`, `p-key`, `parent`, helper `get_virtual_interface_name`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Encodes IPoIB and partitioned IB interface profiles.
- **Risks / study notes:** Parent + p-key coupling is critical for virtual IB interface naming/activation.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-ip-config.h`
- **Purpose:** Shared IP-layer primitives (`NMIPAddress`, `NMIPRoute`, `NMIPRoutingRule`) and base IP config setting API.
- **Important config/symbols:** DNS/address/route/routing-rule CRUD, DHCP flags, route attributes, forwarding/routed-DNS enums, many property constants.
- **Dependencies:** `nm-setting.h`, `nm-utils.h`, GLib variants/errors/hash tables.
- **Integration role:** Foundation for both IPv4/IPv6 setting subclasses and policy routing behavior.
- **Risks / study notes:** Attribute validation and routing-rule sealing/lifecycle are subtle; compare/serialization flags can affect deterministic behavior.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-ip-tunnel.h`
- **Purpose:** Generic IP tunnel setting (ipip/gre/sit/vti/ip6 variants).
- **Important config/symbols:** Parent/local/remote/keys/TTL/TOS/MTU/flags; `NMIPTunnelFlags` for IPv6-specific behavior.
- **Dependencies:** `nm-setting.h`, `NMIPTunnelMode` from core DBus/types.
- **Integration role:** Unified tunnel config object used across multiple tunnel kinds.
- **Risks / study notes:** Key fields and mode-dependent constraints must be validated together; flag misuse can alter packet encapsulation semantics.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-ip4-config.h`
- **Purpose:** IPv4-specific extension of base IP config.
- **Important config/symbols:** IPv4 methods (`auto`, `manual`, `shared`, `disabled`, etc.), DHCP client/FQDN options, link-local enum, DHCPv4 IPv6-only preferred enum, CLAT enum.
- **Dependencies:** `nm-setting-ip-config.h`.
- **Integration role:** Adds IPv4-only policy knobs on top of shared IP framework.
- **Risks / study notes:** Interactions between method/link-local/CLAT/autoconf are complex; defaults vs explicit values matter for activation outcomes.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-ip6-config.h`
- **Purpose:** IPv6-specific extension of base IP config.
- **Important config/symbols:** IPv6 methods (`ignore`, `auto`, `dhcp`, `manual`, `disabled`), privacy enum, addr-gen-mode enum, token/DUID/RA timeout/MTU/PD hint properties.
- **Dependencies:** `nm-setting-ip-config.h`.
- **Integration role:** Captures SLAAC/DHCPv6/temporary-addressing behavior for IPv6 connectivity.
- **Risks / study notes:** Address generation and privacy settings are security-sensitive and interact with global defaults and kernel behavior.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-ipvlan.h`
- **Purpose:** IPVLAN interface setting.
- **Important config/symbols:** `parent`, `mode` (L2/L3/L3S), `private`, `vepa`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Models Linux ipvlan device creation and traffic mode semantics.
- **Risks / study notes:** Mode and isolation flags (`private`/`vepa`) materially change L2/L3 reachability; verify parent interface expectations.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-link.h`
- **Purpose:** Link-layer performance/queue tuning setting.
- **Important config/symbols:** `tx-queue-length`, `gso-max-size`, `gso-max-segments`, `gro-max-size`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Fine-grained NIC/kernel link parameter control per profile.
- **Risks / study notes:** Extreme values can degrade performance or fail on unsupported drivers.

## `sources/base-system/networkmanager/src/libnm-core-public/nm-setting-loopback.h`
- **Purpose:** Loopback device setting (currently MTU-focused).
- **Important config/symbols:** setting `"loopback"`, property `"mtu"`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Enables loopback interface management as first-class NM profile.
- **Risks / study notes:** Macro cast uses `..._LOOPBACKCONFIG` token; confirm consistency with implementation-generated type macros.

