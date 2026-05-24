# Research: sources/base-system/systemd/man/systemd.network.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/man/systemd.network.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/man/systemd.network.xml/chunk-37bd0847b8f8-00001-of-00002_research.md` |
| 2 | 262144-331806 | `Docs/researches/chunks/sources/base-system/systemd/man/systemd.network.xml/chunk-37bd0847b8f8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-37bd0847b8f8-00001-of-00002`

## `systemd.network.xml` (CHUNK `37bd0847b8f8-00001-of-00002`) — Research Notes

### Purpose
- DocBook manpage source for `systemd.network(5)`; defines `.network` file semantics used by `systemd-networkd`.
- This chunk covers core file loading/matching behavior and most major section directives for link setup, addressing, routing, DHCP(v4/v6), RA client/server, bridge, CAN, LLDP, tc/qdisc, and related policy controls.
- It is normative operator-facing configuration documentation, not runtime logic.

### Important symbols / configuration model
- **Discovery & precedence**: `.network` files loaded from `/usr/lib`, `/usr/local/lib`, `/run`, `/etc`; merged alphanumerically; same-name override rules; masking via empty file or `/dev/null`; drop-ins `foo.network.d/*.conf`.
- **Match model**: `[Match]` is conjunctive (all conditions must match); first matching file wins; unmanaged devices via `ID_NET_MANAGED_BY` gating.
- **Core sections in this chunk**:
  - Link lifecycle/admin state: `[Link]` (`ActivationPolicy=`, `RequiredForOnline=`, `Unmanaged=`, carrier behavior).
  - Interface network behavior: `[Network]` (`DHCP=`, `IPv6AcceptRA=`, `IPv6SendRA=`, `IPMasquerade=`, forwarding, DNS domain routing, link-local policy).
  - Addressing/routing primitives: `[Address]`, `[Route]`, `[RoutingPolicyRule]`, `[NextHop]`, `[Neighbor]`.
  - Dynamic config clients/servers: `[DHCPv4]`, `[DHCPv6]`, `[DHCPPrefixDelegation]`, `[DHCPRelay]`, `[DHCPServer]`, `[DHCPServerStaticLease]`.
  - IPv6 RA processing/advertising: `[IPv6AcceptRA]`, `[IPv6SendRA]`, `[IPv6Prefix]`, `[IPv6RoutePrefix]`, `[IPv6PREF64Prefix]`.
  - L2/L3 feature sections: `[Bridge]`, `[BridgeFDB]`, `[BridgeMDB]`, `[LLDP]`, `[CAN]`, `[IPoIB]`, `[QDisc]`, `[NetworkEmulator]` (partial at chunk end).
- **Cross-section inheritance/implications** (high impact):
  - `ActivationPolicy` influences `RequiredForOnline` and `IgnoreCarrierLoss`.
  - `IPMasquerade` may imply forwarding changes.
  - `BindCarrier` forces `ActivationPolicy=bound`.
  - `Anonymize=yes` in DHCPv4 silently overrides/ignores multiple DHCP options.
  - Multiple places support “empty string resets list” behavior.

### Dependencies and external references
- Heavy `xi:include` reuse from:
  - `systemd.link.xml`, `systemd.netdev.xml`, `tc.xml`, `version-info.xml`, `standard-conf.xml`.
- Ties into other systemd components:
  - `systemd-networkd(8)`, `networkd.conf(5)`, `networkctl(1)`,
  - `systemd-networkd-wait-online.service(8)`,
  - `systemd-resolved.service(8)`,
  - `systemd-timesyncd.service(8)`.
- Kernel/userland dependencies:
  - netlink/sysctls (`net.ipv4.*`, `net.ipv6.*`, MPLS, bridge flags, CAN params).
  - nftables (`NFTSet=`), NetLabel/SELinux (`NetLabel=`), iproute2 semantics.
  - RFC-linked behavior (DHCP/RA/SLAAC/DNS/DNR/NAT64/PD, etc.).

### Integration role in repository/system
- Acts as the central contract between administrators/distributions and `networkd` behavior.
- Encodes default behaviors, precedence rules, and interoperability with resolver/time sync/firewall/security labeling.
- Critical for generated configs and distro defaults because “first match wins” plus file ordering determines effective network behavior.

### Risks / pitfalls
- **Ordering risk**: alphanumeric first-match behavior can silently shadow intended configs.
- **Ownership conflicts**: `ID_NET_MANAGED_BY` and `Unmanaged=` can exclude interfaces unexpectedly.
- **Implicit defaults**: many options derive defaults from other options; easy to misread effective state.
- **Online-state confusion**: `RequiredForOnline` + `ActivationPolicy` + dynamic protocols can cause `wait-online` hangs/timeouts.
- **Security/privacy tradeoffs**:
  - `Anonymize`, LLDP emit, DNS domain routing/search, DHCP option propagation can leak metadata or change trust boundaries.
  - `NetLabel`/`NFTSet` failures are ignored in places, risking policy drift.
