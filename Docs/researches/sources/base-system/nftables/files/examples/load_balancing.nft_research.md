# Research: sources/base-system/nftables/files/examples/load_balancing.nft

Source group: `group-004164-f0df62e1fd0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/files/examples/ct_helpers.nft`
**Purpose**
- Demonstrates connection-tracking helper (`ct helper`) definitions and assignment in `nftables` for application protocols (FTP/SIP/TFTP), including single-rule multi-helper mapping.

**Important symbols / configuration**
- `table inet filter` with three helper objects:
  - `ct helper ftp-standard` (`type "ftp" protocol tcp`)
  - `ct helper sip-5060` (`type "sip" protocol udp`)
  - `ct helper tftp-69` (`type "tftp" protocol udp`)
- `chain input`:
  - Default-deny policy: `policy drop`
  - Allows `ct state established,related`
  - Assigns helper per port (`tcp dport 21 ...`)
  - Uses `udp dport map` to map ports `69/5060` to helper names.

**Dependencies**
- Kernel conntrack helper support (stated: Linux `>= 4.12`), `nft >= 0.8`.
- Netfilter conntrack subsystem and relevant helper modules enabled/available.

**Integration role**
- Meant as a base-system example policy artifact showing secure, explicit helper assignment in stateful firewalling.
- Teaches migration/improvement pattern over legacy iptables helper usage.

**Risks / gotchas**
- Over-broad helper assignment can expand attack surface; helper should be set only on trusted traffic/ports.
- `flush ruleset` is destructive in live environments.
- Without explicit allow rules beyond `established,related`, services may remain unreachable.

**Study notes**
- Key pattern: helper objects are table-scoped, then attached in chains.
- `map`-based helper assignment reduces rule duplication and improves readability.


### `sources/base-system/nftables/files/examples/load_balancing.nft`
**Purpose**
- Shows multiple load-distribution/NAT strategies in nftables: round-robin, weighted distribution, port fan-out, hash-based consistency, stateless NAT, and L2 DSR forwarding.

**Important symbols / configuration**
- `table ip nat` / `chain prerouting` (`type nat hook prerouting priority -300`):
  - `numgen inc mod 2 map` for round-robin DNAT.
  - `numgen inc mod 10 map` with ranges (`0-5`, `6-9`) for weighted split.
  - TCP port mapping via `dnat ... : numgen ...`.
  - `jhash ip saddr . tcp dport mod 2 map` for consistent backend selection.
- `table ip raw` prerouting:
  - `notrack` + destination rewrite for stateless distribution.
- `table netdev mytable` / ingress on `eth0`:
  - Rewrites Ethernet src/dst and `fwd to eth1` for DSR-like behavior.
  - UDP uses round-robin; TCP uses source-hash (`jhash ip saddr . tcp sport`).

**Dependencies**
- Stated minimum: Linux `>= 4.12`, `nft >= 0.7`.
- Requires NAT, raw, and netdev hook support.
- Real interfaces (`eth0`, `eth1`) and valid backend/MAC topology.

**Integration role**
- Serves as an advanced cookbook for packet-path placement choices:
  - L3 NAT balancing (`ip nat`)
  - Stateless fast-path (`ip raw`)
  - L2 ingress forwarding (`netdev`).

**Risks / gotchas**
- Multiple `dnat` rules in same chain are mutually interacting; ordering and match scoping are critical in real configs.
- `notrack` disables conntrack visibility/state features.
- DSR MAC rewriting can break if ARP/routing/backend return path is not designed correctly.
- Hardcoded addresses/interfaces make it non-portable.

**Study notes**
- Compare stateful (`nat`) vs stateless (`raw` + `notrack`) designs.
- `numgen` is deterministic increment-based; `jhash` is better for flow stickiness.


### `sources/base-system/nftables/files/examples/secmark.nft`
**Purpose**
- Demonstrates SELinux-aware packet labeling with `secmark` and propagation between packet mark and connection mark (`ct secmark`) for both ingress and egress.

**Important symbols / configuration**
- `table inet x` defines named `secmark` objects (e.g., `ssh_server`, `dns_client`, `icmp_client`).
- Service-to-secmark maps:
  - `map secmapping_in` (`inet_service : secmark`) for inbound labels.
  - `map secmapping_out` for outbound labels.
- `chain y` (input hook, priority `-225`):
  - For `ct state new`, set `meta secmark` from TCP/UDP dport maps and ICMP rules.
  - Copy packet label into conntrack: `ct state new ct secmark set meta secmark`.
  - Restore for established/related: `meta secmark set ct secmark`.
- `chain z` (output hook, priority `225`) mirrors same pattern for outbound traffic.

**Dependencies**
- Stated minimum: Linux `>= 4.20`, `nft >= 0.9.3`.
- SELinux must be enabled with policy containing the listed contexts.
- Conntrack required for `ct secmark` persistence.

**Integration role**
- Reference for MAC-integrated firewall policy where traffic class is attached early and kept consistent across flow lifetime.

**Risks / gotchas**
- Context typos or missing SELinux policy types will cause failures/mislabeling.
- `https_client` is defined but outbound map uses `"http_client"` for port `443`; likely intentional simplification or inconsistency to review.
- Incorrect chain priorities may conflict with other security/NAT logic.

**Study notes**
- Core pattern: label on `new`, persist in conntrack, restore on `established,related`.
- `inet` family allows one policy for IPv4 + IPv6, with separate ICMP/ICMPv6 matches.


### `sources/base-system/nftables/files/examples/sets_and_maps.nft`
**Purpose**
- Introduces nftables symbolic `define`s, anonymous sets, named sets, named maps, and verdict maps (`vmap`) for compact rule expression.

**Important symbols / configuration**
- Macro-style definitions:
  - Interface groups: `$int_ifs`, `$ext_ifs`, recursive `$local_ifs`.
  - Port group: `$tcp_ports = { ssh, domain, https, 123-125 }`.
- `table filter`:
  - Named set `local_ifs` (`type iface_index`).
  - Named map `nat_map` (`iface_index : ipv4_addr`).
  - Verdict map `jump_map` (`iface_index : verdict`).
- `chain input`:
  - Matches with symbolic/literal anonymous sets.
  - Uses named set lookup: `meta iif @local_ifs`.
  - Uses verdict map dispatch: `meta iif vmap @jump_map`.

**Dependencies**
- nftables parser support for `define`, sets, maps, `vmap`.
- Interface name/index resolution at runtime.

**Integration role**
- Serves as a syntax/structure reference for scalable rulebases (data-driven rule matching instead of many linear rules).

**Risks / gotchas**
- `delete table filter` may fail noisily if table does not exist (depends on invocation expectations).
- Named set/map declarations are empty in example; without element population, matching/dispatch rules may be no-ops.
- Uses generic `table filter` (no explicit family), which can be ambiguous across environments.

**Study notes**
- Distinguish anonymous inline sets (rule-local) vs named sets/maps (reusable/stateful).
- `vmap` is a powerful control-flow primitive for per-key chain routing.

