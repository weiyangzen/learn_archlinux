# Research: sources/base-system/nftables/include/linux/netfilter_ipv4/ip_tables.h

Source group: `group-004172-571aad489160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/include/linux/netfilter_ipv4/ip_tables.h`

### Purpose
Defines the IPv4 iptables userspace/kernel ABI data structures and constants for rule tables, entries, matches, targets, and socket option control paths. This header is largely a compatibility layer over `x_tables` (`xt_*`) primitives.

### Important symbols and configuration
- Type/name aliases to x_tables:
  - `ipt_match`, `ipt_target`, `ipt_table`, `ipt_entry_match`, `ipt_entry_target`, `ipt_counters`, etc. map directly to `xt_*`.
  - `IPT_FUNCTION_MAXNAMELEN`, `IPT_TABLE_MAXNAMELEN`, `IPT_CONTINUE`, `IPT_RETURN`, `IPT_STANDARD_TARGET`, `IPT_ERROR_TARGET` map to XT equivalents.
- Legacy TCP/UDP compatibility mappings:
  - Includes `xt_tcpudp.h`; maps `ipt_tcp`, `ipt_udp` and inversion flags (`IPT_TCP_INV_*`, `IPT_UDP_INV_*`).
- Core packet selector struct:
  - `struct ipt_ip`: src/dst, masks, in/out iface names and masks, `proto`, `flags`, `invflags`.
  - Flag bits: `IPT_F_FRAG`, `IPT_F_GOTO`, `IPT_F_MASK`.
  - Inversion bits: `IPT_INV_VIA_IN`, `IPT_INV_VIA_OUT`, `IPT_INV_SRCIP`, `IPT_INV_DSTIP`, `IPT_INV_FRAG`, `IPT_INV_PROTO`, `IPT_INV_MASK`.
- Rule representation:
  - `struct ipt_entry`: selector (`ip`), cache field (`nfcache`), layout offsets (`target_offset`, `next_offset`), traversal metadata (`comefrom`), counters, variable tail `elems[0]`.
- Userspace control ABI (`setsockopt`/`getsockopt`) numbers:
  - Base `IPT_BASE_CTL = 64`.
  - Set ops: `IPT_SO_SET_REPLACE`, `IPT_SO_SET_ADD_COUNTERS`.
  - Get ops: `IPT_SO_GET_INFO`, `IPT_SO_GET_ENTRIES`, `IPT_SO_GET_REVISION_MATCH`, `IPT_SO_GET_REVISION_TARGET`.
- Table query/replace payloads:
  - `struct ipt_getinfo`, `struct ipt_replace`, `struct ipt_get_entries`.
- Helper:
  - `ipt_get_target(struct ipt_entry *e)` computes target pointer via `target_offset`.

### Dependencies
- `<linux/types.h>`
- `<linux/netfilter_ipv4.h>` for IPv4 hook constants (`NF_INET_NUMHOOKS`)
- `<linux/netfilter/x_tables.h>` for shared xtables ABI/types/macros
- `<linux/netfilter/xt_tcpudp.h>` for legacy TCP/UDP matcher structs/flags
- Uses network-related types/macros (`struct in_addr`, `IFNAMSIZ`) from kernel networking headers transitively.

### Integration role
Sits at the boundary between IPv4 iptables frontends and kernel netfilter internals. It preserves historical `ipt_*` names while delegating behavior/layout expectations to shared xtables infrastructure, enabling backward compatibility with older iptables-oriented code.

### Risks and sharp edges
- ABI/layout sensitivity: `target_offset`/`next_offset` and variable-sized tails require exact packing/alignment discipline.
- Endianness expectations are mixed by design (documented): IPs in network order; flags and ports in host order.
- Inversion/flag masks can be misused if callers fail to validate against `*_MASK`.
- Legacy compatibility macros can hide real underlying `xt_*` types, making debugging/conflict resolution harder.
- `elems[0]`/flexible trailing data usage is error-prone for bounds checking in parser/walker code.

### Study notes
- Read together with `x_tables.h` first; most behavior is defined there and re-exported here.
- Track how `ipt_replace` and `ipt_get_entries` are marshaled in userspace tools to understand ABI guarantees.
- Follow `IPT_MATCH_ITERATE` / `IPT_ENTRY_ITERATE` expansions into xtables iteration macros to understand safe traversal rules.

