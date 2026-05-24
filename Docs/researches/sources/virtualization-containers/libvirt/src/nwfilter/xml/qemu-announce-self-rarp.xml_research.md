# Research: sources/virtualization-containers/libvirt/src/nwfilter/xml/qemu-announce-self-rarp.xml

Source group: `group-029623-ab6aa15f5ecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `allow-arp.xml`
- **Purpose:** Unconditionally permits ARP traffic both inbound and outbound.
- **Important symbols/config:** `filter name='allow-arp'`, `chain='arp'`, one `rule direction='inout' action='accept'`.
- **Dependencies:** None (`filterref` not used).
- **Integration role:** Minimal allowlist primitive that can be composed into higher-level policy sets.
- **Risks:** Broad ARP allow can enable ARP poisoning unless paired with spoofing protections.
- **Study notes:** This is intentionally permissive; security posture depends on surrounding filters.

### `allow-dhcp-server.xml`
- **Purpose:** Allows DHCPv4 client traffic, but only accepts replies from a specific DHCP server.
- **Important symbols/config:** Outbound UDP `68 -> 67` from `0.0.0.0` to `255.255.255.255`; inbound UDP `67 -> 68` with `srcipaddr='$DHCPSERVER'`; both priority `100`.
- **Dependencies:** Runtime parameter `$DHCPSERVER`.
- **Integration role:** Tight DHCP exception used when anti-broadcast/anti-spoof rules would otherwise block bootstrapping.
- **Risks:** If `$DHCPSERVER` is wrong/missing, DHCP fails; comment typo (`DHPCSERVER`) could mislead operators.
- **Study notes:** Priority indicates these accepts must happen before broader L2/L3 drops.

### `allow-dhcp.xml`
- **Purpose:** Allows DHCPv4 traffic with inbound responses from any DHCP server.
- **Important symbols/config:** Same outbound rule as server-specific variant; inbound UDP `67 -> 68` without source IP restriction.
- **Dependencies:** None.
- **Integration role:** Easier DHCP compatibility profile where strict server pinning is not needed.
- **Risks:** Accepting any DHCP responder increases rogue-DHCP exposure on untrusted L2.
- **Study notes:** Functional tradeoff vs `allow-dhcp-server.xml`: convenience vs server authenticity.

### `allow-dhcpv6-server.xml`
- **Purpose:** Allows DHCPv6 client traffic with inbound replies restricted to a specific server.
- **Important symbols/config:** Outbound UDP `546 -> 547`, source `FE80::/10`, destination `FF02::1:2`; inbound UDP `547 -> 546` from `$DHCPSERVER`; priority `100`.
- **Dependencies:** Runtime `$DHCPSERVER`; RFC3315 semantics reflected in comments.
- **Integration role:** DHCPv6 bootstrap exception under strict IPv6 filtering.
- **Risks:** Bad/missing `$DHCPSERVER` breaks address assignment; server pinning may conflict with relay/topology changes.
- **Study notes:** Link-local source constraint is a protocol-aware narrowing.

### `allow-dhcpv6.xml`
- **Purpose:** Allows DHCPv6 client traffic and accepts replies from any server.
- **Important symbols/config:** Same outbound rule as server-specific variant; inbound UDP `547 -> 546` unrestricted by source address.
- **Dependencies:** None.
- **Integration role:** Permissive DHCPv6 compatibility rule.
- **Risks:** Susceptible to rogue DHCPv6 responders in hostile segments.
- **Study notes:** Mirrors IPv4 pair (`allow-dhcp` vs `allow-dhcp-server`) in IPv6 form.

### `allow-incoming-ipv4.xml`
- **Purpose:** Permits all inbound IPv4 traffic.
- **Important symbols/config:** `chain='ipv4'`, single `accept` rule with `direction='in'`.
- **Dependencies:** None.
- **Integration role:** Commonly paired with outbound anti-spoof controls to allow ingress while constraining egress identity.
- **Risks:** No inbound narrowing; relies on external segmentation/firewalling.
- **Study notes:** Used in `clean-traffic.xml`.

### `allow-incoming-ipv6.xml`
- **Purpose:** Permits all inbound IPv6 traffic.
- **Important symbols/config:** `chain='ipv6'`, single inbound `accept`.
- **Dependencies:** None.
- **Integration role:** IPv6 counterpart to inbound-open primitive.
- **Risks:** Fully open ingress at IPv6 layer.
- **Study notes:** Simple building block for composed policies.

### `allow-ipv4.xml`
- **Purpose:** Permits all IPv4 traffic in both directions.
- **Important symbols/config:** `direction='inout' action='accept'` on `chain='ipv4'`.
- **Dependencies:** None.
- **Integration role:** Fully permissive IPv4 profile component.
- **Risks:** No spoofing/multicast/broadcast controls by itself.
- **Study notes:** Useful as a baseline or temporary compatibility rule.

### `allow-ipv6.xml`
- **Purpose:** Permits all IPv6 traffic in both directions.
- **Important symbols/config:** `chain='ipv6'`, in/out accept.
- **Dependencies:** None.
- **Integration role:** Fully permissive IPv6 profile component.
- **Risks:** No IPv6 identity or multicast restrictions.
- **Study notes:** Direct IPv6 equivalent of `allow-ipv4.xml`.

### `clean-traffic-gateway.xml`
- **Purpose:** Enforces “clean traffic” for a VM expected to communicate only with a specific gateway MAC, while allowing ARP and migration self-announce.
- **Important symbols/config:** `filterref` to `no-mac-spoofing`, `no-ip-spoofing`, `no-arp-spoofing`, `no-other-l2-traffic`, `qemu-announce-self-rarp`; ARP accept rule priority `-500`; inbound/outbound MAC matches on `$GATEWAY_MAC`.
- **Dependencies:** `$GATEWAY_MAC`, plus referenced filters.
- **Integration role:** Composite policy template with strong egress/ingress L2 adjacency restriction.
- **Risks:** Mis-set `$GATEWAY_MAC` causes connectivity loss; strict single-MAC model may not fit multi-gateway/failover designs.
- **Study notes:** Composition order matters; early accepts and anti-spoof returns shape final drop behavior.

### `clean-traffic.xml`
- **Purpose:** Composite filter to prevent spoofing, allow IPv4 + ARP, and drop other L2 traffic.
- **Important symbols/config:** `chain='root'`; refs to `no-mac-spoofing`, `no-ip-spoofing`, `allow-incoming-ipv4`, `no-arp-spoofing`, `no-other-l2-traffic`, `qemu-announce-self-rarp`; outbound IPv4 MAC protocol accept priority `-650`; ARP accept priority `-500`.
- **Dependencies:** Referenced filters and parameters required by them (`$MAC`, `$IP`, etc.).
- **Integration role:** Ready-made baseline “clean” VM network policy.
- **Risks:** IPv4-centric (no IPv6 allow path here); behavior depends on correct parameter propagation into subfilters.
- **Study notes:** Demonstrates policy-as-composition in nwfilter XML.

### `meson.build`
- **Purpose:** Declares and installs packaged nwfilter XML definitions.
- **Important symbols/config:** `nwfilter_xml_files` list; `install_data(..., install_dir: sysconfdir / 'libvirt' / 'nwfilter')`.
- **Dependencies:** Meson build system and libvirt config directory layout.
- **Integration role:** Build/install wiring that makes filter templates available at runtime.
- **Risks:** Missing list entries silently omit filters from installation; ordering only affects readability, not runtime rule semantics.
- **Study notes:** Good index for the shipped nwfilter template surface.

### `no-arp-ip-spoofing.xml`
- **Purpose:** Blocks outbound ARP packets whose claimed source IP is not the VM’s allowed IP.
- **Important symbols/config:** `chain='arp-ip' priority='-510'`; `return` when `arpsrcipaddr='$IP'` (priority `400`), then catch-all outbound `drop` (priority `1000`).
- **Dependencies:** `$IP`.
- **Integration role:** Subcomponent in ARP anti-spoof stack (`no-arp-spoofing`).
- **Risks:** Static `$IP` mismatch with guest state can break legitimate ARP.
- **Study notes:** Uses `return` to hand control back when match passes.

### `no-arp-mac-spoofing.xml`
- **Purpose:** Blocks outbound ARP packets with source MAC not equal to allowed VM MAC.
- **Important symbols/config:** `chain='arp-mac' priority='-520'`; `return` on `arpsrcmacaddr='$MAC'`, else outbound `drop`.
- **Dependencies:** `$MAC`.
- **Integration role:** ARP-layer identity check paired with IP check.
- **Risks:** Any MAC change (intentional or migration edge case) must be reflected in parametering.
- **Study notes:** MAC and IP checks are intentionally split for composability.

### `no-arp-spoofing.xml`
- **Purpose:** Combines ARP MAC and ARP IP anti-spoofing checks.
- **Important symbols/config:** `filterref filter='no-arp-mac-spoofing'` and `filterref filter='no-arp-ip-spoofing'`.
- **Dependencies:** Both subfilters and their params (`$MAC`, `$IP`).
- **Integration role:** Reusable umbrella ARP anti-spoof filter.
- **Risks:** Inherits all parameter correctness risks from children.
- **Study notes:** No direct rules here; pure composition layer.

### `no-ip-multicast.xml`
- **Purpose:** Drops outbound IPv4 multicast traffic.
- **Important symbols/config:** Drop rule with destination `224.0.0.0/4`.
- **Dependencies:** None.
- **Integration role:** Optional egress hardening to suppress multicast emission.
- **Risks:** Can break workloads relying on multicast discovery/routing.
- **Study notes:** Inbound multicast is intentionally untouched per comment.

### `no-ip-spoofing.xml`
- **Purpose:** Prevents outbound IPv4 source-IP spoofing while preserving DHCP bootstrap.
- **Important symbols/config:** `chain='ipv4-ip' priority='-710'`; allow-return for UDP from `0.0.0.0` (priority `100`), allow-return for `$IP` (priority `500`), then drop (priority `1000`).
- **Dependencies:** `$IP`.
- **Integration role:** Core outbound IPv4 identity guard used by composite filters.
- **Risks:** Multi-IP guests need complete parameter coverage; DHCP exception is broad (`protocol='udp'`), intentionally refined elsewhere.
- **Study notes:** Classic staged whitelist then default-drop pattern.

### `no-ipv6-multicast.xml`
- **Purpose:** Drops outbound IPv6 multicast traffic.
- **Important symbols/config:** Drop on destination `FF00::/8`.
- **Dependencies:** None.
- **Integration role:** IPv6 multicast egress suppression primitive.
- **Risks:** Breaks multicast-dependent IPv6 features (service discovery, etc.).
- **Study notes:** Like IPv4 counterpart, receive side is not filtered here.

### `no-ipv6-spoofing.xml`
- **Purpose:** Prevents outbound IPv6 source spoofing while allowing DHCPv6 bootstrap behavior.
- **Important symbols/config:** `chain='ipv6-ip' priority='-610'`; allow-return for UDP from `FE80::/10` (priority `100`), allow-return for `$IPV6` (priority `500`), then drop.
- **Dependencies:** `$IPV6`.
- **Integration role:** Core outbound IPv6 identity control.
- **Risks:** Incomplete `$IPV6` set can block legitimate traffic; link-local UDP exception is broader than DHCP-only tuple.
- **Study notes:** Mirrors `no-ip-spoofing.xml` logic with IPv6-specific bootstrap constraints.

### `no-mac-broadcast.xml`
- **Purpose:** Drops outbound frames to all-ones broadcast MAC.
- **Important symbols/config:** `chain='ipv4'`; rule `dstmacaddr='ff:ff:ff:ff:ff:ff'`.
- **Dependencies:** None.
- **Integration role:** L2 noise/policy control often paired with explicit exceptions (e.g., DHCP).
- **Risks:** Blocks legitimate broadcast use cases if exceptions are absent.
- **Study notes:** Comment hints this is why DHCP allow rules require higher/effective precedence.

### `no-mac-spoofing.xml`
- **Purpose:** Enforces outbound source MAC to match assigned VM MAC.
- **Important symbols/config:** `chain='mac' priority='-800'`; `return` when `srcmacaddr='$MAC'`, then drop on any remaining MAC traffic.
- **Dependencies:** `$MAC`.
- **Integration role:** Foundational L2 identity control used in clean-traffic composites.
- **Risks:** Wrong/stale MAC parameter causes total outbound drop.
- **Study notes:** Very strict by design; no partial allowances.

### `no-other-l2-traffic.xml`
- **Purpose:** Drops any L2 traffic not previously accepted by earlier rules.
- **Important symbols/config:** Single `drop` with `direction='inout' priority='1000'`.
- **Dependencies:** None direct; effectiveness depends on prior accepts.
- **Integration role:** Terminal deny-all at L2 in composed policies.
- **Risks:** Overly aggressive if prerequisite allow rules are incomplete.
- **Study notes:** Works as final guardrail in `clean-traffic*` filters.

### `no-other-rarp-traffic.xml`
- **Purpose:** Drops all RARP traffic not explicitly allowed.
- **Important symbols/config:** `chain='rarp'`, in/out drop at priority `1000`.
- **Dependencies:** None.
- **Integration role:** Terminal deny for RARP chain, paired with specific self-announce accept rules.
- **Risks:** Any non-modeled RARP workflow is blocked.
- **Study notes:** Narrow-scope hardening helper for migration announce path.

### `qemu-announce-self-rarp.xml`
- **Purpose:** Allows specific RARP self-announce packets used by qemu during migration events, then blocks all other RARP.
- **Important symbols/config:** Two accept rules (out and in) for `opcode='Request_Reverse'`, broadcast destination MAC, `$MAC` constraints, zeroed ARP IPs; then `filterref` to `no-other-rarp-traffic`.
- **Dependencies:** `$MAC`; `no-other-rarp-traffic`.
- **Integration role:** Compatibility/operational exception to preserve post-migration network re-announcement.
- **Risks:** Tight pattern matching could fail with behavioral changes in hypervisor packet format.
- **Study notes:** Explicitly scoped exception + default deny is a strong containment pattern.

### `qemu-announce-self.xml`
- **Purpose:** Backward-compatible shim redirecting legacy rule usage to `qemu-announce-self-rarp`.
- **Important symbols/config:** `chain='root'`; single `filterref` to `qemu-announce-self-rarp`; comment documents deprecated old qemu protocol behavior.
- **Dependencies:** `qemu-announce-self-rarp`.
- **Integration role:** Maintains config compatibility for users referencing old filter name.
- **Risks:** Minimal functional risk; mostly aliasing/deprecation maintenance.
- **Study notes:** Good example of preserving API/config stability while retiring old behavior.

