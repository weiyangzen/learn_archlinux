# Research: sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6-linux.iptables

Source group: `group-029730-0ebe276f8f9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/base.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/base.iptables)
- **Purpose & integration role:** Baseline expected `iptables`/`ip6tables` setup before scenario-specific rules; creates libvirt-owned chains and hooks them into built-in chains.
- **Important symbols/config & dependencies:** `LIBVIRT_INP/OUT/FWO/FWI/FWX` in `filter`, `LIBVIRT_PRT` in `nat` and `mangle`; depends on `iptables`, `ip6tables`, kernel netfilter tables/targets.
- **Risks & study notes:** Rule-order sensitive (`--insert`); dual-stack parity is explicit; this file is the scaffold every other `*.iptables` fixture assumes exists.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/base.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/base.nftables)
- **Purpose & integration role:** Baseline expected nftables topology for libvirt (`ip` + `ip6` families) with shared table name `libvirt_network`.
- **Important symbols/config & dependencies:** Chains: `forward`, `guest_output`, `guest_input`, `guest_cross`, `guest_nat`; hooks: `forward` filter priority `0`, postrouting nat priority `100`; depends on `nft`.
- **Risks & study notes:** Uses explicit jump structure from `forward` into guest chains; correctness depends on hook priorities and insertion order matching test expectations.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/forward-dev-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/forward-dev-linux.iptables)
- **Purpose & integration role:** Expected rules for NAT forwarding pinned to a specific uplink device (`enp0s7`) for IPv4-only scenario.
- **Important symbols/config & dependencies:** DHCP/DNS accepts on `virbr0`; egress allow from `192.168.122.0/24` to `enp0s7`; return path gated by `conntrack ESTABLISHED,RELATED`; MASQUERADE rules plus broadcast/multicast RETURNS; mangle `CHECKSUM`.
- **Risks & study notes:** Hardcoded interface name is brittle; relies on conntrack and MASQUERADE behavior; good fixture to study device-constrained NAT generation.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/forward-dev-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/forward-dev-linux.nftables)
- **Purpose & integration role:** nftables equivalent of `forward-dev` including egress device binding and NAT for a single IPv4 subnet.
- **Important symbols/config & dependencies:** `guest_output/input/cross` policy rules, `oifname enp0s7`, `ct state related,established`, per-protocol `masquerade to :1024-65535`, plus `tc` checksum workaround for DHCP.
- **Risks & study notes:** Mixes nft + `tc` (extra dependency surface); must preserve rule ordering to keep reject/allow semantics consistent with iptables fixture.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/forward-dev.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/forward-dev.xml)
- **Purpose & integration role:** Input network XML driving the `forward-dev` firewall translation case.
- **Important symbols/config & dependencies:** `<forward mode='nat' dev='enp0s7'/>`, bridge `virbr0`, IPv4 subnet `192.168.122.0/24` with DHCP range.
- **Risks & study notes:** Device-specific forwarding is the key differentiator; compare output to generic NAT to isolate `dev=` effects.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/isolated-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/isolated-linux.iptables)
- **Purpose & integration role:** Expected isolated-network rules (no external forwarding/NAT), dual-stack service allowances.
- **Important symbols/config & dependencies:** Rejects on `FWO/FWI`, allow intra-bridge `FWX`; DHCPv4/DNS and DHCPv6/DNS openings; no MASQUERADE; still includes DHCP checksum fix in mangle.
- **Risks & study notes:** Security posture is “host services + intra-network only”; useful baseline for non-forwarded networks and IPv6 local services.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/isolated-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/isolated-linux.nftables)
- **Purpose & integration role:** nftables expected output for isolated dual-stack network.
- **Important symbols/config & dependencies:** Reject egress/ingress to host bridge path (`guest_output/input`) and allow `guest_cross`; mirrored `ip`/`ip6`; includes `tc` checksum handling.
- **Risks & study notes:** No `guest_nat` rules added here; parity check with iptables focuses on isolation and cross-guest allowance only.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/isolated.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/isolated.xml)
- **Purpose & integration role:** XML fixture for isolated network with multiple L3 segments on one bridge.
- **Important symbols/config & dependencies:** No `<forward>` element; IPv4 `192.168.122.0/24` + `192.168.128.0/24`; IPv6 `2001:db8:ca2:2::/64` with DHCPv6 range.
- **Risks & study notes:** Multiple `<ip>` entries test rule generation across subnets without NAT; confirms separation between addressing and forwarding mode.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-default-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-default-linux.iptables)
- **Purpose & integration role:** Canonical IPv4 NAT default expected iptables output.
- **Important symbols/config & dependencies:** Standard service accepts, isolation rejects + intra-bridge accept, outbound allow for `192.168.122.0/24`, conntrack return path, MASQUERADE + protocol-specific source-port range, broadcast/multicast RETURNS, checksum fix.
- **Risks & study notes:** Serves as reference fixture for many NAT variants; small deltas in other files should be interpreted against this baseline.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-default-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-default-linux.nftables)
- **Purpose & integration role:** nftables counterpart to default IPv4 NAT behavior.
- **Important symbols/config & dependencies:** `guest_output` allow by source subnet, `guest_input` allow `related,established`, `guest_nat` masquerade plus TCP/UDP `to :1024-65535`, special returns for `255.255.255.255` and `224.0.0.0/24`, `tc` checksum rule.
- **Risks & study notes:** Order of reject vs allow in guest chains is critical; this file is key for iptables↔nft parity testing.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-default.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-default.xml)
- **Purpose & integration role:** Minimal “default NAT” XML fixture.
- **Important symbols/config & dependencies:** `<forward/>` (implicit NAT behavior in this test suite context), bridge `virbr0`, single IPv4 subnet with DHCP range.
- **Risks & study notes:** Good control case; most NAT feature variants add targeted XML elements to this shape.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-linux.iptables)
- **Purpose & integration role:** Dual-stack network where IPv4 is NATed and IPv6 is forwarded (no IPv6 NAT entries).
- **Important symbols/config & dependencies:** Includes IPv4 NAT chain entries; IPv6 side has `FWO/FWI` allows for `2001:db8:ca2:2::/64`, plus DNS/DHCPv6 service accepts; conntrack only on IPv4 return rule.
- **Risks & study notes:** Distinguishes routed IPv6 from masqueraded IPv6; useful to validate default IPv6 handling when `<forward/>` and IPv6 address exist.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-linux.nftables)
- **Purpose & integration role:** nftables equivalent of NATed IPv4 + non-masqueraded IPv6 forwarding.
- **Important symbols/config & dependencies:** Full IPv4 `guest_nat` rules; IPv6 only `guest_output`/`guest_input` accept for the /64 prefix, no `ip6 guest_nat` rules.
- **Risks & study notes:** Explicit absence of IPv6 NAT rules is the assertion; compare to `nat-ipv6-masquerade` to verify XML-driven behavior switch.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-masquerade-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-masquerade-linux.iptables)
- **Purpose & integration role:** Dual-stack NAT with explicit IPv6 masquerading enabled.
- **Important symbols/config & dependencies:** Adds `ip6tables` `nat` MASQUERADE rules for `2001:db8:ca2:2::/64` (generic + tcp/udp port-range variants) and multicast exception `ff02::/16`; IPv6 return allow uses conntrack.
- **Risks & study notes:** Requires IPv6 NAT support; tests subtle policy difference from non-masquerade IPv6 case.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-masquerade-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-masquerade-linux.nftables)
- **Purpose & integration role:** nftables expected output when both IPv4 and IPv6 NAT are active.
- **Important symbols/config & dependencies:** Adds `ip6 guest_nat` masquerade rules, per-protocol source-port remap, and `ff02::/16 return`; retains full IPv4 NAT set and dual-stack isolation scaffolding.
- **Risks & study notes:** Most complete NAT fixture; high regression sensitivity for ip6 nat chain generation and protocol-specific masquerade clauses.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-masquerade.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6-masquerade.xml)
- **Purpose & integration role:** XML trigger for enabling IPv6 NAT behavior.
- **Important symbols/config & dependencies:** `<forward><nat ipv6="yes"/></forward>`, IPv4 subnet + DHCP, IPv6 /64 + DHCPv6 range.
- **Risks & study notes:** The `ipv6="yes"` flag is the critical config bit producing `ip6` NAT rules.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-ipv6.xml)
- **Purpose & integration role:** XML for dual-stack NAT-mode network without explicit IPv6 NAT directive.
- **Important symbols/config & dependencies:** `<forward/>`, IPv4 + IPv6 address blocks and DHCP ranges.
- **Risks & study notes:** Serves as contrast fixture to show that IPv6 addressing alone does not imply IPv6 masquerade in expected outputs.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-many-ips-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-many-ips-linux.iptables)
- **Purpose & integration role:** IPv4 NAT rules for multiple guest subnets on one bridge.
- **Important symbols/config & dependencies:** Repeats allow + NAT + RETURN exceptions for `192.168.122.0/24`, `192.168.128.0/24`, `192.168.150.0/24`; shared service rules and checksum fix.
- **Risks & study notes:** Rule explosion/duplication risk with each extra subnet; good fixture for validating per-subnet loop generation.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-many-ips-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-many-ips-linux.nftables)
- **Purpose & integration role:** nftables mirror of multi-subnet IPv4 NAT expectations.
- **Important symbols/config & dependencies:** For each subnet, adds `guest_output` accept, `guest_input` established accept, `guest_nat` masquerade and exception rules; includes `tc` checksum setup.
- **Risks & study notes:** Deterministic ordering across repeated subnet blocks matters for fixture stability and diff readability.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-many-ips.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-many-ips.xml)
- **Purpose & integration role:** XML fixture for NAT network with three IPv4 subnets.
- **Important symbols/config & dependencies:** `<forward/>`, primary DHCP subnet plus two additional `<ip>` entries without DHCP blocks.
- **Risks & study notes:** Verifies firewall generation scales with multiple network prefixes beyond the DHCP-served subnet.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-no-dhcp-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-no-dhcp-linux.iptables)
- **Purpose & integration role:** NAT dual-stack case where XML omits DHCP sections.
- **Important symbols/config & dependencies:** Still includes DHCP/DNS and DHCPv6 service port accept rules plus IPv4 NAT and IPv6 forwarding accepts; no mangle checksum rule here.
- **Risks & study notes:** Potentially surprising: service-port rules persist even without DHCP config; useful for understanding default dnsmasq/firewall assumptions.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-no-dhcp-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-no-dhcp-linux.nftables)
- **Purpose & integration role:** nftables expected output for no-DHCP XML, dual-stack with IPv4 NAT only.
- **Important symbols/config & dependencies:** Includes standard isolation, IPv4 NAT set, and IPv6 prefix forwarding accepts; includes `tc` checksum path.
- **Risks & study notes:** Confirms DHCP omission in XML does not remove core forwarding/NAT policies in this fixture set.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-no-dhcp.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-no-dhcp.xml)
- **Purpose & integration role:** Minimal dual-stack NAT XML without DHCP definitions.
- **Important symbols/config & dependencies:** `<forward/>`, static IPv4/IPv6 bridge addresses only.
- **Risks & study notes:** Designed to isolate behavior of absent `<dhcp>` blocks on generated firewall rules.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6-linux.iptables)
- **Purpose & integration role:** NAT case with custom source-port range for masquerade across IPv4 and IPv6, plus multiple IPv4 subnets.
- **Important symbols/config & dependencies:** `--to-ports 500-1000` used for tcp/udp MASQUERADE rules in both `iptables` and `ip6tables`; includes IPv6 NAT + multicast return and standard service/isolation rules.
- **Risks & study notes:** Port-range constraint may impact ephemeral port behavior; validates `<nat><port/></nat>` propagation to both address families when `ipv6` NAT enabled.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6-linux.nftables)
- **Purpose & integration role:** nftables equivalent of custom NAT port-range + IPv6 masquerade scenario.
- **Important symbols/config & dependencies:** `masquerade to :500-1000` rules for tcp/udp in both `ip` and `ip6 guest_nat`; includes two IPv4 subnets and one IPv6 prefix allow/NAT set.
- **Risks & study notes:** High-complexity fixture combining multi-subnet and dual-stack NAT tuning; good stress case for serializer consistency.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-ipv6.xml)
- **Purpose & integration role:** XML fixture enabling NAT source-port range and IPv6 NAT.
- **Important symbols/config & dependencies:** `<forward mode='nat'><nat ipv6='yes'><port start='500' end='1000'/></nat></forward>`, two IPv4 subnets and one IPv6 subnet.
- **Risks & study notes:** Encodes two independent toggles (`ipv6=yes`, custom port range) used to verify combined firewall output.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-linux.iptables)
- **Purpose & integration role:** NAT with custom source-port range for IPv4 NAT; IPv6 present but not NATed.
- **Important symbols/config & dependencies:** IPv4 MASQUERADE tcp/udp `--to-ports 500-1000` for two IPv4 subnets; IPv6 rules are forwarding accepts (no ip6 nat), plus DHCPv6/DNS service openings.
- **Risks & study notes:** Distinguishes port-range NAT behavior from IPv6 NAT enablement; compare directly with `nat-port-range-ipv6-*`.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range-linux.nftables)
- **Purpose & integration role:** nftables expected output for custom NAT port range without IPv6 masquerade.
- **Important symbols/config & dependencies:** IPv4 `guest_nat ... masquerade to :500-1000` for two subnets; IPv6 only forwarding allow rules; `tc` checksum provisioning retained.
- **Risks & study notes:** Confirms that port-range customization applies where NAT exists, not automatically to all families.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-port-range.xml)
- **Purpose & integration role:** XML fixture for NAT port-range customization in non-IPv6-NAT mode.
- **Important symbols/config & dependencies:** `<forward mode='nat'><nat><port start='500' end='1000'/></nat></forward>`, two IPv4 subnets + one IPv6 subnet.
- **Risks & study notes:** Useful for isolating effect of `<port>` without `ipv6='yes'`.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-tftp-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-tftp-linux.iptables)
- **Purpose & integration role:** NAT scenario with TFTP service enabled on network.
- **Important symbols/config & dependencies:** Adds UDP port `69` accept rules on `LIBVIRT_INP/OUT` in addition to DHCP/DNS and standard IPv4 NAT rule set; includes checksum fix.
- **Risks & study notes:** Service-exposure delta is small but security-relevant; clean fixture for verifying `<tftp>` firewall side effects.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-tftp-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-tftp-linux.nftables)
- **Purpose & integration role:** nftables expected output for TFTP-enabled NAT network.
- **Important symbols/config & dependencies:** Contains standard IPv4 NAT/isolation rules; no explicit TFTP-specific nft rule appears here (service opening may be handled outside this chain set in this fixture context).
- **Risks & study notes:** Potential asymmetry with iptables fixture is notable and worth targeted test assertion review.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-tftp.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/nat-tftp.xml)
- **Purpose & integration role:** XML fixture enabling TFTP on NAT network.
- **Important symbols/config & dependencies:** `<tftp root='/some/dir'/>` under IPv4 `<ip>` with DHCP range.
- **Risks & study notes:** Tests service-specific firewall augmentation from network XML service options.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/route-default-linux.iptables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/route-default-linux.iptables)
- **Purpose & integration role:** Routed (non-NAT) network expected iptables output.
- **Important symbols/config & dependencies:** Standard service and isolation scaffolding; forwarding allows for source/destination subnet in both directions; no nat table MASQUERADE rules; retains DHCP checksum mangle rule.
- **Risks & study notes:** Key distinction from NAT fixtures is absence of postrouting NAT rules and non-conntrack inbound allow.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/route-default-linux.nftables](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/route-default-linux.nftables)
- **Purpose & integration role:** nftables translation for default routed network.
- **Important symbols/config & dependencies:** `guest_output` allow by source subnet, `guest_input` allow by destination subnet; no `guest_nat` rules inserted; includes `tc` checksum workaround.
- **Risks & study notes:** Minimal routed-forwarding policy fixture; good comparator against NAT defaults for transformation logic.

### [sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/route-default.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/networkxml2firewalldata/route-default.xml)
- **Purpose & integration role:** XML input specifying routed forwarding mode.
- **Important symbols/config & dependencies:** `<forward mode='route'/>`, bridge `virbr0`, single IPv4 subnet with DHCP.
- **Risks & study notes:** Primary mode-switch fixture for testing NAT vs route firewall generation paths.

