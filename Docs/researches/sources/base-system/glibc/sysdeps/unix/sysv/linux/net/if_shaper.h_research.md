# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/net/if_shaper.h

Source group: `group-003125-c4ea4e83ff92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/ethernet.h`

- **Purpose**: User-space Ethernet ABI header for glibc on Linux; defines canonical Ethernet address/header structs plus common EtherType and frame-size constants.
- **Important symbols/configuration**: `struct ether_addr`, `struct ether_header` (both packed), EtherType constants (`ETHERTYPE_IP`, `ETHERTYPE_ARP`, `ETHERTYPE_IPV6`, etc.), size macros (`ETHER_HDR_LEN`, `ETHER_MIN_LEN`, `ETHER_MAX_LEN`), `ETHER_IS_VALID_LEN`.
- **Dependencies**: `<linux/if_ether.h>` provides kernel-aligned constants like `ETH_ALEN`, `ETH_HLEN`, `ETH_FRAME_LEN`; also uses stdint/types and glibc `__BEGIN_DECLS`.
- **Integration role**: Bridge between portable BSD-style networking code and Linux kernel Ethernet constants, keeping userland packet parsing/building consistent.
- **Risks**: Packed structs can trigger unaligned accesses on some architectures; `ether_type` requires explicit byte-order handling by callers; legacy EtherTypes (trailers, PUP/Sprite) are mostly historical.
- **Study notes**: Track where this header is preferred over raw `<linux/if_ether.h>` in glibc-exposed APIs and check any ABI expectations around struct packing.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/if_arp.h`

- **Purpose**: ARP/RARP/InARP interface definitions for Linux user space (packet header layout, hardware IDs, ioctl request structures, flags).
- **Important symbols/configuration**: `struct arphdr`, extensive `ARPHRD_*` hardware type list, `struct arpreq`/`arpreq_old`, ARP flags (`ATF_*`), userspace daemon support (`arpd_request`, `ARPD_*`).
- **Dependencies**: `<sys/socket.h>` for `struct sockaddr`; fixed-width integer headers; glibc C-linkage wrappers.
- **Integration role**: Shared contract for tools and daemons interacting with ARP tables via ioctls and interpreting ARP packet metadata.
- **Risks**: Many legacy/driver-specific `ARPHRD_*` values increase compatibility burden; `arp_dev[16]` imposes interface-name length limits; ioctl structs are ABI-sensitive and hard to evolve.
- **Study notes**: Compare with current netlink-based neighbor APIs to understand which fields are legacy-only vs still practically required.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/if_packet.h`

- **Purpose**: Defines old Linux 2.0-era `SOCK_PACKET` address struct (`sockaddr_pkt`) and explicitly nudges users toward newer `AF_PACKET`.
- **Important symbols/configuration**: `struct sockaddr_pkt` with `spkt_device[14]` and `spkt_protocol`; uses `__attribute_struct_may_alias__`.
- **Dependencies**: `<features.h>`, `<bits/sockaddr.h>` macros for sockaddr common fields.
- **Integration role**: Backward-compat shim in glibc headers for old packet-socket code.
- **Risks**: Deprecated interface, truncated device-name field, and weak future relevance; new code should avoid this path.
- **Study notes**: Mark as compatibility-only and map where repository code still includes it versus modern `<linux/if_packet.h>`/`AF_PACKET` usage.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/if_ppp.h`

- **Purpose**: User-space PPP control header exposing MTU/version constants, state/feature flags, ioctl contracts, and stats request wrappers.
- **Important symbols/configuration**: `PPP_MTU`, `PPP_MAXMRU`, `PPP_VERSION`, many `SC_*` flags, `struct npioctl`, `struct ppp_option_data`, ioctl constants (`PPPIOCGFLAGS`, `PPPIOCSCOMPRESS`, `PPPIOCGNPMODE`, etc.), `SIOCGPPP*`.
- **Dependencies**: `<net/ppp_defs.h>` for PPP types (`NPmode`, stats structs, `ext_accm`, `ppp_idle`), `<net/if.h>`, `<sys/ioctl.h>`.
- **Integration role**: Main user-kernel ABI surface for classic PPP daemons/tools to configure link behavior and compression/debugging state.
- **Risks**: Heavy ioctl ABI coupling; mixed legacy conventions (`ifr_mtu` fallback macro, `__USE_MISC` gating) can cause portability/visibility surprises; stale `PPP_VERSION` string is not a runtime capability indicator.
- **Study notes**: Verify which ioctls remain active in current kernel PPP stack and whether codepaths should migrate to newer abstractions where available.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/if_shaper.h`

