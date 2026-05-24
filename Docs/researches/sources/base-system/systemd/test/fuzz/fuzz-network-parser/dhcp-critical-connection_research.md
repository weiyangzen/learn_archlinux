# Research: sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-critical-connection

Source group: `group-008930-65813d96cff4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: `group-008930-65813d96cff4`

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/active-slave`
- Purpose: Valid seed for bond-slave parsing with `ActiveSlave=true`.
- Important symbols/config: `[Network] Bond=bond199`, `ActiveSlave=true`.
- Dependencies/integration: Depends on a separate bond netdev/network object named `bond199`.
- Risks/study notes: Exercises boolean parsing and bond-member role semantics.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/address-link-section`
- Purpose: Tests `[Link]` parsing inside a `.network`-style file.
- Important symbols/config: `[Link] MACAddress=00:01:02:aa:bb:cc`.
- Dependencies/integration: Interacts with link-match logic (`[Match] Name=dummy98`).
- Risks/study notes: Valid MAC parsing path; useful contrast with malformed MAC fuzz cases.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/address-section`
- Purpose: Multi-`[Address]` block parsing test.
- Important symbols/config: IPv4 CIDR, `Peer=...`, per-address `Label=32/33`.
- Dependencies/integration: Address list accumulation in parser/state model.
- Risks/study notes: Repeated sections can expose overwrite vs append bugs.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/address-section-misc`
- Purpose: Mixed IPv4/IPv6 address option parsing.
- Important symbols/config: `PreferredLifetime=0`, `Scope=link`, IPv6 CIDR.
- Dependencies/integration: Lifetime/scope normalization plus dual-stack address handling.
- Risks/study notes: Boundary value (`0` lifetime) and enum parsing (`Scope=link`).

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/bond199`
- Purpose: Minimal match-only seed.
- Important symbols/config: `[Match] Name=bond199`.
- Dependencies/integration: Likely companion file for bond member tests.
- Risks/study notes: Ensures parser accepts sparse config without required-network keys.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/bridge-slave-interface-1`
- Purpose: Bridge-port option parsing coverage.
- Important symbols/config: `[Network] Bridge=bridge99`; `[Bridge] Cost`, `HairPin`, `Isolated`, `FastLeave`, `UnicastFlood`, `MulticastToUnicast`.
- Dependencies/integration: Requires bridge interface `bridge99`.
- Risks/study notes: Multiple booleans + spacing variant (`HairPin = true`) tests tolerant key parsing.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/bridge-slave-interface-2`
- Purpose: Minimal bridge slave attachment test.
- Important symbols/config: `[Network] Bridge=bridge99`.
- Dependencies/integration: Shares bridge target with other bridge seeds.
- Risks/study notes: Baseline for comparison against richer bridge-port config.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/bridge99`
- Purpose: Bridge interface L3 setup parsing.
- Important symbols/config: Static `Address`, `Gateway`.
- Dependencies/integration: Parent for bridge-slave test files.
- Risks/study notes: Confirms gateway/address acceptance on bridge device.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/configure-no-carrier`
- Purpose: Link-independent config application path.
- Important symbols/config: `ConfigureWithoutCarrier=true`.
- Dependencies/integration: Affects activation sequencing behavior.
- Risks/study notes: Important for race/state handling when carrier is absent.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client`
- Purpose: Basic DHCP client enablement.
- Important symbols/config: `DHCP=yes`.
- Dependencies/integration: Triggers DHCPv4/v6 default client config paths.
- Risks/study notes: Baseline for DHCP-specific option files.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-anonymize`
- Purpose: DHCP privacy/anonymization option parsing.
- Important symbols/config: `Anonymize=true`, hostname flags, `ClientIdentifier=mac`, `VendorClassIdentifier`.
- Dependencies/integration: `[DHCP]` section bound to `DHCP=ipv4`.
- Risks/study notes: Cross-field consistency (anonymize vs hostname send/use) is a likely validation edge.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-ipv4-no-ipv6`
- Purpose: IPv4 DHCP with RA disabled.
- Important symbols/config: `DHCP=ipv4`, `IPv6AcceptRA=false`.
- Dependencies/integration: Tests protocol-mode gating logic.
- Risks/study notes: Verifies explicit disabling of unrelated autoconf path.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-ipv4-only`
- Purpose: Pure IPv4 DHCP mode parse.
- Important symbols/config: `DHCP=ipv4`.
- Dependencies/integration: Should avoid DHCPv6-specific option parsing.
- Risks/study notes: Good mode-selection baseline.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-ipv6-only`
- Purpose: Pure IPv6 DHCP mode parse.
- Important symbols/config: `DHCP=ipv6`.
- Dependencies/integration: Should route to DHCPv6 client settings.
- Risks/study notes: Ensures v4/v6 code path separation.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-listen-port`
- Purpose: Non-default DHCP client socket port parsing.
- Important symbols/config: `[DHCP] ListenPort=5555`.
- Dependencies/integration: Applies only when DHCP client is enabled.
- Risks/study notes: Port-range validation path coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-route-metric`
- Purpose: DHCP-learned route preference parsing.
- Important symbols/config: `UseRoutes=true`, `RouteMetric=24`.
- Dependencies/integration: DHCP route install logic.
- Risks/study notes: Metric integer bounds/override semantics.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-route-table`
- Purpose: DHCP route table override parsing.
- Important symbols/config: `RouteTable=12`.
- Dependencies/integration: Route policy/table integration from DHCP.
- Risks/study notes: Table-id validation and default-table interaction.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-client-tz-router`
- Purpose: Network-level DHCP behavior toggles parse.
- Important symbols/config: `UseRoutes=true`, `UseTimezone=true` in `[Network]`.
- Dependencies/integration: Tests keys accepted at `[Network]` scope instead of `[DHCP]`.
- Risks/study notes: Scope-sensitive key handling is a common parser bug area.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-critical-connection`
- Purpose: Legacy/compat DHCP criticality option parsing.
- Important symbols/config: `[DHCP] CriticalConnection=true`.
- Dependencies/integration: Connection management failover/teardown behavior.
- Risks/study notes: Potential deprecated/alias key handling coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-option`
- Purpose: DHCP option encoder parser robustness.
- Important symbols/config: `SendOption=...`, `SendVendorOption=...` with escaped `\U`.
- Dependencies/integration: DHCPv4 and DHCPv6 option parsing share common codec patterns.
- Risks/study notes: Malformed/edge escape sequences can trigger decode bugs.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-server`
- Purpose: Basic embedded DHCP server settings parse.
- Important symbols/config: `DHCPServer=yes`, pool offsets/sizes, `DNS`, `NTP`.
- Dependencies/integration: Requires static server address on interface.
- Risks/study notes: Pool bounds relative to subnet are key validation surface.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-server-static-lease`
- Purpose: Static lease list parsing (including partially invalid entries).
- Important symbols/config: Multiple `[DHCPServerStaticLease]` blocks with/without `MACAddress`, differing hostnames.
- Dependencies/integration: DHCP server + NAT/forwarding toggles (`IPMasquerade`, `IPForward`).
- Risks/study notes: Duplicate MAC, missing mandatory fields, and hostname validation are intentional stress points.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-server-tz-router`
- Purpose: DHCP server router/timezone option parsing.
- Important symbols/config: `EmitRouter=yes`, `Timezone=Europe/Berlin`.
- Dependencies/integration: DHCPv4 server option advertisement logic.
- Risks/study notes: Timezone string validation and option emission toggles.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-server-veth-peer`
- Purpose: Multi-address interface seed (IPv6 + IPv4).
- Important symbols/config: `Address=2600::1`, `Address=192.168.5.1/24`.
- Dependencies/integration: Often used by DHCP server tests as dual-stack base.
- Risks/study notes: Repeated key semantics and address family mixing.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcp-v4-server-veth-peer`
- Purpose: Multiple IPv4 address entries parse.
- Important symbols/config: Two `Address=` lines without CIDR.
- Dependencies/integration: Input normalization/default prefix handling.
- Risks/study notes: Ambiguous host-address format may probe implicit netmask logic.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcpv4-client-settings`
- Purpose: DHCPv4 client detailed settings parse.
- Important symbols/config: MTU/routes/hostname/client-id/vendor-class keys.
- Dependencies/integration: Similar to anonymize file, minus anonymization.
- Risks/study notes: Ensures normal (non-anonymous) option set parsing remains stable.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dhcpv6-rapid-commit`
- Purpose: DHCPv6 rapid-commit toggle parse.
- Important symbols/config: `[DHCP] RapidCommit=false` with `DHCP=ipv6`.
- Dependencies/integration: DHCPv6 transaction behavior config.
- Risks/study notes: Boolean option in protocol-specific context.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/dns-trust-dup-anchor`
- Purpose: DNSSEC negative trust anchor list dedup/parse.
- Important symbols/config: `DNSSECNegativeTrustAnchors=i i`.
- Dependencies/integration: Domain-list tokenizer and dedup logic.
- Risks/study notes: Duplicate token handling and whitespace splitting.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/emit-lldp`
- Purpose: LLDP transmit setting parse.
- Important symbols/config: `EmitLLDP=yes`.
- Dependencies/integration: Link discovery/advertisement subsystem integration.
- Risks/study notes: Straight boolean seed for LLDP emitter path.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/fibrule-port-range`
- Purpose: Routing policy rule with port ranges.
- Important symbols/config: `SourcePort=1123-1150`, `DestinationPort=3224-3290`, `IPProtocol=tcp`.
- Dependencies/integration: `[RoutingPolicyRule]` parser and tc/netlink rule serializer.
- Risks/study notes: Range parsing + required protocol coupling is important.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/github-10639`
- Purpose: Regression seed for malformed section/key syntax.
- Important symbols/config: Invalid prefix length (`/2424`), truncated section `[Rou]`.
- Dependencies/integration: Error recovery across malformed sections.
- Risks/study notes: Must reject bad CIDR safely and continue/abort deterministically.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/github-13938`
- Purpose: Regression for corrupted lifetime field parsing.
- Important symbols/config: `LifetimeSec=infini:ty\0ValidLifetimeSec=infinity`.
- Dependencies/integration: Time-span parser with embedded NUL/concatenated keys.
- Risks/study notes: NUL-handling and token boundary robustness.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/github-15885`
- Purpose: Regression for DHCP option type/value validation.
- Important symbols/config: `SendOption` with empty payloads across `string`, integer, IPv4/IPv6 types.
- Dependencies/integration: DHCP option type parser and per-type value decoder.
- Risks/study notes: Empty-value behavior can cause crashes or mis-serialization.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/github-15951`
- Purpose: Regression for unusual DHCP server option key.
- Important symbols/config: `[DHCPServer] POP3Servers=1.8.5.0`.
- Dependencies/integration: DHCP server option-name acceptance/whitelist.
- Risks/study notes: Unknown/legacy option mapping path coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/gretap`
- Purpose: Tunnel reference parsing (GRETAP).
- Important symbols/config: `Tunnel=gretap99`.
- Dependencies/integration: Requires matching netdev tunnel object.
- Risks/study notes: Name resolution and tunnel-type compatibility checks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/gretun`
- Purpose: GRE tunnel attachment parse.
- Important symbols/config: `Tunnel=gretun99`.
- Dependencies/integration: Tunnel object lookup.
- Risks/study notes: Baseline for GRE type variations.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ip6gretap`
- Purpose: IPv6 GRETAP reference parse.
- Important symbols/config: `Tunnel=ip6gretap99`.
- Dependencies/integration: IPv6 tunnel type resolution.
- Risks/study notes: Family/type correctness in named tunnel linking.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ip6tnl`
- Purpose: IPv6 tunnel reference parse.
- Important symbols/config: `Tunnel=ip6tnl99`.
- Dependencies/integration: Netdev tunnel object binding.
- Risks/study notes: Simple seed for tunnel parser path.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ipip`
- Purpose: IPIP tunnel reference parse.
- Important symbols/config: `Tunnel=ipiptun99`.
- Dependencies/integration: IPv4-in-IPv4 tunnel linkage.
- Risks/study notes: Complements other tunnel type seeds.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ipv6-address-label`
- Purpose: IPv6 address label policy parsing.
- Important symbols/config: `[IPv6AddressLabel] Label=4444`, `Prefix=.../64`.
- Dependencies/integration: Address selection policy table.
- Risks/study notes: Prefix parser + label range validation.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ipv6-prefix`
- Purpose: Prefix delegation/config parse with lifetimes.
- Important symbols/config: `IPv6PrefixDelegation=yes`, `[IPv6Prefix] Prefix`, `PreferredLifetimeSec`, `ValidLifetimeSec`.
- Dependencies/integration: RA/DHCPv6 prefix handling pipeline.
- Risks/study notes: Lifetime ordering/validity checks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ipv6-prefix-veth`
- Purpose: RA acceptance baseline.
- Important symbols/config: `IPv6AcceptRA=true`.
- Dependencies/integration: Enables IPv6 autoconfiguration paths.
- Risks/study notes: Minimal toggle seed.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/ipvlan`
- Purpose: IPVLAN link attachment parse.
- Important symbols/config: `IPVLAN=ipvlan99`.
- Dependencies/integration: References separate netdev definition.
- Risks/study notes: Name resolution for virtual link stacks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/link-section-unmanaged`
- Purpose: Link-level management exclusion parse.
- Important symbols/config: `[Link] Unmanaged=true`, plus MAC match.
- Dependencies/integration: Impacts whether networkd manages matched link.
- Risks/study notes: Priority of unmanaged flag vs other config blocks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/lldp`
- Purpose: LLDP receive/processing enablement parse.
- Important symbols/config: `LLDP=yes`.
- Dependencies/integration: Link discovery consumer path.
- Risks/study notes: Complements `EmitLLDP` transmit-side seed.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/macvlan`
- Purpose: MACVLAN attachment parse.
- Important symbols/config: `MACVLAN=macvlan99`.
- Dependencies/integration: Netdev lookup for macvlan object.
- Risks/study notes: Virtual interface parent-child linking.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/macvtap`
- Purpose: MACVTAP attachment parse.
- Important symbols/config: `MACVTAP=macvtap99`.
- Dependencies/integration: Netdev object binding.
- Risks/study notes: Similar path to MACVLAN with different type constraints.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/neighbor-section`
- Purpose: Static neighbor entry parsing.
- Important symbols/config: `[Neighbor] Address=...`, `MACAddress=...`.
- Dependencies/integration: ARP/NDP neighbor table provisioning.
- Risks/study notes: IPv6 neighbor + MAC parser interaction.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-11285`
- Purpose: OSS-Fuzz regression for unexpected key/value under prefix delegation.
- Important symbols/config: `[IPv6PrefixDelegation] Domains=m`.
- Dependencies/integration: Section-specific key validation.
- Risks/study notes: Unknown-key handling should error cleanly, not crash.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-11302`
- Purpose: OSS-Fuzz regression for unit-suffixed MTU.
- Important symbols/config: `IPv6MTUBytes=7K`.
- Dependencies/integration: Byte-size parser under `[Network]`.
- Risks/study notes: Checks whether humanized units are accepted/rejected consistently.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-11314`
- Purpose: OSS-Fuzz regression combining oversized unit and empty assignment.
- Important symbols/config: `IPv6MTUBytes=6M`, `Bond=`.
- Dependencies/integration: Numeric parsing + empty string handling.
- Risks/study notes: Empty reference names often trigger null/lookup edge cases.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-11345`
- Purpose: OSS-Fuzz regression for IPv6 literal in delegation DNS key.
- Important symbols/config: `[IPv6PrefixDelegation] DNS=::`.
- Dependencies/integration: Address list parsing in non-default section.
- Risks/study notes: Section/key compatibility and IPv6 token parsing.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-13059`
- Purpose: High-entropy malformed corpus entry stressing tokenizer/state machine.
- Important symbols/config: Corrupted section names, repeated malformed `DNSSECNegativeTrustAnchors`, huge numeric fragments, embedded NULs.
- Dependencies/integration: Global INI lexer, UTF-8/binary handling, integer parsers.
- Risks/study notes: Primary risk is parser blowup (O(n²), overflow, stuck loops) rather than semantic misconfig.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-13433`
- Purpose: Regression for embedded NUL in repeated key.
- Important symbols/config: `[Network] VXLAN=vxl\0VXLAN=vxl`.
- Dependencies/integration: String termination and duplicate-key behavior.
- Risks/study notes: NUL truncation inconsistencies can desync parse state.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-13888`
- Purpose: Regression for malformed `[Match]` content and boolean-like expressions.
- Important symbols/config: Corrupted `[Match]`, `Host=!MAC`, empty `Virtualization==`.
- Dependencies/integration: Match-expression parser and negation handling.
- Risks/study notes: Invalid matcher grammar must fail safely.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-15678`
- Purpose: Regression for list parsing in RA deny list.
- Important symbols/config: `[IPv6AcceptRA] DenyList=70:: 70::`.
- Dependencies/integration: IPv6 list tokenizer + duplicate handling.
- Risks/study notes: Duplicate entries and whitespace splitting behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-20548`
- Purpose: Regression for NUL-prefixed section text.
- Important symbols/config: `[Network]\0IPv6Token=static`.
- Dependencies/integration: Lexer behavior when section/key boundaries include NUL.
- Risks/study notes: Binary data in text parser should not cause out-of-bounds reads.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-23895`
- Purpose: Large malformed mixed-section fuzz seed.
- Important symbols/config: Broken keys across `[EnhancedTransmissionSelection]`, `[Network]`, `[SR-IOV]`, repeated garbage `Address`, `Peer`, `StrictBands`.
- Dependencies/integration: Multi-section dispatch, parser recovery after corruption.
- Risks/study notes: Useful for detecting cross-section state contamination and performance pathologies.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-23950`
- Purpose: Extremely large adversarial seed with repeated corrupted fragments.
- Important symbols/config: Repeated malformed `[Network]/[Bridge]/[EnhancedTransmissionSelection]` and giant `DNSSECNegativeTrustAnchors` payload-like strings.
- Dependencies/integration: Lexer/token buffer limits, repeated key handling, memory management.
- Risks/study notes: High risk for CPU/memory exhaustion and integer overflow from huge pseudo-numeric substrings.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-372994449`
- Purpose: Binary-heavy malformed seed targeting `[Address]` parser paths.
- Important symbols/config: Embedded NULs, partial `[Match]/[Address]`, repeated `DuplicateAddressDetection=ipv6`, corrupted IPv4/IPv6 addresses and peers.
- Dependencies/integration: Address object creation, DAD option parsing, error recovery.
- Risks/study notes: Tests robustness against partial records and mixed binary/text chunks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/oss-fuzz-391916479`
- Purpose: Regression seed for mixed corruption across routing and prefix delegation sections.
- Important symbols/config: Broken `RouterPreference`, malformed `[RoutingPolicyRule]` keys (`TypeOfSercvei`, corrupted `Priority`).
- Dependencies/integration: Enum parsing and rule-structure parsing with damaged tokens.
- Risks/study notes: Good for validating strict key matching and parser desync resistance.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/primary-slave`
- Purpose: Bond slave role parse (`PrimarySlave=true`).
- Important symbols/config: `[Network] Bond=bond199`, `PrimarySlave=true`.
- Dependencies/integration: Bond member role selection.
- Risks/study notes: Semantically overlaps with `active-slave`; useful for role conflict checks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/route-section`
- Purpose: Basic route block parsing with static gateway.
- Important symbols/config: `[Route] Gateway=192.168.0.1` plus interface address.
- Dependencies/integration: Route object tied to matched interface.
- Risks/study notes: Baseline for route parser and gateway validation.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/route-type`
- Purpose: Route type enum parsing.
- Important symbols/config: `Type=blackhole|unreachable|prohibit`, per-route `Destination`.
- Dependencies/integration: Kernel route type mapping.
- Risks/study notes: Enum parsing and per-type required field checks.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/routing-policy-rule`
- Purpose: Standard routing policy rule parsing.
- Important symbols/config: `TypeOfService`, `Table`, `From`, `Priority`, `IncomingInterface`, `OutgoingInterface`.
- Dependencies/integration: RPDB rule generation/serialization.
- Risks/study notes: Interface-name references and numeric field validation.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/search-domain`
- Purpose: DNS + search domain list parsing.
- Important symbols/config: `DNS=...`, `Domains= one two ... ten`.
- Dependencies/integration: Resolver config generation.
- Risks/study notes: Long token list and leading space coverage for domain tokenizer.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/sit`
- Purpose: SIT tunnel attachment parse.
- Important symbols/config: `Tunnel=sittun99`.
- Dependencies/integration: Depends on named SIT netdev.
- Risks/study notes: Another tunnel-type resolution seed.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/sysctl`
- Purpose: Network sysctl-related key parsing.
- Important symbols/config: `IPForward`, `IPv6PrivacyExtensions`, `IPv6DuplicateAddressDetection`, `IPv6HopLimit`, `IPv4ProxyARP`, `IPv4ProxyARPPrivateVLAN`, `IPv6ProxyNDP`.
- Dependencies/integration: Maps config to per-link/per-netns sysctl operations.
- Risks/study notes: Mix of booleans and small integers; validation/range handling matters.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/tcp-window-settings`
- Purpose: Route-level TCP initial window option parsing.
- Important symbols/config: `InitialCongestionWindow=20`, `InitialAdvertisedReceiveWindow=30`.
- Dependencies/integration: Route attribute extension parsing.
- Risks/study notes: Integer bounds and per-route option applicability.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/test-static`
- Purpose: Canonical static IPv4 config seed.
- Important symbols/config: `Address=.../24`, `Gateway=...`.
- Dependencies/integration: Baseline “valid config” for parser sanity.
- Risks/study notes: Useful control sample when triaging fuzz failures.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/test1-bond199`
- Purpose: Bond slave config variant for interface `test1`.
- Important symbols/config: `Bond=bond199`, `PrimarySlave=true`.
- Dependencies/integration: Same bond linking semantics as other bond seeds.
- Risks/study notes: Confirms behavior independent of interface name.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/vlan`
- Purpose: VLAN attachment parse.
- Important symbols/config: `VLAN=vlan99`.
- Dependencies/integration: Resolves named VLAN netdev.
- Risks/study notes: Reference validation and multiplicity behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/vti`
- Purpose: VTI tunnel reference parse.
- Important symbols/config: `Tunnel=vtitun99`.
- Dependencies/integration: Tunnel netdev dependency.
- Risks/study notes: Type-specific tunnel association coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/vti6`
- Purpose: VTI6 tunnel reference parse.
- Important symbols/config: `Tunnel=vti6tun99`.
- Dependencies/integration: IPv6 VTI netdev resolution.
- Risks/study notes: Family-specific tunnel parsing path.

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/vxlan`
- Purpose: VXLAN attachment parse.
- Important symbols/config: `VXLAN=vxlan99`.
- Dependencies/integration: Named VXLAN netdev linkage.
- Risks/study notes: Complements malformed VXLAN fuzz seeds (`oss-fuzz-13433`).

### `sources/base-system/systemd/test/fuzz/fuzz-network-parser/xfrm`
- Purpose: XFRM interface reference parsing.
- Important symbols/config: `[Network] Xfrm=xfrm99`.
- Dependencies/integration: Depends on XFRM netdev object and policy plumbing.
- Risks/study notes: Less common key; valuable for coverage of IPsec-adjacent config paths.

