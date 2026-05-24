# Research: sources/base-system/systemd/src/include/uapi/linux/netfilter_ipv4/ip_tables.h

Source group: `group-008676-e188880feebf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/include/uapi/linux/netfilter_ipv4/ip_tables.h`

**Purpose**
- UAPI header defining the IPv4 iptables rule/table ABI exposed between userspace and kernel netfilter.
- Primarily a compatibility layer: many `ipt_*` names are aliases to shared `xt_*` (x_tables) types/macros.

**Important symbols / configuration**
- Legacy-to-common aliases: `ipt_match`, `ipt_target`, `ipt_entry_match`, `ipt_counters`, `IPT_CONTINUE`, `IPT_RETURN`, etc. mapped to `xt_*`.
- Rule key structs:
  - `struct ipt_ip`: IPv4 src/dst, masks, iface names/masks, protocol, flags/inversion flags.
  - `struct ipt_entry`: one rule record with offsets (`target_offset`, `next_offset`), counters, and variable payload (`elems[]`).
  - `struct ipt_icmp`: ICMP type/code match + inversion.
- Table exchange structs:
  - `struct ipt_getinfo`, `struct ipt_replace`, `struct ipt_get_entries`.
- Control socket options:
  - Set path: `IPT_SO_SET_REPLACE`, `IPT_SO_SET_ADD_COUNTERS`.
  - Get path: `IPT_SO_GET_INFO`, `IPT_SO_GET_ENTRIES`, revision queries.
- Iteration helpers/macros: `IPT_MATCH_ITERATE`, `IPT_ENTRY_ITERATE`.
- Inline helper: `ipt_get_target()` computes target pointer via `target_offset`.

**Dependencies**
- Linux UAPI headers: `linux/types.h`, `linux/if.h`, `linux/netfilter_ipv4.h`, `linux/netfilter/x_tables.h`, and legacy `linux/netfilter/xt_tcpudp.h`.
- Constants depend on netfilter hook count (`NF_INET_NUMHOOKS`) and interface name size (`IFNAMSIZ`).

**Integration role**
- Defines binary layout consumed by iptables tooling for rule upload/download and counter sync via socket options.
- Connects IPv4-specific rule description (`ipt_*`) with generic x_tables matching/target infrastructure.

**Risks / pitfalls**
- Mixed byte-order semantics are explicit and easy to misuse (addresses in network order; flags/ports in host order).
- ABI-sensitive variable-length structs/offset math (`target_offset`, `next_offset`, trailing flexible arrays) are error-prone.
- Padding/initialization requirement (“zero the padding”) matters for deterministic behavior and kernel validation.
- Inversion/flag masks (`IPT_INV_*`, `IPT_F_*`) must be handled precisely to avoid unintended rule logic.

**Study notes**
- Read this together with `x_tables.h` to understand what is IPv4-specific vs shared firewall core ABI.
- Compare with IPv6 counterpart (`ip6_tables.h`) for protocol-family differences and shared patterns.
- Track how userspace computes/validates entry sizes before issuing `IPT_SO_SET_REPLACE`.

