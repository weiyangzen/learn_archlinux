# Research: sources/base-system/glibc/inet/netinet/icmp6.h

Source group: `group-002346-59d9f6189fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/inet/netinet/ether.h`
- **Purpose**: Public glibc header for Ethernet (MAC) text/binary conversion and hostname mapping APIs.
- **Important symbols/config**: `ether_ntoa[_r]`, `ether_aton[_r]`, `ether_ntohost`, `ether_hostton`, `ether_line`; gated by `__USE_MISC`; depends on `struct ether_addr` from `<netinet/if_ether.h>`.
- **Dependencies**: `<features.h>` feature-test macros, `<netinet/if_ether.h>` type definition, C linkage guards `__BEGIN_DECLS/__END_DECLS`.
- **Integration role**: ABI-facing interface used by user-space networking tools/libraries that parse MAC addresses or consult Ethernet-host mappings.
- **Risks**: Non-`_r` functions can be non-thread-safe (static internal storage pattern); mapping APIs may rely on legacy host mapping files/services and can fail or be environment-dependent; only exposed when misc extensions are enabled.
- **Study notes**: Compare behavior/compatibility with POSIX-less, BSD-origin APIs; check implementation for buffer expectations and lookup source for `ether_ntohost`/`ether_hostton`.

### `sources/base-system/glibc/inet/netinet/icmp6.h`
- **Purpose**: Defines ICMPv6 protocol constants, packet structures, Neighbor Discovery/MLD/router-renumbering message layouts, and ICMPv6 filter macros.
- **Important symbols/config**: `struct icmp6_hdr`, `struct icmp6_filter`; message type constants (`ICMP6_ECHO_REQUEST`, `ND_ROUTER_ADVERT`, etc.); filter macros (`ICMP6_FILTER_SETBLOCK`, `...SETPASSALL`); many ND/MLD structs (`nd_neighbor_advert`, `nd_opt_prefix_info`); endian-conditional flag values using `__BYTE_ORDER`.
- **Dependencies**: `<inttypes.h>`, `<string.h>` (`memset` in macros), `<sys/types.h>`, `<netinet/in.h>` (`struct in6_addr`, endian macros via that include chain).
- **Integration role**: Core wire-format contract for raw sockets, ICMPv6 control-plane code, and ND/MLD packet parsing/serialization in userland.
- **Risks**: Endianness-sensitive flag constants can be misused if code assumes host-order vs wire-order incorrectly; macro-based field aliasing can hide layout assumptions; variable-length option tails require strict bounds checks outside this header.
- **Study notes**: Track which fields are network byte order at use sites; verify code handles extension option lengths (`len` units of 8 octets) and ICMPv6 type ranges for filter bit indexing.

### `sources/base-system/glibc/inet/netinet/igmp.h`
- **Purpose**: IGMP (IPv4 multicast control) structure and constants for membership queries/reports and related router/protocol states.
- **Important symbols/config**: `struct igmp`; type constants (`IGMP_MEMBERSHIP_QUERY`, `IGMP_V2_MEMBERSHIP_REPORT`, `IGMP_V2_LEAVE_GROUP`, etc.); timing constants (`IGMP_MAX_HOST_REPORT_DELAY`, `IGMP_TIMER_SCALE`); legacy compatibility aliases; available only under `__USE_MISC`.
- **Dependencies**: `<sys/cdefs.h>`, `<sys/types.h>`, `<netinet/in.h>` (`struct in_addr`), declaration guards.
- **Integration role**: Shared protocol definition used by multicast-aware applications/tools and low-level network utilities interacting with IGMP packets.
- **Risks**: Header includes historical/legacy constants and router state labels that may be misapplied to modern IGMPv3 logic; feature-macro gating can break builds if extensions are not enabled.
- **Study notes**: Confirm consumer code’s IGMP version assumptions; map these constants to current RFC behavior in implementation code.

### `sources/base-system/glibc/inet/netinet/in.h`
- **Purpose**: Primary Internet protocol family header for IPv4/IPv6 addressing, socket address structs, protocol/port constants, multicast request structs, byte-order conversion APIs/macros, and advanced IPv6/GNU extension APIs.
- **Important symbols/config**: `in_addr_t`, `in_port_t`, `struct in_addr`, `struct in6_addr`, `sockaddr_in`, `sockaddr_in6`; protocol enums (`IPPROTO_*`), address class/macros (`IN_CLASS*`, `INADDR_*`), IPv6 classification macros (`IN6_IS_ADDR_*`), byte-order funcs/macros (`htonl`, `ntohl`, etc.), multicast filter structs (`ip_msfilter`, `group_filter`), RFC3542 helpers (`inet6_opt_*`, `inet6_rth_*`), source-filter APIs.
- **Dependencies**: `<features.h>`, `<sys/socket.h>`, `<bits/in.h>`, `<endian.h>`, `<bits/byteswap.h>`, `<bits/uintn-identity.h>`, feature flags (`__USE_MISC`, `__USE_GNU`, `__USE_KERNEL_IPV6_DEFS`, `__OPTIMIZE__`).
- **Integration role**: Foundational ABI header for nearly all AF_INET/AF_INET6 user-space networking code in glibc environments.
- **Risks**: Heavy feature-test and kernel-header interop gating can change visible ABI/types; optimized macro overrides for byte-order functions may affect debugging or macro/function expectations; legacy IPv4 class macros can be misused for modern CIDR logic.
- **Study notes**: Pay attention to compile-time environment (`-D_GNU_SOURCE`, kernel headers included first, optimization level) since it changes declarations and macro behavior materially.

### `sources/base-system/glibc/inet/netinet/ip6.h`
- **Purpose**: IPv6 base header and extension-header wire-format definitions, fragmentation fields, and option-type constants/macros.
- **Important symbols/config**: `struct ip6_hdr`, `ip6_vfc/ip6_flow/ip6_plen/...` aliases; extension structs (`ip6_ext`, `ip6_hbh`, `ip6_dest`, `ip6_rthdr`, `ip6_frag`); option structs (`ip6_opt_*`); option behavior macros (`IP6OPT_TYPE_*`); endian-conditional masks/flags (`IPV6_FLOWINFO_MASK`, `IP6F_MORE_FRAG`, router-alert values).
- **Dependencies**: `<inttypes.h>`, `<netinet/in.h>` (for `struct in6_addr`, endian context).
- **Integration role**: Canonical packet-layout definitions for parsing/building IPv6 and extension headers in low-level networking code.
- **Risks**: Bit masks and fragment flags are endian-conditional and easy to misuse without explicit byte-order handling; `ip6r0_addr[0]` flexible-tail pattern requires strict bounds control by callers.
- **Study notes**: Cross-check use sites for host/network byte-order conversions around `ip6_flow`, fragment offsets, and alert values; validate option-length interpretation (8-octet units) in parsers.

