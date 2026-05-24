# Research: sources/base-system/nftables/include/linux/netfilter_ipv6/ip6_tables.h

Source group: `group-004173-34ddf04c0ba9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/nftables/include/linux/netfilter_ipv6/ip6_tables.h](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/include/linux/netfilter_ipv6/ip6_tables.h)

**Purpose**
Defines the legacy IPv6 iptables kernel/userspace ABI: rule layout, table replacement/get APIs (`setsockopt`/`getsockopt` option numbers), and compatibility aliases to x_tables (`xt_*`).

**Important symbols / configuration**
- Type/alias bridge to x_tables: `ip6t_match`, `ip6t_target`, `ip6t_entry_match`, `ip6t_counters`, `IP6T_CONTINUE`, `IP6T_RETURN`.
- Core match key: `struct ip6t_ip6` (src/dst + masks, iface names/masks, proto, tos, `flags`, `invflags`).
- Rule container: `struct ip6t_entry` with `target_offset`, `next_offset`, `counters`, variable-length `elems[0]`.
- Built-in entry wrappers: `struct ip6t_standard`, `struct ip6t_error`; init macros `IP6T_ENTRY_INIT`, `IP6T_STANDARD_INIT`, `IP6T_ERROR_INIT`.
- Flag domains:
  - rule flags: `IP6T_F_PROTO`, `IP6T_F_TOS`, `IP6T_F_GOTO`.
  - inversion flags: `IP6T_INV_*` and `IP6T_INV_MASK`.
- Socket option ABI constants: `IP6T_SO_SET_*`, `IP6T_SO_GET_*` starting at `IP6T_BASE_CTL=64`.
- Userspace exchange structs: `ip6t_getinfo`, `ip6t_replace`, `ip6t_get_entries`.
- Helper accessor: `ip6t_get_target()` pointer arithmetic by `target_offset`.

**Dependencies**
- `linux/types.h`
- `linux/netfilter_ipv6.h` (`NF_INET_NUMHOOKS`, hook model)
- `linux/netfilter/x_tables.h` (shared xtables target/match/counter primitives)
- `linux/netfilter/xt_tcpudp.h` (pre-1.4 compatibility aliases for TCP/UDP match structs/flags)

**Integration role**
Acts as a compatibility-facing contract between:
- kernel netfilter IPv6 table implementation and
- iptables-style userspace tooling expecting `ip6t_*` ABI names/layout.
It reuses generic xtables internals while preserving historical IPv6 iptables interfaces.

**Risks / sharp edges**
- ABI/layout sensitivity: `target_offset`/`next_offset` and trailing zero-length arrays require strict size/alignment correctness.
- Byte-order caveats are mixed by field (addresses network order; ports/flags host order); easy source of subtle bugs.
- Flag gating: protocol comparison only valid when `IP6T_F_PROTO` is set.
- IPv6 extension-header semantics are non-obvious (commented constraints on `proto` values); easy mismatch vs user expectations.
- Legacy zero-length arrays (`elems[0]`, `entries[0]`) rely on compiler conventions.

**Study notes**
- Read this together with `x_tables.h` to understand which pieces are true wrappers vs IPv6-specific.
- Track `ip6t_replace`/`ip6t_get_entries` as the primary table snapshot/update ABI.
- For rule parsing/serialization work, treat this header as ABI spec first, not just C declarations.

