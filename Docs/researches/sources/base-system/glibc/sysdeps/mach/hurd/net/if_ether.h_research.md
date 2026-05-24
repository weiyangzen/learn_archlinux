# Research: sources/base-system/glibc/sysdeps/mach/hurd/net/if_ether.h

Source group: `group-002801-9b16e786c67b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/hurd/net/ethernet.h`

- **Purpose**: User-space Ethernet API surface for Hurd/glibc, providing legacy BSD-style Ethernet structs/macros (`ether_addr`, `ether_header`, EtherType aliases, frame length helpers).
- **Important symbols/config**:
  - `struct ether_addr` uses `ETH_ALEN` bytes.
  - `struct ether_header` fields: `ether_dhost`, `ether_shost`, `ether_type`.
  - EtherType macros: `ETHERTYPE_IP`, `ETHERTYPE_ARP`, `ETHERTYPE_REVARP`, `ETHERTYPE_TRAIL`.
  - Length helpers: `ETHER_HDR_LEN`, `ETHER_MIN_LEN`, `ETHER_MAX_LEN`, `ETHER_IS_VALID_LEN(foo)`.
  - MTU/min payload aliases: `ETHERMTU`, `ETHERMIN`.
- **Dependencies**:
  - Pulls constants from `<net/if_ether.h>` (`ETH_ALEN`, `ETH_HLEN`, `ETH_ZLEN`, `ETH_FRAME_LEN`, `ETH_DATA_LEN`).
  - Standard type/ABI headers: `<stdint.h>`, `<sys/types.h>`, `<sys/cdefs.h>`.
- **Integration role**:
  - Compatibility shim between BSD-style `net/ethernet.h` callers and Linux-style Ethernet constants in `if_ether.h`.
  - Likely used by packet tools/parsers and low-level networking utilities expecting `struct ether_header`.
- **Risks/quirks**:
  - `ether_type` is raw 16-bit wire value; callers must still handle byte order explicitly.
  - Trailer protocol macros are historical; modern stacks rarely use them but ABI exposure remains.
  - `ETHER_IS_VALID_LEN` validates full frame length bounds only; does not validate semantic payload contents.
- **Study notes**:
  - Compare field/layout compatibility with Linux/BSD libc headers to confirm cross-platform binary assumptions.
  - Track which Hurd components still consume trailer-related constants.

## `sources/base-system/glibc/sysdeps/mach/hurd/net/if_arp.h`

- **Purpose**: ARP/RARP user-space declarations for Hurd/glibc: ARP header metadata, hardware type constants, ARP ioctl request structures, and arpd support struct.
- **Important symbols/config**:
  - ARP opcodes: `ARPOP_REQUEST`, `ARPOP_REPLY`, `ARPOP_RREQUEST`, `ARPOP_RREPLY`.
  - `struct arphdr`: fixed prefix of variable-size ARP packet.
  - Hardware IDs: `ARPHRD_*` set (Ethernet, loopback, tunnel, PPP, etc.).
  - `struct arpreq`: ioctl payload with `arp_pa`, `arp_ha`, `arp_flags`, `arp_netmask`, `arp_dev[16]`.
  - Entry flags: `ATF_*` (`ATF_COM`, `ATF_PERM`, `ATF_PUBL`, etc.).
  - `struct arpd_request` with `MAX_ADDR_LEN`-bounded `ha`.
- **Dependencies**:
  - Socket ABI types from `<sys/socket.h>`, fundamental types from `<sys/types.h>`, `<stdint.h>`.
- **Integration role**:
  - Defines userspace-kernel contract for ARP table management (`ioctl`-style workflows) and optional user-space ARP daemon interactions.
  - Shared constant namespace for tools handling link-layer address resolution.
- **Risks/quirks**:
  - `arp_dev[16]` is fixed-size and potentially tight if interface naming conventions evolve.
  - `MAX_ADDR_LEN` is 7, which is not enough for many modern L2 address formats; this reflects legacy ABI expectations.
  - `struct arphdr` intentionally omits variable tail fields; consumers must parse packed payload carefully.