- **Kernel capability assumptions**: some features require modules/sysctls pre-enabled (e.g., MPLS), or are interface-type constrained.

### Study notes (next pass targets)
- Map all documented implication chains into a dependency table (especially `IPv6AcceptRA`, forwarding, masquerade, wait-online behavior).
- Verify how chunk 2 completes `[NetworkEmulator]` and whether additional sections alter defaults established here.
- Cross-check included fragments (`systemd.link.xml`, `tc.xml`) to avoid missing directive definitions referenced only by `xi:include`.

### Chunk 2: `chunk-37bd0847b8f8-00002-of-00002`

### `sources/base-system/systemd/man/systemd.network.xml` (chunk `37bd0847b8f8-00002-of-00002`)

**Purpose**
- This chunk documents advanced `systemd.network` sections, mainly Linux traffic control (`qdisc`/class) options, plus bridge VLAN port config, ModemManager-backed mobile network settings, and end-user examples.
- It serves as a schema-like reference for `.network` file keys, value types/ranges, defaults, and availability by systemd version (`version-info.xml` markers like `v245`, `v250`, `v260`).

**Important symbols / configuration surfaces**
- Qdisc sections with per-discipline knobs: `TokenBucketFilter`, `PIE`, `FlowQueuePIE`, `StochasticFairBlue`, `StochasticFairnessQueueing`, `BFIFO`, `PFIFO`, `PFIFOHeadDrop`, `PFIFOFast`, `CAKE`, `ControlledDelay`, `FairQueueingControlledDelay`, `FairQueueing`, `HeavyHitterFilter`, `QuickFairQueueing`, plus class sections like `DeficitRoundRobinSchedulerClass`, `HierarchyTokenBucketClass`, `QuickFairQueueingClass`.
- Common tc linkage via xi-includes: `qdisc-parent`, `qdisc-handle`, `tclass-parent`, `tclass-classid` (from `tc.xml`).
- CAKE is the richest block: `Bandwidth`, `AutoRateIngress`, `OverheadBytes`, `MPUBytes`, `CompensationMode`, `FlowIsolationMode`, `NAT`, `PriorityQueueingPreset`, `FirewallMark`, `Wash`, `SplitGSO`, `RTTSec`, `AckFilter`.
- Bridge VLAN management: `[BridgeVLAN]` with `VLAN=`, `EgressUntagged=`, `PVID=` and explicit note that unmanaged VLAN IDs are removed when this section is used.
- Mobile modem integration: `[MobileNetwork]` keys such as `APN`, auth methods, `User`/`Password`, `IPFamily`, roaming, `PIN`, `OperatorId`, `RouteMetric`, `UseGateway`.
- Examples section provides canonical multi-file setups (static, DHCP, DHCPv6-PD, DHCPv4 6RD, bridge, bridge VLANs, tunnels, bond, VRF, MACVTAP, XFRM, cellular).

**Dependencies and external coupling**
- Strong dependency on Linux kernel traffic control capabilities and qdisc/class support; many defaults defer to “kernel’s default”.
- XML composition depends on `tc.xml` and `version-info.xml` includes.
- Mobile networking depends on ModemManager and its semantics.
- Bridge VLAN behavior depends on bridge `VLANFiltering=` in `systemd.netdev`.
- Cross-references to `tc-cake(8)` and systemd manpages define expected runtime behavior outside this file.

**Integration role in the repo/system**
- Acts as authoritative user-facing contract for `systemd-networkd` `.network` syntax and behavior.
- Encodes feature chronology (via version tags), useful for compatibility checks against target systemd versions.
- Complements runtime code by explaining units, ranges, and defaulting behavior used by parser/validator paths.

**Risks / gotchas**
- Defaulting to kernel behavior means outcomes can vary by kernel version/config.
- Unit bases differ: rates commonly base-1000 (`K/M/G` bits), sizes often base-1024 (`K/M/G` bytes); easy misconfiguration risk.
- Several list settings are additive but can be reset by assigning empty string; unintended clearing is possible.
- `[BridgeVLAN]` can remove existing VLAN IDs not declared in the file, conflicting with external network tooling.
- Mobile credentials (`User`, `Password`, `PIN`) are plain config values, raising secret-handling concerns.
- Some options require preconditions not auto-managed (example: `sch_teql` module with `max_equalizers` before networkd start).

**Study notes**
- This is the tail chunk of the manpage: mostly advanced shaping/queueing plus operational examples.
- Repeated pattern: “unset -> kernel default”; for deterministic deployments, explicitly set critical queueing parameters.
- Version tags are important for portability audits (`v245`..`v260` appear frequently here).
- Examples provide practical composition patterns across `.network`/`.netdev` files and are good regression fixtures for parser behavior.
