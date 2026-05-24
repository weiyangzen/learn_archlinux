# Research: sources/base-system/networkmanager/src/libnm-core-public/nm-setting-prefix-delegation.h

Source group: `group-004033-a11d5bc77f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `nm-setting-macsec.h`
- **Purpose:** Public `NMSetting` subtype for MACsec connection settings (`"macsec"`), including MKA keying, frame validation, and offload mode.
- **Important symbols/config:** `NMSettingMacsecMode`, `NMSettingMacsecValidation`, `NMSettingMacsecOffload`, property keys like `mka-cak`, `mka-ckn`, `send-sci`, `offload`.
- **Dependencies:** `nm-setting.h`, GObject type macros, `NMSettingSecretFlags` for CAK handling.
- **Integration role:** Consumed in `NMConnection` profiles to define MACsec behavior on Ethernet parent links.
- **Risks/study notes:** CAK/CKN are sensitive; verify secret-flag behavior and length validation (`MKA_CAK_LENGTH=32`, CKN comment says 2–64). Check the class-cast macro token (`NM_TYPE_SETTING_MACSECCONFIG`) for consistency with generated types.

### FILE: `nm-setting-macvlan.h`
- **Purpose:** Models MACVLAN/TAP virtual interface parameters (`"macvlan"`).
- **Important symbols/config:** `NMSettingMacvlanMode` enum (`VEPA/BRIDGE/PRIVATE/PASSTHRU/SOURCE`), properties `parent`, `mode`, `promiscuous`, `tap`.
- **Dependencies:** Base `nm-setting.h`, GObject type system.
- **Integration role:** Attached to connection profiles creating L2 virtual interfaces on a parent NIC.
- **Risks/study notes:** Mode compatibility is kernel/driver dependent; confirm behavior for `promiscuous` and `tap` in backend. Class macro uses `...MACVLANCONFIG` token; confirm symbol exists.

### FILE: `nm-setting-match.h`
- **Purpose:** Match criteria setting (`"match"`) for applying profiles conditionally.
- **Important symbols/config:** List APIs for `interface-name`, `kernel-command-line`, `driver`, `path` with add/remove/clear/get-array patterns.
- **Dependencies:** `nm-setting.h`, GLib array conventions.
- **Integration role:** Enables policy-like profile targeting beyond explicit interface names.
- **Risks/study notes:** Ordering/duplication semantics matter for deterministic matching; verify normalization rules in implementation.

### FILE: `nm-setting-olpc-mesh.h`
- **Purpose:** Legacy OLPC mesh Wi-Fi setting (`"802-11-olpc-mesh"`).
- **Important symbols/config:** `ssid` (`GBytes`), `channel`, `dhcp-anycast-address`.
- **Dependencies:** `nm-setting.h`, GLib bytes.
- **Integration role:** Specialized historical mesh networking profile support.
- **Risks/study notes:** Niche/legacy surface likely low test coverage; verify current backend support before relying on it.

### FILE: `nm-setting-ovs-bridge.h`
- **Purpose:** OVS bridge setting (`"ovs-bridge"`).
- **Important symbols/config:** `fail-mode`, `mcast-snooping-enable`, `rstp-enable`, `stp-enable`, `datapath-type` (since 1.42).
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Defines bridge-level Open vSwitch behavior in NM-managed OVS topologies.
- **Risks/study notes:** STP/RSTP and fail-mode interactions can affect outage behavior; validate defaults carefully.

### FILE: `nm-setting-ovs-dpdk.h`
- **Purpose:** OVS DPDK interface tuning (`"ovs-dpdk"`).
- **Important symbols/config:** `devargs`, queue counts/descriptors, `NMSettingOvsDpdkLscInterrupt`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Configures userspace datapath NIC parameters for OVS DPDK ports.
- **Risks/study notes:** Performance-sensitive knobs (`n-rxq*`, `n-txq-desc`) can degrade throughput/latency if mis-sized.

### FILE: `nm-setting-ovs-external-ids.h`
- **Purpose:** Key/value map for OVS `external_ids` (`"ovs-external-ids"`).
- **Important symbols/config:** `data` dictionary APIs, key/value validators.
- **Dependencies:** `nm-setting.h`, GLib `GError`.
- **Integration role:** Carries metadata consumed by external OVS controllers/tools.
- **Risks/study notes:** Validate key/value format early via `check_key/check_val`; bad metadata may break controller automation.

### FILE: `nm-setting-ovs-interface.h`
- **Purpose:** OVS interface-level setting (`"ovs-interface"`).
- **Important symbols/config:** `type`, `ofport-request`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Describes OVS interface type (internal/patch/etc.) and optional OpenFlow port pinning.
- **Risks/study notes:** `ofport-request` conflicts with existing ports can fail activation.

### FILE: `nm-setting-ovs-other-config.h`
- **Purpose:** Key/value map for OVS `other_config` (`"ovs-other-config"`).
- **Important symbols/config:** `data` dictionary read/write APIs.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Passes auxiliary OVS database knobs not modeled as first-class properties.
- **Risks/study notes:** No explicit validator API here (unlike external-ids); malformed values may fail late in OVS.

### FILE: `nm-setting-ovs-patch.h`
- **Purpose:** OVS patch-port setting (`"ovs-patch"`).
- **Important symbols/config:** `peer` property.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Connects two OVS ports as a patch pair.
- **Risks/study notes:** Peer naming mismatch creates silent topology breaks; validate reciprocal config.

### FILE: `nm-setting-ovs-port.h`
- **Purpose:** OVS port aggregation/VLAN setting (`"ovs-port"`).
- **Important symbols/config:** VLAN mode/tag/trunks (`NMRange`), LACP, bond mode and delays.
- **Dependencies:** `nm-setting.h`, `NMRange` APIs.
- **Integration role:** Defines OVS port behavior for trunking and bonding.
- **Risks/study notes:** Trunk range management needs careful dedupe/overlap handling; confirm runtime validation.

### FILE: `nm-setting-ppp.h`
- **Purpose:** PPP link options (`"ppp"`).
- **Important symbols/config:** Auth refusal flags, compression toggles, MPPE options, serial/MTU/MRU/LCP echo tunables.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Shared by PPP-based stacks (modem/PPPoE/VPN plugins).
- **Risks/study notes:** Many booleans with subtle interoperability effects; defaults matter for legacy peers.

### FILE: `nm-setting-pppoe.h`
- **Purpose:** PPPoE credentials and parent binding (`"pppoe"`).
- **Important symbols/config:** `parent`, `service`, `username`, `password`, `password-flags`.
- **Dependencies:** `nm-setting.h`, secret-flag handling.
- **Integration role:** Combines with `ppp` setting and IP config for DSL-style connections.
- **Risks/study notes:** Password storage policy (`NMSettingSecretFlags`) is security-critical.

### FILE: `nm-setting-prefix-delegation.h`
- **Purpose:** IPv6 prefix delegation-specific setting (`"prefix-delegation"`).
- **Important symbols/config:** `subnet-id` (`gint64`), available since 1.54.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Represents delegated-prefix subdivision input for downstream interfaces.
- **Risks/study notes:** Macros cast to `NMSettingVrf`/`...VRFClass` look suspicious; verify typedef/macro correctness in source tree.

### FILE: `nm-setting-proxy.h`
- **Purpose:** Per-connection proxy behavior (`"proxy"`).
- **Important symbols/config:** `NMSettingProxyMethod` (`NONE/AUTO`), `browser-only`, `pac-url`, `pac-script`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Exposes proxy metadata for consumers (desktop/network stack tooling).
- **Risks/study notes:** PAC URL vs PAC script precedence should be confirmed in implementation docs.

### FILE: `nm-setting-serial.h`
- **Purpose:** Serial line parameters (`"serial"`).
- **Important symbols/config:** baud, data bits, parity enum, stop bits, send-delay.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Used by modem/PPP flows requiring serial transport tuning.
- **Risks/study notes:** Wrong serial framing causes hard-to-diagnose link failures; validate device constraints.

### FILE: `nm-setting-sriov.h`
- **Purpose:** SR-IOV configuration setting (`"sriov"`) plus `NMSriovVF` object model.
- **Important symbols/config:** VF list management, VF attributes (`mac`, spoof-check, trust, rates), VLAN protocol/QoS, preserve/autoprobe/eswitch modes.
- **Dependencies:** `nm-setting.h`, `GVariant`, `NMTernary`.
- **Integration role:** Central API for provisioning PF/VF behavior and switchdev-related offload modes.
- **Risks/study notes:** Complex, high-impact hardware config; attribute validation (`nm_sriov_vf_attribute_validate`) should be used defensively.

### FILE: `nm-setting-tc-config.h`
- **Purpose:** Traffic control (`"tc"`) setting and opaque object APIs for qdiscs/actions/tfilters.
- **Important symbols/config:** `NMTCQdisc`, `NMTCAction`, `NMTCTfilter`; add/remove/dup/equal and attributes via `GVariant`.
- **Dependencies:** `nm-setting.h`, GLib typing/lifetime management.
- **Integration role:** Encodes Linux `tc` policy in NM connection profiles.
- **Risks/study notes:** Parser/string conversion lives in `nm-utils`; malformed attributes can fail at activation.

### FILE: `nm-setting-team-port.h`
- **Purpose:** Team slave port parameters (`"team-port"`).
- **Important symbols/config:** queue/prio/sticky/LACP knobs, per-port link watchers (`NMTeamLinkWatcher`).
- **Dependencies:** `nm-setting.h`, `nm-setting-team.h`.
- **Integration role:** Complements `team` master setting for member-specific behavior.
- **Risks/study notes:** Legacy teaming stack; ensure consistency between team master and port watcher policies.

### FILE: `nm-setting-team.h`
- **Purpose:** Team master setting (`"team"`) and `NMTeamLinkWatcher` API.
- **Important symbols/config:** runner modes, HW addr policy, tx-hash/balancer, LACP/system priorities, watcher constructors (`ethtool/arp_ping/nsna_ping`).
- **Dependencies:** `nm-setting.h`, GLib errors.
- **Integration role:** Describes full libteam strategy and link monitoring.
- **Risks/study notes:** Many string-based constants; typo-safe helpers are limited, so validation/tests are important.

### FILE: `nm-setting-tun.h`
- **Purpose:** TUN/TAP device setting (`"tun"`).
- **Important symbols/config:** `NMSettingTunMode`, owner/group, `pi`, `vnet-hdr`, `multi-queue`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Configures userspace virtual NICs for VPN/containers/etc.
- **Risks/study notes:** Owner/group and queue options are privilege/compatibility sensitive.

### FILE: `nm-setting-user.h`
- **Purpose:** Arbitrary user metadata setting (`"user"`).
- **Important symbols/config:** `data` map APIs, key/value validators.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Stores non-operational annotations alongside connection profiles.
- **Risks/study notes:** Ensure no sensitive data is placed here; not a secret-aware setting.

### FILE: `nm-setting-veth.h`
- **Purpose:** veth pair configuration (`"veth"`).
- **Important symbols/config:** `peer` property.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Enables container/namespace virtual Ethernet peer setup via NM.
- **Risks/study notes:** Peer naming collisions/namespace assumptions can break activation.

### FILE: `nm-setting-vlan.h`
- **Purpose:** VLAN interface setting (`"vlan"`).
- **Important symbols/config:** `parent`, `id`, `flags`, `protocol`, ingress/egress priority maps; `NMVlanFlags`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Standard 802.1Q/1ad logical interface modeling.
- **Risks/study notes:** Header notes require flag/kernel-value alignment; priority map parsing is a common failure point.

### FILE: `nm-setting-vpn.h`
- **Purpose:** Generic VPN setting (`"vpn"`) with plugin-specific key/value blobs.
- **Important symbols/config:** `service-type`, `user-name`, `persistent`, `data`, `secrets`, `timeout`, iteration callbacks.
- **Dependencies:** `nm-setting.h`, `NMSettingSecretFlags`.
- **Integration role:** Canonical container for plugin-defined VPN parameters.
- **Risks/study notes:** Data vs secrets separation is crucial; consumers must avoid leaking secret map items.

### FILE: `nm-setting-vrf.h`
- **Purpose:** VRF interface setting (`"vrf"`).
- **Important symbols/config:** `table` routing table ID.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Binds connection to Linux VRF routing domain.
- **Risks/study notes:** Table ID conflicts with existing policy routing can cause traffic blackholes.

### FILE: `nm-setting-vxlan.h`
- **Purpose:** VXLAN tunnel setting (`"vxlan"`).
- **Important symbols/config:** VNI `id`, local/remote endpoints, src/dst ports, TOS/TTL, aging/limit, proxy/learning/rsc/l2-miss/l3-miss.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Full L2 overlay tunnel profile definition in NM.
- **Risks/study notes:** Endpoint/port/tunnel-mode correctness is critical; multicast/unicast behavior depends on broader config not shown here.

### FILE: `nm-setting-wifi-p2p.h`
- **Purpose:** Wi-Fi P2P connection setting (`"wifi-p2p"`).
- **Important symbols/config:** peer MAC, WPS method, WFD IEs blob.
- **Dependencies:** `nm-setting.h`, `nm-setting-wireless-security.h` (for WPS enum).
- **Integration role:** Adds P2P-specific attributes to Wi-Fi connection handling.
- **Risks/study notes:** Binary IEs and WPS method compatibility depend on supplicant/device support.

### FILE: `nm-setting-wimax.h`
- **Purpose:** WiMAX setting (`"wimax"`), deprecated API.
- **Important symbols/config:** `network-name`, `mac-address`; all major functions deprecated in 1.2.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Legacy compatibility only.
- **Risks/study notes:** Treat as effectively obsolete; avoid for new development.

### FILE: `nm-setting-wired.h`
- **Purpose:** Ethernet setting (`"802-3-ethernet"`).
- **Important symbols/config:** speed/duplex/autoneg, MAC/cloned MAC, denylist/legacy blacklist, MTU, s390 options, Wake-on-LAN flags, `accept-all-mac-addresses`.
- **Dependencies:** `nm-setting.h`, `NMTernary`, deprecation macros.
- **Integration role:** Core L2 configuration for wired profiles.
- **Risks/study notes:** Inclusive-language transition (`blacklist` → `denylist`) requires migration-aware callers.

### FILE: `nm-setting-wireguard.h`
- **Purpose:** WireGuard setting (`"wireguard"`) plus peer object API.
- **Important symbols/config:** private key/flags, listen port, fwmark, peer list CRUD, peer fields (pubkey, PSK, endpoint, allowed IPs, keepalive), auto default-route ternaries.
- **Dependencies:** `nm-setting.h`, `nm-utils.h`, secret flags, compare flags.
- **Integration role:** Full WireGuard profile model in libnm.
- **Risks/study notes:** Secret handling and key validation are security-critical; `seal/is_sealed` suggests immutability discipline for peer objects.

### FILE: `nm-setting-wireless-security.h`
- **Purpose:** Wi-Fi security setting (`"802-11-wireless-security"`).
- **Important symbols/config:** key mgmt/auth/proto/pairwise/group lists, WEP/PSK/LEAP secrets and flags, PMF/WPS/FILS enums.
- **Dependencies:** `nm-setting.h`, secret APIs.
- **Integration role:** Security companion to `nm-setting-wireless`, used for AP compatibility and supplicant config.
- **Risks/study notes:** Mixed legacy and modern modes (WEP/LEAP/WPA3) increase validation complexity; wrong flags can break association or leak creds.

### FILE: `nm-setting-wireless.h`
- **Purpose:** Wi-Fi link-layer setting (`"802-11-wireless"`).
- **Important symbols/config:** SSID/mode/band/channel/BSSID, MAC controls, hidden/powersave/randomization, WoWLAN flags, AP isolation, channel width, compatibility checker.
- **Dependencies:** `nm-setting.h`, `nm-setting-wireless-security.h`.
- **Integration role:** Primary wireless profile definition consumed by device activation logic.
- **Risks/study notes:** Many deprecated fields (rate/tx-power, blacklist); callers should prefer current APIs and ternary-based options.

### FILE: `nm-setting-wpan.h`
- **Purpose:** IEEE 802.15.4/WPAN setting (`"wpan"`).
- **Important symbols/config:** MAC address, PAN ID, short address, page/channel with default sentinels `-1`.
- **Dependencies:** `nm-setting.h`.
- **Integration role:** Low-power PAN profile support in NM.
- **Risks/study notes:** Domain-specific defaults/valid ranges require backend validation.

### FILE: `nm-setting.h`
- **Purpose:** Base `NMSetting` type and shared setting framework APIs.
- **Important symbols/config:** secret flags, compare flags, diff API/result flags, verification, generic option get/set, property type lookup, `NMRange` helper type.
- **Dependencies:** `nm-core-types.h`, GLib/GObject.
- **Integration role:** Foundation for all per-setting subclasses and connection diff/validation logic.
- **Risks/study notes:** Compare/diff flags are subtle; incorrect flag combinations can produce misleading sync/merge behavior.

### FILE: `nm-simple-connection.h`
- **Purpose:** Concrete simple `NMConnection` implementation helpers.
- **Important symbols/config:** constructors: empty, from D-Bus dict, clone.
- **Dependencies:** `nm-connection.h`.
- **Integration role:** Common entry point for creating/editing profiles in memory.
- **Risks/study notes:** `new_from_dbus` error paths are key for robust import tooling.

### FILE: `nm-utils.h`
- **Purpose:** Utility surface for SSID/security checks, IP variant conversion, hwaddr parsing, enum conversion, Wi-Fi channel helpers, TC/SR-IOV parsers, misc helpers.
- **Important symbols/config:** large set including `NMUtilsSecurityType`, `NMWifiBand`, `NM_UTILS_HWADDR_LEN_MAX`, parse/format functions.
- **Dependencies:** GLib, enum types, `nm-setting-sriov.h`, `nm-setting-tc-config.h`, `nm-setting-wireless-security.h`.
- **Integration role:** Cross-cutting support used by settings, plugins, and tooling.
- **Risks/study notes:** Legacy/deprecated helpers coexist with newer APIs; callers should choose version-appropriate functions.

### FILE: `nm-version-macros.h.in`
- **Purpose:** Template generating compile-time version constants/macros.
- **Important symbols/config:** `NM_MAJOR/MINOR/MICRO_VERSION`, `NM_CHECK_VERSION`, encoded constants up to `1.58`, `NM_API_VERSION` logic for odd-minor dev cycles.
- **Dependencies:** none (deliberately no GLib/libnm includes).
- **Integration role:** Enables conditional compilation against libnm API level.
- **Risks/study notes:** `NM_API_VERSION` behavior for development releases can surprise consumers expecting `NM_VERSION`.

### FILE: `nm-version.h`
- **Purpose:** Availability/deprecation macro layer built on version macros + GLib attributes.
- **Important symbols/config:** `NM_VERSION_MAX_ALLOWED`, `NM_VERSION_MIN_REQUIRED`, per-release `NM_AVAILABLE_IN_*` and `NM_DEPRECATED_IN_*`, sync-API deprecation notes.
- **Dependencies:** `<glib.h>`, `nm-version-macros.h`.
- **Integration role:** Governs compile-time warnings/errors for API lifecycle usage.
- **Risks/study notes:** Misconfigured min/max macros can break builds or hide intended warnings.

### FILE: `nm-vpn-dbus-interface.h`
- **Purpose:** D-Bus constants/enums shared with VPN plugins (even outside libnm linkage).
- **Important symbols/config:** VPN manager/connection/plugin object paths/interfaces, error names, signal names, state/reason enums, IP4/IP6 config key names.
- **Dependencies:** `nm-dbus-interface.h`; conditional deprecation fallback if `NM_VERSION_H` absent.
- **Integration role:** Contract between NetworkManager and VPN plugin daemons over D-Bus.
- **Risks/study notes:** ABI/string constants are protocol-critical; any mismatch breaks plugin interoperability.

### FILE: `nm-vpn-editor-plugin.h`
- **Purpose:** Interface contract for VPN editor plugins (GUI/import/export).
- **Important symbols/config:** `NMVpnEditorPluginInterface` virtual methods, capability flags, loader APIs, plugin info linkage.
- **Dependencies:** GLib/GObject, `nm-connection.h`, `nm-utils.h`, `nm-vpn-plugin-info.h`.
- **Integration role:** Enables dynamically loaded VPN config editors and file import/export paths.
- **Risks/study notes:** Plugin loading paths and service checks are security-sensitive; validate plugin provenance.

### FILE: `nm-vpn-plugin-info.h`
- **Purpose:** Metadata object for VPN plugins and list management helpers.
- **Important symbols/config:** keyfile group constants (`VPN Connection`, `libnm`, `GNOME`), constructors from file/data/search, lookup/list query APIs, editor plugin binding/loading.
- **Dependencies:** GLib/GObject, `nm-utils.h`, `nm-vpn-editor-plugin.h`.
- **Integration role:** Discovery/registration layer connecting plugin metadata to runtime editor/plugin objects.
- **Risks/study notes:** Circular include relationship with editor-plugin header is intentional API coupling; ensure include guards and forward declarations are preserved.

