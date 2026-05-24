# Research: sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.OvsInterface.xml

Source group: `group-003913-2b371c8b910c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/introspection/meson.build`
- **Purpose:** Build-time generator for NetworkManager D-Bus introspection bindings and XML artifacts.
- **Important symbols/config:** `ifaces` master interface list; `gnome.gdbus_codegen(...)` with `interface_prefix` and `namespace: NMDBus`; version-conditional `dbus_iface_xml_path`; `libnmdbus` static library and `libnmdbus_dep`.
- **Dependencies:** Meson, GNOME module (`gdbus-codegen`), GLib/GIO (`glib_dep`, `gio_unix_dep`), project globals (`top_inc`, `build_root`, `content_files`, `dbus_interfaces_dir`).
- **Integration role:** Central registry that converts all XML contracts into C sources/headers and installs XML for consumers.
- **Risks/study notes:** Build path logic differs by `gio_unix_dep` version; missing interface in `ifaces` means no generated binding; adding XML requires list update plus compatibility review.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.AccessPoint.xml`
- **Purpose:** D-Bus contract for a discovered Wi-Fi AP.
- **Important symbols/config:** Security/capability flags (`Flags`, `WpaFlags`, `RsnFlags`), identity/radio fields (`Ssid`, `Frequency`, `HwAddress`, `Mode`, `MaxBitrate`, `Bandwidth`, `Strength`, `LastSeen`); `Ssid` uses `ForceGVariant`.
- **Dependencies:** Used with wireless device/AP object paths and enum docs (`NM80211*`).
- **Integration role:** Read-only snapshot consumed by UI/scanners to rank and display APs.
- **Risks/study notes:** `LastSeen` is boottime-relative; `Ssid` is raw bytes (not guaranteed UTF-8/null-safe string).

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.AgentManager.xml`
- **Purpose:** Registration lifecycle API for secret agents.
- **Important symbols/config:** `Register`, `RegisterWithCapabilities`, `Unregister`; strict `identifier` format and uniqueness constraints.
- **Dependencies:** Secret-agent clients; capability enum (`NMSecretAgentCapabilities`).
- **Integration role:** Gatekeeper interface that tells NM which agent can serve/save credentials.
- **Risks/study notes:** Identifier validation failures are common integration issue; disconnect auto-unregisters agent.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Checkpoint.xml`
- **Purpose:** Exposes checkpoint metadata for rollback snapshots.
- **Important symbols/config:** `Devices`, `Created` (boottime ms), `RollbackTimeout`; C name annotation `Checkpoint`.
- **Dependencies:** Created/managed via manager checkpoint methods.
- **Integration role:** Read side of rollback orchestration.
- **Risks/study notes:** Time fields are relative, not wall-clock; timeout `0` means no auto-rollback.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Connection.Active.xml`
- **Purpose:** Runtime state object for an activated or activating profile.
- **Important symbols/config:** Identity (`Connection`, `Id`, `Uuid`, `Type`), state (`State`, `StateFlags`, `StateChanged`), IP/DHCP refs, default-route flags (`Default`, `Default6`), VPN marker, `Controller` replacing deprecated `Master`.
- **Dependencies:** Device/IP config/DHCP/VPN object graph.
- **Integration role:** Primary “live session” bridge between settings profiles and concrete devices/routes.
- **Risks/study notes:** Many properties only valid in activated state; handle deprecation (`Master`) and signal-driven state transitions.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.DHCP4Config.xml`
- **Purpose:** DHCPv4 lease/options view.
- **Important symbols/config:** `Options` as `a{sv}`.
- **Dependencies:** Referenced from device/active-connection `Dhcp4Config`.
- **Integration role:** Source for DHCP-provided runtime metadata.
- **Risks/study notes:** Key set is server/plugin dependent; clients must parse variants defensively.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.DHCP6Config.xml`
- **Purpose:** DHCPv6 lease/options view.
- **Important symbols/config:** `Options` as `a{sv}`.
- **Dependencies:** Referenced from `Dhcp6Config` links on active/device objects.
- **Integration role:** DHCPv6 runtime metadata source.
- **Risks/study notes:** Same variant-parsing caveats as DHCP4.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Adsl.xml`
- **Purpose:** ADSL-specific device extension.
- **Important symbols/config:** `Carrier` (deprecated; superseded by base `InterfaceFlags` carrier bit).
- **Dependencies:** Base `Device` interface for canonical link status.
- **Integration role:** Legacy compatibility surface.
- **Risks/study notes:** New clients should avoid deprecated field.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Bluetooth.xml`
- **Purpose:** Bluetooth device extension.
- **Important symbols/config:** `Name`, `BtCapabilities`; deprecated device-local `HwAddress`.
- **Dependencies:** Base `Device.HwAddress` replacement; Bluetooth capability enum.
- **Integration role:** Exposes BT-specific identity/capability for profile matching.
- **Risks/study notes:** Prefer base `HwAddress` for modern clients (>=1.24 behavior).

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Bond.xml`
- **Purpose:** Bond controller extension.
- **Important symbols/config:** Deprecated `HwAddress`, `Carrier`, `Slaves`.
- **Dependencies:** Base `Device` now provides `HwAddress`, `InterfaceFlags`, `Ports`.
- **Integration role:** Backward-compat API for older bond tooling.
- **Risks/study notes:** Migration target is base `Ports`; XML comment has minor typo noise (`n`) with no ABI effect.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Bridge.xml`
- **Purpose:** Linux bridge controller extension.
- **Important symbols/config:** Deprecated `HwAddress`, `Carrier`, `Slaves`.
- **Dependencies:** Base `Device` replacement fields.
- **Integration role:** Legacy bridge-specific facade.
- **Risks/study notes:** Prefer `Ports` and `InterfaceFlags`; treat old fields as compatibility only.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Dummy.xml`
- **Purpose:** Dummy interface extension.
- **Important symbols/config:** Deprecated `HwAddress`.
- **Dependencies:** Base `Device.HwAddress`.
- **Integration role:** Minimal compatibility contract.
- **Risks/study notes:** No modern unique data beyond base device.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Generic.xml`
- **Purpose:** Unrecognized/unsupported device type extension.
- **Important symbols/config:** Deprecated `HwAddress`; `TypeDescription`.
- **Dependencies:** Base device model.
- **Integration role:** Gives non-localized type hint when no richer subtype exists.
- **Risks/study notes:** `TypeDescription` may be sparse and non-user-facing.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Geneve.xml`
- **Purpose:** GENEVE tunnel device extension.
- **Important symbols/config:** Since 1.58: `Id`, `Remote`, `Tos`, `Ttl`, `Df`, `DstPort`.
- **Dependencies:** Tunnel kernel features, base device lifecycle.
- **Integration role:** Runtime readout of applied Geneve parameters.
- **Risks/study notes:** Version-gate for older NM; numeric fields map directly to packet semantics.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Hsr.xml`
- **Purpose:** High-availability Seamless Redundancy device extension.
- **Important symbols/config:** Since 1.46: `Port1`, `Port2`, `SupervisionAddress`, `MulticastSpec`, `Prp`.
- **Dependencies:** Underlying pair ports and HSR/PRP modes.
- **Integration role:** Exposes redundancy topology and mode.
- **Risks/study notes:** Object-path validity depends on referenced devices existing.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.IPTunnel.xml`
- **Purpose:** Generic IP tunnel runtime configuration.
- **Important symbols/config:** `Mode`, endpoints, QoS (`Ttl`,`Tos`), PMTU, keys, IPv6-specific limits/flow-label, `FwMark`, `Flags`.
- **Dependencies:** Base device; tunnel-mode-specific interpretation.
- **Integration role:** Single introspection surface for GRE/IPIP/SIT/VTI-like setups.
- **Risks/study notes:** Field meaning varies by tunnel mode; clients must branch on `Mode`.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Infiniband.xml`
- **Purpose:** Infiniband device extension.
- **Important symbols/config:** Deprecated `HwAddress`, `Carrier`.
- **Dependencies:** Base device replacements (`HwAddress`, `InterfaceFlags`).
- **Integration role:** Legacy compatibility.
- **Risks/study notes:** Avoid deprecated link-status/hwaddr fields in new code.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Ipvlan.xml`
- **Purpose:** IPVLAN extension.
- **Important symbols/config:** Since 1.52: `Parent`, `Vepa`, `Mode` (`l2`/`l3`/`l3s`), `Private`.
- **Dependencies:** Parent link and kernel IPVLAN mode.
- **Integration role:** Runtime visibility into isolation/forwarding mode.
- **Risks/study notes:** Strictly versioned; mode is string-typed, validate against known set.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Loopback.xml`
- **Purpose:** Marker interface for loopback device type.
- **Important symbols/config:** No methods/properties.
- **Dependencies:** Base `Device` carries all state.
- **Integration role:** Type discrimination only.
- **Risks/study notes:** Consumers should not expect subtype data.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Lowpan.xml`
- **Purpose:** 6LoWPAN extension.
- **Important symbols/config:** Deprecated `HwAddress`; `Parent` object path.
- **Dependencies:** Base `Device.HwAddress`, parent lower-layer interface.
- **Integration role:** Links lowpan virtual interface to its parent.
- **Risks/study notes:** Legacy `HwAddress` deprecation applies.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Macsec.xml`
- **Purpose:** MACsec secure Ethernet extension.
- **Important symbols/config:** Parent, SCI, cipher/ICV/window, SA and validation mode, TX/RX protection toggles (`Encrypt`, `Protect`, `ReplayProtect`, etc.).
- **Dependencies:** Base device plus MACsec kernel/driver state.
- **Integration role:** Security posture introspection for managed MACsec links.
- **Risks/study notes:** Mixed numeric/string enums require careful decoding; security-sensitive defaults matter.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Macvlan.xml`
- **Purpose:** MACVLAN/MACVTAP extension.
- **Important symbols/config:** `Parent`, `Mode`, `NoPromisc`, `Tap`.
- **Dependencies:** Parent interface and kernel mode.
- **Integration role:** Exposes virtual L2 behavior selected by profile.
- **Risks/study notes:** `Mode` string parsing and promisc semantics impact connectivity/debugging.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Modem.xml`
- **Purpose:** Mobile modem extension.
- **Important symbols/config:** Capability bitfields, and since 1.20 identifiers/network context (`DeviceId`, `OperatorCode`, `Apn`).
- **Dependencies:** Modem backend (ModemManager) and base device.
- **Integration role:** Supplies radio-family and currently attached network metadata.
- **Risks/study notes:** Values can be blank/disconnected-state; capability switching may require firmware reload.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.OlpcMesh.xml`
- **Purpose:** OLPC mesh extension.
- **Important symbols/config:** Deprecated `HwAddress`, plus `Companion`, `ActiveChannel`.
- **Dependencies:** Companion device object path.
- **Integration role:** Legacy mesh-specific runtime info.
- **Risks/study notes:** Niche/legacy surface; deprecation patterns apply.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.OvsBridge.xml`
- **Purpose:** Open vSwitch bridge extension.
- **Important symbols/config:** Deprecated `Slaves` (since 1.14 note).
- **Dependencies:** Base `Ports` replacement (since 1.34).
- **Integration role:** Compatibility layer for older OVS clients.
- **Risks/study notes:** Prefer base controller-port model.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.OvsInterface.xml`
- **Purpose:** OVS internal interface type marker.
- **Important symbols/config:** Empty interface.
- **Dependencies:** Base `Device` only.
- **Integration role:** Type discrimination for OVS internal links.
- **Risks/study notes:** No subtype payload.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.OvsPort.xml`
- **Purpose:** OVS port extension.
- **Important symbols/config:** Deprecated `Slaves`.
- **Dependencies:** Base `Ports` replacement.
- **Integration role:** Legacy representation of attached interfaces.
- **Risks/study notes:** Modern consumers should migrate off `Slaves`.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Ppp.xml`
- **Purpose:** PPP device type marker.
- **Important symbols/config:** Empty interface.
- **Dependencies:** Base `Device` state.
- **Integration role:** Distinguishes PPP-backed devices.
- **Risks/study notes:** No PPP-specific runtime fields here.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Statistics.xml`
- **Purpose:** Traffic counter interface.
- **Important symbols/config:** Writable `RefreshRateMs`; counters `TxBytes`/`RxBytes` (`t` uint64).
- **Dependencies:** Attached to device objects.
- **Integration role:** Lightweight telemetry without pulling kernel stats directly.
- **Risks/study notes:** Refresh is best-effort when counters change; 0 means no guaranteed cadence.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Team.xml`
- **Purpose:** Team controller extension.
- **Important symbols/config:** Deprecated `HwAddress`, `Carrier`, `Slaves`; active `Config` JSON string.
- **Dependencies:** Base `Ports`/`HwAddress` replacements; teamd-style config.
- **Integration role:** Legacy plus operational team config exposure.
- **Risks/study notes:** `Config` is stringified JSON (parse required); old fields should be avoided.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Tun.xml`
- **Purpose:** TUN/TAP userspace tunnel extension.
- **Important symbols/config:** Ownership (`Owner`,`Group`), mode, flags (`NoPi`,`VnetHdr`,`MultiQueue`), deprecated `HwAddress`.
- **Dependencies:** Kernel TUN/TAP interface properties.
- **Integration role:** Introspection for tap/tun runtime behavior and permissions.
- **Risks/study notes:** Owner/group `-1` sentinel; flags influence userspace packet format expectations.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Veth.xml`
- **Purpose:** veth pair extension.
- **Important symbols/config:** `Peer` object path.
- **Dependencies:** Paired virtual ethernet device.
- **Integration role:** Links one endpoint to the other for namespace/container flows.
- **Risks/study notes:** Peer may disappear with namespace/lifecycle changes.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Vlan.xml`
- **Purpose:** VLAN device extension.
- **Important symbols/config:** Deprecated `HwAddress`/`Carrier`; `Parent`; `VlanId`.
- **Dependencies:** Parent device and base replacements.
- **Integration role:** Encodes VLAN topology and tag id.
- **Risks/study notes:** Carrier semantics should come from base `InterfaceFlags`.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Vrf.xml`
- **Purpose:** VRF device extension.
- **Important symbols/config:** `Table` routing table id.
- **Dependencies:** Kernel VRF support.
- **Integration role:** Exposes routing-domain mapping.
- **Risks/study notes:** Table ID collisions/misconfig are external but visible here.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Vxlan.xml`
- **Purpose:** VXLAN extension with full dataplane parameters.
- **Important symbols/config:** Parent/deprecated `HwAddress`, VNI, multicast/local endpoints, QoS, learning/aging/limit, ports, proxy/rsc/l2miss/l3miss.
- **Dependencies:** Kernel VXLAN behavior and base device.
- **Integration role:** Runtime mirror of VXLAN forwarding and encapsulation config.
- **Risks/study notes:** Large parameter set; defaults vary by platform/profile and can affect overlay reachability.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.WiMax.xml`
- **Purpose:** Deprecated WiMAX device API (no longer supported since NM 1.2).
- **Important symbols/config:** Methods/signals for NSP discovery; radio metrics and active NSP.
- **Dependencies:** WiMAX NSP objects.
- **Integration role:** Backward ABI compatibility.
- **Risks/study notes:** Marked unused; should not be target for new integrations.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.WifiP2P.xml`
- **Purpose:** Wi-Fi Direct (P2P) device control/introspection.
- **Important symbols/config:** `Peers`, discovery control (`StartFind`/`StopFind` with timeout option), `PeerAdded/PeerRemoved`; deprecated subtype `HwAddress`; C name override.
- **Dependencies:** Peer objects (`WifiP2PPeer`), base device.
- **Integration role:** Active peer discovery and event stream for P2P UX/workflows.
- **Risks/study notes:** Discovery is stateful/time-bounded; handle peer churn via signals.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.WireGuard.xml`
- **Purpose:** WireGuard runtime parameters.
- **Important symbols/config:** `PublicKey` (`ay` + `ForceGVariant`), `ListenPort`, `FwMark`.
- **Dependencies:** Kernel wireguard interface and base device.
- **Integration role:** Exposes cryptographic identity and routing mark for active WG interface.
- **Risks/study notes:** `PublicKey` is binary bytes; not plain string.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Wired.xml`
- **Purpose:** Ethernet device extension.
- **Important symbols/config:** Deprecated active `HwAddress`; `PermHwAddress`, `Speed`, `S390Subchannels`, deprecated `Carrier`; C name override.
- **Dependencies:** Base device and platform-specific link metadata.
- **Integration role:** Wired-specific hardware/runtime attributes.
- **Risks/study notes:** Use base `HwAddress`/`InterfaceFlags` for modern code.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Wireless.xml`
- **Purpose:** Wi-Fi station device API.
- **Important symbols/config:** AP list methods (`GetAccessPoints` deprecated, `GetAllAccessPoints`), `RequestScan(options)`, link properties (`Mode`, `Bitrate`, `ActiveAccessPoint`, `WirelessCapabilities`, `LastScan`), AP add/remove signals.
- **Dependencies:** AccessPoint objects, base device.
- **Integration role:** Main Wi-Fi scanning and association introspection/control plane.
- **Risks/study notes:** Hidden SSIDs require `GetAllAccessPoints`; use property-change/signal flow for scan completion.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.Wpan.xml`
- **Purpose:** IEEE 802.15.4 WPAN extension.
- **Important symbols/config:** Deprecated subtype `HwAddress`.
- **Dependencies:** Base device `HwAddress`.
- **Integration role:** Minimal legacy subtype marker.
- **Risks/study notes:** No WPAN-specific runtime fields besides deprecated address.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Device.xml`
- **Purpose:** Core per-device D-Bus contract across all device types.
- **Important symbols/config:** Identity/driver/firmware fields; lifecycle (`State`, `StateReason`, `StateChanged`); config refs (`Ip4/Ip6/Dhcp*`); control methods (`Reapply`, `GetAppliedConnection`, `Disconnect`, `Delete`, `SetManaged`); policy flags (`Managed` deprecated in favor of `SetManaged`), `Autoconnect`; topology (`Ports`, `AvailableConnections`), telemetry (`Mtu`, `Metered`, `LldpNeighbors`, connectivity).
- **Dependencies:** ActiveConnection, IP/DHCP objects, settings profile structures (`a{sa{sv}}`), enums for states/reasons/flags.
- **Integration role:** Primary device management API and pivot for most other interfaces.
- **Risks/study notes:** Heavy deprecation/versioning surface; several fields valid only in activated state; concurrent updates require `version_id` discipline.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.DnsManager.xml`
- **Purpose:** DNS subsystem state exposure.
- **Important symbols/config:** `Mode`, `RcManager`, structured `Configuration` (`aa{sv}` with nameservers/priority/interface/vpn).
- **Dependencies:** NM DNS plugin/resolvconf backend.
- **Integration role:** Read-only DNS decision/output view for diagnostics and UI.
- **Risks/study notes:** Dictionary schema is semi-structured; optional keys must be handled robustly.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.IP4Config.xml`
- **Purpose:** IPv4 applied configuration object.
- **Important symbols/config:** Modern rich data (`AddressData`, `RouteData`, `NameserverData`, `WinsServerData`) and deprecated packed numeric arrays (`Addresses`, `Routes`, `Nameservers`, `WinsServers`); DNS metadata (`Domains`, `Searches`, `DnsOptions`, `DnsPriority`).
- **Dependencies:** Referenced by device/active connection.
- **Integration role:** Canonical source for effective IPv4 addresses/routes/DNS.
- **Risks/study notes:** Prefer `*Data` variants over deprecated byte-order arrays.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.IP6Config.xml`
- **Purpose:** IPv6 applied configuration object.
- **Important symbols/config:** `AddressData`/`RouteData` modern schema, deprecated tuple arrays, `Nameservers` uses `aay` with `ForceGVariant`, plus DNS search/options/priority.
- **Dependencies:** Device/active connection IP6 references.
- **Integration role:** Canonical IPv6 runtime config contract.
- **Risks/study notes:** Nameserver encoding nuance (`aay`) can break naive string bindings.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.PPP.xml`
- **Purpose:** Helper interface used by PPP plugins.
- **Important symbols/config:** Methods for secrets request and pushing IP/state/ifindex (`NeedSecrets`, `SetIp4Config`, `SetIp6Config`, `SetState`, `SetIfindex`); C name annotation.
- **Dependencies:** PPP plugin process and NM daemon interaction.
- **Integration role:** Narrow IPC bridge for PPP session orchestration.
- **Risks/study notes:** Method semantics imply ordered lifecycle; partial updates can desync plugin/NM state.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.SecretAgent.xml`
- **Purpose:** Private interface that secret agents must implement.
- **Important symbols/config:** Async methods (`GetSecrets`, `CancelGetSecrets`, `SaveSecrets`, `DeleteSecrets`) with GLib symbol annotations; complex settings payloads (`a{sa{sv}}`) and hint/flag flow.
- **Dependencies:** AgentManager registration, NM secret policy, user-session agent process.
- **Integration role:** Main credential retrieval/persistence path between NM and UI agents.
- **Risks/study notes:** Async cancellation correctness is critical; agent-owned secret persistence expectations are explicit.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Settings.Connection.xml`
- **Purpose:** Single connection profile management API.
- **Important symbols/config:** CRUD/IO (`Update`, `UpdateUnsaved`, `Save`, `Delete`, `GetSettings`, `GetSecrets`, `ClearSecrets`), extensible `Update2(flags,args,result)`, lifecycle signals (`Updated`, `Removed`), profile state props (`Unsaved`, `Flags`, `Filename`).
- **Dependencies:** Settings manager, secret agent pipeline, profile plugin backend.
- **Integration role:** Per-profile control point used by editors and automation tools.
- **Risks/study notes:** `Update2` flags/args are strict (unknowns fail); concurrency protection via `version-id` arg.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.Settings.xml`
- **Purpose:** Global profile manager interface.
- **Important symbols/config:** Listing/lookup/add/reload/hostname methods; modern `AddConnection2`; properties (`Connections`, `Hostname`, `CanModify`, `VersionId`); signals (`NewConnection`, `ConnectionRemoved`).
- **Dependencies:** Underlying settings plugins and file-backed profile store.
- **Integration role:** Entry point for profile inventory and persistence operations.
- **Risks/study notes:** `LoadConnections` status semantics had historical caveat; callers should inspect method errors and failure list.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.VPN.Connection.xml`
- **Purpose:** Active VPN connection runtime state.
- **Important symbols/config:** `VpnState`, `Banner`, `VpnStateChanged`.
- **Dependencies:** Extends active-connection model for VPN-specific status.
- **Integration role:** UI/automation hook for VPN state transitions and user banners.
- **Risks/study notes:** Reason codes share active-connection reason enum; must map correctly.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.VPN.Plugin.xml`
- **Purpose:** Interface implemented by VPN service plugins for NM.
- **Important symbols/config:** Connect/disconnect/secrets/config methods, interactive secrets flow (`SecretsRequired` + `NewSecrets`), state/failure signaling, GLib symbol annotations.
- **Dependencies:** NM daemon plugin host, secret agents/frontends, IP config dictionaries.
- **Integration role:** Core plugin protocol for establishing and maintaining VPN tunnels.
- **Risks/study notes:** Ordering constraints (`SetConfig` before `SetIp4/6Config`); interactive vs non-interactive connect semantics must be respected.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.WiMax.Nsp.xml`
- **Purpose:** Deprecated WiMAX NSP object.
- **Important symbols/config:** `Name`, `SignalQuality`, `NetworkType`.
- **Dependencies:** WiMAX device APIs.
- **Integration role:** Legacy compatibility for obsolete WiMAX stack.
- **Risks/study notes:** Interface marked unused since WiMAX removal.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.WifiP2PPeer.xml`
- **Purpose:** Wi-Fi P2P peer metadata object.
- **Important symbols/config:** Identity/vendor fields, `Flags`, `WfdIEs`, address/strength/timestamp; note about old pre-1.24 `Groups` property name not to reuse.
- **Dependencies:** Surfaced via `Device.WifiP2P.Peers`.
- **Integration role:** Peer discovery payload for Wi-Fi Direct UIs and connection logic.
- **Risks/study notes:** Backward-compat note signals historical ABI pitfall around property naming.

## `sources/base-system/networkmanager/introspection/org.freedesktop.NetworkManager.xml`
- **Purpose:** Top-level NetworkManager daemon API.
- **Important symbols/config:** Device enumeration/lookup, activation APIs (`ActivateConnection`, `AddAndActivateConnection*`, `DeactivateConnection`), daemon control (`Reload`, `Sleep`, `Enable`), logging/permissions/connectivity, checkpoint APIs, extensive global properties (radios, active connections, state/connectivity, DNS config, version/capabilities), device add/remove and state signals.
- **Dependencies:** Nearly all other interfaces (Device, ActiveConnection, Settings, Checkpoint, VPN, DNS).
- **Integration role:** Root orchestration surface for clients, shells, and automation.
- **Risks/study notes:** High policy impact methods require permission handling; many options/flags are extensible and should be future-proof parsed.

