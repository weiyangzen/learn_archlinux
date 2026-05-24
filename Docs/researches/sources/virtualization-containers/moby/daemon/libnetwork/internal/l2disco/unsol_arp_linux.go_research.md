# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/l2disco/unsol_arp_linux.go

Source group: `group-032554-337adc582089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/l2disco/unsol_arp_linux.go`

- **Purpose:** Linux-specific helper for emitting unsolicited IPv4 ARP announcements (gratuitous ARP style) on a given interface to refresh L2 neighbor/ARP caches after endpoint/IP moves.
- **Important symbols/configuration:**  
  - `arpTemplate`: prebuilt ARP request payload with mutable sender/target IP+MAC slots.  
  - `bcastMAC`: `ff:ff:ff:ff:ff:ff` destination for link-layer broadcast.  
  - `UnsolARP{pkt, sd, sa}`: packet bytes, raw AF_PACKET socket FD, and `SockaddrLinklayer` destination metadata.  
  - `NewUnsolARP(...)`: opens `AF_PACKET`/`SOCK_DGRAM|SOCK_CLOEXEC`, fills sender MAC (`pkt[8:14]`), sender IP (`pkt[14:18]`), target IP (`pkt[24:28]`), and configures ARP L2 destination.  
  - `htons`: converts protocol constant to network byte order for `SockaddrLinklayer.Protocol`.
- **Dependencies:** `golang.org/x/sys/unix` for raw socket ops; `slices.Clone`; standard `net`, `context`, `encoding/binary`, `fmt`.
- **Integration role:** Likely used by higher-level libnetwork endpoint lifecycle logic to announce IPv4 ownership changes to peers/switches without waiting for normal traffic.
- **Risks/edge cases:**  
  - Assumes `ip` is IPv4-length bytes when copied into fixed 4-byte fields; malformed/non-`To4()` inputs can produce truncated/invalid ARP payloads.  
  - Requires privileges for raw packet socket creation/send.  
  - `Close` is idempotent via `sd=-1`, but callers must still ensure lifecycle discipline.  
- **Study notes:**  
  - Uses ARP **request** opcode for gratuitous announcement (common pattern).  
  - `SOCK_DGRAM` with `AF_PACKET` sends L2 payload without user-built Ethernet header; kernel uses `SockaddrLinklayer` destination info.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/l2disco/unsol_na_linux.go`

- **Purpose:** Linux-specific helper for unsolicited IPv6 Neighbor Advertisement (NA) emission, equivalent to IPv6 gratuitous announcement for neighbor discovery tables.
- **Important symbols/configuration:**  
  - `naTemplate`: ICMPv6 NA skeleton (`Type=136`, `Override=1` flag set), with mutable target IPv6 and target MAC option fields.  
  - `UnsolNA{pkt, pc, cm}`: packet bytes, `ipv6.PacketConn`, and per-send `ControlMessage`.  
  - `NewUnsolNA(...)`: opens `ip6:ipv6-icmp` packet socket, installs deny-all ICMP filter (`SetAll(true)`), sets control message with `HopLimit=255`, explicit source IP, and interface index.  
  - `Send()`: writes to `ff02::1` (all-nodes link-local multicast) and verifies full write length.  
- **Dependencies:** `golang.org/x/net/ipv6` for ICMPv6/ancillary controls; `github.com/containerd/log` for filter setup error logging; standard `net`, `context`, `fmt`, `slices`.
- **Integration role:** Complements unsolicited ARP path for dual-stack behavior; enables rapid IPv6 neighbor cache convergence when container/interface addressing changes.
- **Risks/edge cases:**  
  - Relies on kernel checksum fill behavior; environment differences could matter.  
  - If `SetICMPFilter` fails, code logs but continues, so socket may still receive traffic unexpectedly.  
  - Assumes `ip` is valid IPv6 length for template offsets (`pkt[8:24]`); invalid input may produce malformed NA.  
  - Requires capability/permissions for raw ICMPv6 send path.  
  - Minor correctness/documentation issue: `Send` comment says “unsolicited ARP message” (copy/paste typo).
- **Study notes:**  
  - `HopLimit=255` is RFC4861 ND hardening against off-link spoofing.  
  - Destination `ff02::1` matches unsolicited NA dissemination semantics on-link.

