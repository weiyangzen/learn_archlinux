# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netpacket/packet.h

Source group: `group-003133-6f94a86a3b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/netpacket/packet.h`

### Purpose
Defines GNU libc-visible ABI types and constants for Linux `AF_PACKET` sockets (link-layer packet interface). It provides userspace structures/macros needed to bind, classify, and configure raw packet sockets.

### Important Symbols / Configuration Surface
- `struct sockaddr_ll`
  - Link-layer socket address used with packet sockets.
  - Key fields: `sll_family`, `sll_protocol`, `sll_ifindex`, hardware metadata (`sll_hatype`, `sll_pkttype`, `sll_halen`, `sll_addr[8]`).
- Packet type macros (`PACKET_HOST`, `PACKET_BROADCAST`, `PACKET_MULTICAST`, `PACKET_OTHERHOST`, `PACKET_OUTGOING`, `PACKET_LOOPBACK`, `PACKET_FASTROUTE`)
  - Classify receive/transmit packet context.
- Packet socket option macros (`PACKET_ADD_MEMBERSHIP` … `PACKET_VNET_HDR_SZ`)
  - Option IDs used with `setsockopt`/`getsockopt` on packet sockets.
  - Covers membership, ring buffers (`PACKET_RX_RING`, `PACKET_TX_RING`), timestamping, fanout, qdisc bypass, output filtering, etc.
- `struct packet_mreq`
  - Membership request payload for packet-socket multicast/promiscuous controls.
  - Membership type macros: `PACKET_MR_MULTICAST`, `PACKET_MR_PROMISC`, `PACKET_MR_ALLMULTI`, `PACKET_MR_UNICAST`.

### Dependencies
- Implicitly depends on Linux packet socket subsystem (`AF_PACKET`) and socket APIs.
- This header itself is self-contained (no includes in snippet), but practical use requires socket headers/types elsewhere (`socket`, protocol constants, interfaces).

### Integration Role
- Acts as libc’s Linux sysdeps interface layer for packet-socket UAPI constants/struct layout.
- Critical for ABI compatibility: applications compiling against glibc expect these numeric constants and struct field layouts to match kernel expectations.

### Risks / Fragility
- ABI/layout sensitivity: changing field types/order/sizes would break userspace/kernel interoperability.
- Constant drift risk if kernel UAPI evolves and libc copy is not kept aligned.
- Some option macros are advanced/feature-specific; runtime kernel support may vary even if compile-time constants exist.

### Study Notes
- Treat this as a UAPI mirror, not business logic.
- When auditing packet-socket behavior, cross-check:
  1. constant values here,
  2. kernel support at runtime,
  3. consumers’ assumptions about `sockaddr_ll` and `packet_mreq` sizing/alignment.