- **Purpose**: Definitions for an old Linux traffic shaper network interface configuration API.
- **Important symbols/configuration**: queue/latency/burst constants (`SHAPER_QLEN`, `SHAPER_LATENCY`, `SHAPER_BURST`), command IDs (`SHAPER_SET_*`, `SHAPER_GET_*`), `struct shaperconf` union with name/speed.
- **Dependencies**: `<net/if.h>`, `<sys/ioctl.h>`, integer/type headers; `HZ` used in timing macros.
- **Integration role**: Minimal ioctl-style control contract for shaping device setup.
- **Risks**: Strongly legacy design and hardcoded heuristics tied to old link speeds; `HZ`-dependent constants can vary with kernel config; fixed-size name field.
- **Study notes**: Treat as historical compatibility; compare against modern `tc`/qdisc tooling for current traffic shaping practices.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/if_slip.h`

- **Purpose**: Thin passthrough wrapper to Linux SLIP kernel header.
- **Important symbols/configuration**: No local symbols; directly includes `<linux/if_slip.h>`.
- **Dependencies**: Linux UAPI header content entirely defines behavior.
- **Integration role**: Keeps glibc net include path compatibility while delegating SLIP details to kernel headers.
- **Risks**: Kernel-header drift directly affects user-space exposed constants/types; no glibc normalization layer here.
- **Study notes**: Any semantic investigation must continue in the kernel UAPI header, not this file.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/ppp-comp.h`

- **Purpose**: Direct include bridge for PPP compression definitions.
- **Important symbols/configuration**: All symbols come from `<linux/ppp-comp.h>`.
- **Dependencies**: Linux PPP compression UAPI.
- **Integration role**: Maintains historical include location (`<net/ppp-comp.h>`) for user-space code.
- **Risks**: Same as other passthrough headers: glibc adds no compatibility mediation.
- **Study notes**: Compression option formats and algorithm IDs should be read from the kernel header source.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/ppp_defs.h`

- **Purpose**: Wrapper exposing PPP core definitions while ensuring required base types are in scope first.
- **Important symbols/configuration**: Includes `<bits/types/time_t.h>`, `<asm/types.h>`, then `<linux/ppp_defs.h>`; local header defines no new PPP constants itself.
- **Dependencies**: Architecture-specific `<asm/types.h>` and Linux PPP defs.
- **Integration role**: Type-compatibility glue so PPP structs from kernel headers compile cleanly in glibc user space.
- **Risks**: Dependence on asm type conventions may vary across architectures/toolchains; subtle include-order sensitivity.
- **Study notes**: If PPP type mismatches appear, this include order is a first place to inspect.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/net/route.h`

- **Purpose**: Routing ABI header for legacy ioctl-based route management plus related route flags/messages and IPv6 route message struct.
- **Important symbols/configuration**: `struct rtentry`, `struct in6_rtmsg`, extensive `RTF_*`/`RTCF_*` flags, class macros (`RT_CLASS_*`, `RT_ADDRCLASS`), message IDs (`RTMSG_NEWROUTE`, etc.), word-size conditional padding in `rtentry`.
- **Dependencies**: Socket/types/inet headers, `bits/wordsize.h`; references netlink message constants (`NLMSG_*`) and TOS mask (`IPTOS_TOS_MASK`) via included networking headers.
- **Integration role**: Preserves long-standing user-space route ioctl ABI while exposing kernel-style flag taxonomy used by low-level networking tools.
- **Risks**: Structure padding and pointer fields (`rt_dev`) are ABI-fragile across 32/64-bit boundaries; many flags are legacy or specialized; ioctl route management is superseded in practice by rtnetlink in modern tooling.
- **Study notes**: Distinguish “still needed for compatibility” (`rtentry`) from “modern operational path” (rtnetlink); pay attention to `rt_metric` comment (“+1 for binary compatibility”) as a sign of historical ABI constraints.

