# Research: sources/base-system/nftables/files/nftables/netdev-ingress.nft

Source group: `group-004165-180c9b460f19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/files/nftables/all-in-one.nft`
- **Purpose:** Demo loader that assembles a full multi-family nftables layout (inet, netdev, ip, ip6, arp, bridge) from smaller files.
- **Important symbols/configuration:** `flush ruleset` (clears all existing nft state), then ordered `include` directives for each family/table set.
- **Dependencies:** Requires `nft` loader (`nft -f`), and all referenced sibling `.nft` files to exist at the given relative paths.
- **Integration role:** Acts as a top-level orchestration file for testing/teaching complete hook+priority coverage.
- **Risks:** `flush ruleset` is destructive; loading this on a live host can remove active firewall rules. Relative includes depend on execution working directory.
- **Study notes:** Good map of hook priorities across families; useful to compare legacy iptables-style separation vs `inet` unified approach.

### FILE: `sources/base-system/nftables/files/nftables/arp-filter.nft`
- **Purpose:** Minimal ARP-family filter table scaffold.
- **Important symbols/configuration:** `table arp filter` with base chains `input`/`output`, both `type filter`, priority `0`.
- **Dependencies:** Kernel nftables ARP family support.
- **Integration role:** Handles ARP-plane filtering separately from IP/IPv6 traffic.
- **Risks:** Chains are empty and no explicit policy is set, so this does not enforce filtering by itself.
- **Study notes:** ARP rules are niche but important in L2 threat models (spoofing/poisoning controls).

### FILE: `sources/base-system/nftables/files/nftables/bridge-filter.nft`
- **Purpose:** Bridge-family filtering scaffold (ebtables-like domain).
- **Important symbols/configuration:** `table bridge filter`; `input`/`forward` at priority `-200`, `output` at `200`.
- **Dependencies:** Bridge netfilter path enabled in kernel/network config.
- **Integration role:** Applies at L2 bridge traversal, separate from routed IP hooks.
- **Risks:** Empty chains mean no active controls; priority choices affect interaction with other bridge rules if present.
- **Study notes:** Useful when host acts as bridge/switch and needs frame-level policy.

### FILE: `sources/base-system/nftables/files/nftables/inet-filter.nft`
- **Purpose:** Dual-stack (`inet`) filter scaffold for both IPv4 and IPv6.
- **Important symbols/configuration:** `table inet filter` with `input`, `forward`, `output` filter hooks at priority `0`.
- **Dependencies:** nftables inet family support.
- **Integration role:** Preferred modern place for shared v4/v6 filtering logic.
- **Risks:** Empty base chains do nothing; mixing with separate `ip`/`ip6` tables can complicate rule evaluation strategy.
- **Study notes:** Best starting point for consolidated firewall policy authoring.

### FILE: `sources/base-system/nftables/files/nftables/inet-nat.nft`
- **Purpose:** Dual-stack NAT scaffold.
- **Important symbols/configuration:** `prerouting`/`output` at `-100`, `input`/`postrouting` at `100`, all `type nat`.
- **Dependencies:** NAT support for relevant address families and kernel conntrack path.
- **Integration role:** Centralized NAT chain layout for both IP versions.
- **Risks:** Empty NAT chains perform no translation; parallel NAT tables in `ip`/`ip6` can create unclear ownership.
- **Study notes:** Priority values mirror common legacy NAT ordering conventions.

### FILE: `sources/base-system/nftables/files/nftables/ipv4-filter.nft`
- **Purpose:** IPv4 filter table skeleton (iptables-style split).
- **Important symbols/configuration:** `table filter` with `input`/`forward`/`output` filter hooks at priority `0`.
- **Dependencies:** IPv4 nftables table namespace.
- **Integration role:** Legacy-style per-family filter path for IPv4-only policy.
- **Risks:** Empty chains; potential duplication/conflict if `inet filter` is also used for same intent.
- **Study notes:** Compare with `inet-filter.nft` to decide whether to unify or keep family-specific rules.

### FILE: `sources/base-system/nftables/files/nftables/ipv4-mangle.nft`
- **Purpose:** IPv4 mangle/route-output hook scaffold.
- **Important symbols/configuration:** `table mangle`; `chain output { type route hook output priority -150; }`.
- **Dependencies:** Route-type chain support in nftables.
- **Integration role:** Place for packet/route metadata changes before later output-stage processing.
- **Risks:** Empty chain; route-hook behavior is specialized and easy to misuse without clear need.
- **Study notes:** `type route` is less commonly used than `type filter`; verify semantics before adding marks/rewrites.