- **Study notes**:
  - Verify actual Hurd kernel/rpc path honoring `arpreq` and `arpd_request`; these interfaces may be partial legacy exposure.
  - Check whether `ARPHRD_*` list matches Linux UAPI revisions or diverges.

## `sources/base-system/glibc/sysdeps/mach/hurd/net/if_ether.h`

- **Purpose**: Core Ethernet constants and `struct ethhdr` for Hurd/glibc, mirroring Linux/BSD low-level link-layer definitions.
- **Important symbols/config**:
  - Frame geometry constants: `ETH_ALEN`, `ETH_HLEN`, `ETH_ZLEN`, `ETH_DATA_LEN`, `ETH_FRAME_LEN`.
  - Protocol IDs: `ETH_P_IP`, `ETH_P_ARP`, `ETH_P_IPV6`, plus legacy/vendor/non-DIX IDs (`ETH_P_DEC*`, `ETH_P_802_3`, `ETH_P_ALL`, etc.).
  - `struct ethhdr` layout: destination/source MAC + protocol field.
- **Dependencies**:
  - Self-contained header (no includes), relying on basic C types and inclusion order in consumers.
- **Integration role**:
  - Foundational constant provider for other headers (`net/ethernet.h`) and packet-processing code.
  - Supplies protocol discriminators used by socket filters, raw frame decoders, and network tooling.
- **Risks/quirks**:
  - Some protocol IDs are historical/internal placeholders; misuse can cause ambiguous interpretation in mixed codebases.
  - `h_proto` byte order handling remains caller responsibility.
- **Study notes**:
  - Map this symbol set against Linux kernel `if_ether.h` for exact compatibility guarantees in Hurd userland.
  - Note overlap and naming differences vs `ETHERTYPE_*` aliases in `net/ethernet.h`.

## `sources/base-system/glibc/sysdeps/mach/hurd/net/route.h`

- **Purpose**: Route-related userspace definitions for Hurd/glibc, including route request struct (`ifrtreq_t`), route flags, route classes, and route message constants.
- **Important symbols/config**:
  - `ifrtreq_t`: interface name + IPv4 dest/mask/gateway + route tuning fields (`mtu`, `window`, `irtt`, `tos`, `class`).
  - Route flags: classic (`RTF_UP`, `RTF_GATEWAY`, `RTF_HOST`) and extended (`RTF_POLICY`, `RTF_LOCAL`, `RTF_BROADCAST`, `RTF_NAT`, etc.).
  - Class helpers/macros: `RTF_ADDRCLASSMASK`, `RT_ADDRCLASS(flags)`, `RT_LOCALADDR(flags)`, class IDs (`RT_CLASS_MAIN`, `RT_CLASS_LOCAL`).
  - Message constants: `RTMSG_NEWROUTE`, `RTMSG_DELROUTE`, etc., plus `RTMSG_ACK`/`RTMSG_OVERRUN` aliases.
  - `_IOT_ifrtreq` macro hints RPC/typed-marshalling integration.
- **Dependencies**:
  - Includes `<features.h>`, socket/type headers, `<netinet/in.h>`, `<net/if.h>`.
  - References macros/types not defined locally (`IPTOS_TOS_MASK`, `NLMSG_*`, `uint32_t`, `_IOT/_IOTS`) via transitive includes/environment.
- **Integration role**:
  - ABI layer for route manipulation and notification semantics in userland networking stack.
  - Bridges ioctl-like route management and netlink-style message naming expectations.
- **Risks/quirks**:
  - Heavy reliance on transitive includes can create fragile compile behavior if include order changes.
  - Mixed IPv4-centric struct with IPv6-related flags indicates partial/legacy convergence rather than cleanly separated APIs.
  - Large flag namespace with overlapping historical semantics increases risk of incorrect flag composition.
- **Study notes**:
  - Confirm where `ifrtreq_t` is actually consumed in Hurd (ioctl path vs RPC wrappers).
  - Audit transitive macro dependencies to identify minimum include set for standalone use.

