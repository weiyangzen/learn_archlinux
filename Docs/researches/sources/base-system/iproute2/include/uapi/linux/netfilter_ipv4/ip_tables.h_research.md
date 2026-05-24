# Research: sources/base-system/iproute2/include/uapi/linux/netfilter_ipv4/ip_tables.h

Source group: `group-003332-2ade2e74fd0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/linux/netfilter_ipv4/ip_tables.h`

### Purpose
UAPI header defining the IPv4 iptables userspace-kernel ABI for rule representation and table management via socket options. It provides struct layouts, constants, and compatibility aliases used by legacy `ipt_*` naming on top of `x_tables` (`xt_*`) infrastructure.

### Important Symbols / Configuration
- Type/name compatibility aliases:
  - `ipt_match`, `ipt_target`, `ipt_entry_match`, `ipt_entry_target`, `ipt_counters`, etc. mapped to `xt_*`.
  - Size/name limits: `IPT_FUNCTION_MAXNAMELEN`, `IPT_TABLE_MAXNAMELEN`.
- Iteration macros:
  - `IPT_MATCH_ITERATE(...)`, `IPT_ENTRY_ITERATE(...)` wrap `XT_*` iterators with `struct ipt_entry`.
- Core rule structs:
  - `struct ipt_ip`: L3/iface/protocol match key with flags and inversion flags.
  - `struct ipt_entry`: one rule record, includes offsets (`target_offset`, `next_offset`), counters, and variable payload (`elems[]` for matches + target).
  - `struct ipt_icmp`: ICMP type/code match tuple.
- Table control structs:
  - `struct ipt_getinfo`, `struct ipt_replace`, `struct ipt_get_entries`.
- Sockopt command IDs:
  - Set path: `IPT_SO_SET_REPLACE`, `IPT_SO_SET_ADD_COUNTERS`.
  - Get path: `IPT_SO_GET_INFO`, `IPT_SO_GET_ENTRIES`, revision queries.
- Flags:
  - Rule flags: `IPT_F_FRAG`, `IPT_F_GOTO`.
  - Inversion flags: `IPT_INV_*`, `IPT_ICMP_INV`.
- Helper:
  - `ipt_get_target(struct ipt_entry *e)` computes target pointer via `target_offset`.

### Dependencies
- Linux UAPI and netfilter headers:
  - `<linux/types.h>`, `<linux/if.h>`, `<linux/netfilter_ipv4.h>`, `<linux/netfilter/x_tables.h>`, `<linux/netfilter/xt_tcpudp.h>`.
- Uses constants/types from xtables and netfilter hook model (`NF_INET_NUMHOOKS`, `XT_*` verdicts/flags/counters).

### Integration Role
Acts as the ABI contract consumed by userspace tooling (historically `iptables`-style clients) and kernel netfilter code for IPv4 table inspection/replacement and rule serialization. In this repo context (`iproute2` sources), it is a mirrored kernel UAPI definition enabling compatible builds and header-level integration.

### Risks / Pitfalls
- ABI sensitivity:
  - Struct packing/layout, offsets, and flexible array usage are strict; mismatch breaks kernel/userspace interoperability.
- Endianness/byte-order rules are mixed by field (documented at top): IPs in network order, ports in host order, flags in host order.
- Bounds/flag handling:
  - `target_offset`/`next_offset` corruption can cause invalid traversal.
  - Inversion/flag masks (`IPT_F_MASK`, `IPT_INV_MASK`) must be respected.
- Legacy compatibility:
  - Old `ipt_*` aliases may obscure that canonical behavior now lives in `xt_*` types and semantics.

### Study Notes
- Focus first on `struct ipt_entry` memory layout and how matches/target are concatenated.
- Trace sockopt lifecycle: GET_INFO/GET_ENTRIES for read path, SET_REPLACE for transactional update.
- Compare `ipt_*` aliases with corresponding `xt_*` definitions to understand what is pure compatibility vs IPv4-specific behavior.
- Note historical comments: this is legacy-compatible interface surface, not a modern nftables-native API.

