# Research: sources/base-system/iproute2/include/uapi/linux/netfilter_ipv6/ip6_tables.h

Source group: `group-003333-7e779cca98c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/linux/netfilter_ipv6/ip6_tables.h`

**Purpose**
Defines the IPv6 iptables UAPI contract between userspace and kernel netfilter/xtables: rule layout, table replace/get payloads, ioctl/`setsockopt`/`getsockopt` control numbers, and compatibility aliases to shared `x_tables` types.

**Important symbols / configuration**
- Type alias bridge to xtables core: `ip6t_match`, `ip6t_target`, `ip6t_entry_match`, `ip6t_entry_target`, `ip6t_counters`, `IP6T_CONTINUE`, `IP6T_RETURN`.
- Rule key struct: `struct ip6t_ip6` with src/dst + masks, iface names/masks, `proto`, `tos`, `flags`, `invflags`.
- Rule container: `struct ip6t_entry` with `target_offset`, `next_offset`, counters, variable payload (`elems[0]`).
- Built-in entry forms: `struct ip6t_standard`, `struct ip6t_error`, init macros `IP6T_STANDARD_INIT`, `IP6T_ERROR_INIT`.
- Control ops: `IP6T_SO_SET_REPLACE`, `IP6T_SO_SET_ADD_COUNTERS`, `IP6T_SO_GET_INFO`, `IP6T_SO_GET_ENTRIES`, revision queries, `IP6T_SO_ORIGINAL_DST`.
- Table exchange structs: `ip6t_getinfo`, `ip6t_replace`, `ip6t_get_entries`.
- Helper: `ip6t_get_target()` computes target pointer from `target_offset`.

**Dependencies**
- Kernel UAPI headers: `linux/types.h`, `linux/if.h`, `linux/netfilter_ipv6.h`, `linux/netfilter/x_tables.h`, plus legacy `xt_tcpudp.h`.
- Netfilter hook sizing/constants via `NF_INET_NUMHOOKS`.
- ABI-level dependence on `xt_*` struct layout and macro semantics.

**Integration role**
- Serves as the IPv6 iptables ABI surface used by tooling/libraries that install/read rulesets.
- Maintains backward compatibility by mapping older `ip6t_*` names onto modern shared xtables primitives.
- Connects per-rule match/target blobs to kernel traversal via offset-based packed entry format.

**Risks / sharp edges**
- Mixed byte-order rules are explicit: addresses in network order, flags in host order, ports in host order; easy source of subtle bugs.
- `struct ip6t_ip6` padding must be zeroed (comment calls this out), otherwise kernel/userspace comparisons can misbehave.
- Offset-driven packed layout (`target_offset`, `next_offset`, flexible arrays) is fragile if size/alignment is wrong.
- `proto` matching has strict IPv6-extension-header caveats; unsupported assumptions can lead to non-matching rules.
- Socket option number space warns about collisions with `linux/in6.h`; extending incorrectly can break ABI.

**Study notes**
- Compare this header side-by-side with IPv4 `ip_tables.h` and generic `x_tables.h` to see what is IPv6-specific vs shared.
- Trace how `ip6t_replace.entries[]` is serialized by userspace and validated in kernel.
- Focus on inversion/flag masks (`IP6T_F_*`, `IP6T_INV_*`) and how they alter match semantics.
- Treat this file as ABI-stable UAPI: field order/types and constant values are compatibility-critical.