### FILE: `sources/base-system/nftables/files/nftables/ipv4-nat.nft`
- **Purpose:** IPv4 NAT scaffold.
- **Important symbols/configuration:** Standard four NAT base chains with priorities `-100`/`100`.
- **Dependencies:** IPv4 conntrack/NAT path.
- **Integration role:** Dedicated IPv4 NAT path in legacy-style table split.
- **Risks:** Empty chains; overlaps conceptually with `inet nat` if both loaded.
- **Study notes:** Canonical layout for DNAT/SNAT insertion points.

### FILE: `sources/base-system/nftables/files/nftables/ipv4-raw.nft`
- **Purpose:** IPv4 raw-like early hook scaffold.
- **Important symbols/configuration:** `prerouting` and `output` filter hooks at priority `-300`.
- **Dependencies:** Early hook processing support.
- **Integration role:** Early-stage packet handling before typical filter/NAT priorities.
- **Risks:** Very early priority can bypass assumptions made by later rules; empty chains now but high impact if populated.
- **Study notes:** Historically analogous to iptables raw table timing.

### FILE: `sources/base-system/nftables/files/nftables/ipv6-filter.nft`
- **Purpose:** IPv6 filter table skeleton.
- **Important symbols/configuration:** `table ip6 filter` with `input`/`forward`/`output` at priority `0`.
- **Dependencies:** IPv6 nftables support.
- **Integration role:** Per-family IPv6 filtering path.
- **Risks:** Empty chains; policy drift risk if IPv4/IPv6 rules are maintained separately.
- **Study notes:** Consider migration to `inet` tables to reduce dual-stack duplication.

### FILE: `sources/base-system/nftables/files/nftables/ipv6-mangle.nft`
- **Purpose:** IPv6 route-output mangle scaffold.
- **Important symbols/configuration:** `table ip6 mangle`; route `output` hook at `-150`.
- **Dependencies:** IPv6 + route chain support.
- **Integration role:** IPv6-specific output-route manipulation stage.
- **Risks:** Empty chain; advanced hook can introduce subtle routing/marking bugs if used carelessly.
- **Study notes:** Keep parity checks with IPv4 mangle behavior if dual-stack policy depends on marks.

### FILE: `sources/base-system/nftables/files/nftables/ipv6-nat.nft`
- **Purpose:** IPv6 NAT scaffold.
- **Important symbols/configuration:** `table ip6 nat` with standard prerouting/input/output/postrouting priorities.
- **Dependencies:** IPv6 NAT availability in kernel/userspace stack.
- **Integration role:** IPv6-specific NAT path for ip6tables-like structure.
- **Risks:** Empty chains; NAT66 usage is less common and can be architecturally contentious.
- **Study notes:** Validate whether project/network design truly needs IPv6 NAT before adding rules.

### FILE: `sources/base-system/nftables/files/nftables/ipv6-raw.nft`
- **Purpose:** IPv6 early raw-like hook scaffold.
- **Important symbols/configuration:** `table ip6 raw`; `prerouting` and `output` at priority `-300`.
- **Dependencies:** IPv6 early hook path.
- **Integration role:** Earliest IPv6 packet processing stage among provided ip6 files.
- **Risks:** Same early-ordering risk as IPv4 raw; easy to create hard-to-debug interactions.
- **Study notes:** Use sparingly and document rationale for any added rule.

### FILE: `sources/base-system/nftables/files/nftables/main.nft`
- **Purpose:** Template production starter ruleset intended for `/etc/nftables/rules/main.nft`.
- **Important symbols/configuration:** Shebang `#!/usr/sbin/nft -f`; `table inet filter` with base chains using symbolic priority `filter`; commented include example for splitting config.
- **Dependencies:** `nftables.service` loading workflow, `nft` binary at `/usr/sbin/nft`.
- **Integration role:** Baseline distro-style config file users copy and extend.
- **Risks:** No actual accept/drop/reject rules or explicit policies, so firewall behavior remains largely default.
- **Study notes:** Good clean starter; add explicit `policy` and concrete rules before relying on it for host hardening.

### FILE: `sources/base-system/nftables/files/nftables/netdev-ingress.nft`
- **Purpose:** Example netdev ingress hook table bound to a NIC.
- **Important symbols/configuration:** `table netdev filter`; `chain loinput { type filter hook ingress device lo priority 0; }`.
- **Dependencies:** Netdev family support and the referenced interface existing.
- **Integration role:** Demonstrates pre-stack ingress filtering at device level.
- **Risks:** Hard-coded device name (`lo`) limits reuse; ingress hook scope differs from normal IP hooks and can surprise operators.
- **Study notes:** For real use, parameterize/duplicate chain per physical NIC and document ordering vs inet/ip tables.

