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
