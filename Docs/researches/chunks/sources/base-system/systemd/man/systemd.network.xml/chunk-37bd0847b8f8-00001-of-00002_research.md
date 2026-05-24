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

