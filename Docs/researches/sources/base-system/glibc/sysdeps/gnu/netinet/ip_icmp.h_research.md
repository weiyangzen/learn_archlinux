# Research: sources/base-system/glibc/sysdeps/gnu/netinet/ip_icmp.h

Source group: `group-002693-7b06c153bca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/gnu/netinet/ip_icmp.h`

**Purpose**
Defines userspace ICMPv4 protocol ABI for glibc consumers: packet header layouts, type/code constants, and legacy BSD-compatible interfaces under feature gating.

**Important symbols / configuration**
- `struct icmphdr`: compact Linux-style ICMP header with `type`, `code`, `checksum`, and `un` union for echo/gateway/frag-MTU fields.
- Core type constants: `ICMP_ECHO`, `ICMP_ECHOREPLY`, `ICMP_DEST_UNREACH`, `ICMP_TIME_EXCEEDED`, etc.
- Subcode constants: unreachable (`ICMP_FRAG_NEEDED`, etc.), redirect, time exceeded, extended echo (`ICMP_EXT_*`).
- `__USE_MISC` gate exposes legacy BSD `struct icmp`, alias macros (`icmp_id`, `icmp_seq`, ...), minimum-length macros (`ICMP_MINLEN`, `ICMP_ADVLEN`), and alternate constant namespace (`ICMP_UNREACH_*`, `ICMP_TIMXCEED_*`).

**Dependencies**
- Always: `<sys/types.h>`, `<stdint.h>`.
- With `__USE_MISC`: `<netinet/in.h>`, `<netinet/ip.h>` for `in_addr`, `struct ip`, IP header-length helpers.

**Integration role**
Serves as libc-facing contract for raw-socket tools (ping/traceroute-like), packet parsers, and code using `setsockopt`/`recvmsg` metadata tied to ICMP interpretation.

**Risks**
- ABI/layout sensitivity: bit/field interpretation depends on exact struct definitions.
- Multiple naming schemes (`ICMP_*` and BSD-style `ICMP_UNREACH_*`) can cause confusion/mixing.
- Length macros require caller-side validation (`ip_hl >= 5` note is explicit).

**Study notes**
- Distinguish modern `struct icmphdr` vs legacy `struct icmp` usage.
- Track feature-test macro behavior (`__USE_MISC`) when reproducing builds.
- Extended echo constants (`42/43`) indicate newer probe semantics not present in very old stacks.

---

## `sources/base-system/glibc/sysdeps/gnu/netinet/tcp.h`

**Purpose**
Primary glibc TCP userspace header: socket option numbers, TCP header struct definitions, connection-state enums, option-kind constants, and telemetry/security/repair structs for `getsockopt`/`setsockopt`.

**Important symbols / configuration**
- Socket options `TCP_NODELAY`..`TCP_TX_DELAY`, including advanced knobs: `TCP_INFO`, `TCP_FASTOPEN*`, `TCP_REPAIR*`, `TCP_ZEROCOPY_RECEIVE`, AO/MD5-related options.
- `struct tcphdr`: union of BSD-style fields (`th_*`) and Linux-style bitfields (`source`, `dest`, `doff`, flags) with endian-conditioned layout.
- State enums: `TCP_ESTABLISHED`..`TCP_CLOSING`, congestion-avoidance states `enum tcp_ca_state`.
- Telemetry: large `struct tcp_info` with RTT, cwnd, pacing, retrans, ECN and newer counters.
- Security/auth: `struct tcp_md5sig`, `tcp_ao_*` family for TCP-AO key management/info.
- Repair/migration support: `tcp_repair_opt`, `tcp_repair_window`, queue enum.
- Feature gating: most protocol structs/options under `__USE_MISC`.

**Dependencies**
- Always: `<features.h>`.
- With `__USE_MISC`: `<sys/types.h>`, `<sys/socket.h>`, `<stdint.h>`.
- Endianness relies on macros from included libc headers (`__BYTE_ORDER`).

**Integration role**
Defines stable userspace/kernel API surface for TCP tuning, diagnostics, failover/repair tooling, hardened routing (MD5/AO), and low-level packet/header manipulation.

**Risks**
- Bitfield/endian portability risk in `struct tcphdr`; direct serialization/parsing must be careful.
- Option-number drift across kernel versions can break runtime assumptions if headers and kernel mismatch.
- `struct tcp_info` grows over time; callers must handle partial struct sizes robustly.
- AO/MD5 structs include reserved bits/fields that must be zeroed correctly.

**Study notes**
- Separate “wire header” concerns (`struct tcphdr`) from “socket API control plane” (`TCP_*` options).
- For compatibility research, map which options require minimum kernel versions (not encoded here).
- Treat comments like “must be 0” in AO structs as strict contract requirements.

---

## `sources/base-system/glibc/sysdeps/gnu/netinet/udp.h`

**Purpose**
Defines UDP userspace ABI: wire header struct and UDP-level socket/encapsulation options.

**Important symbols / configuration**
- `struct udphdr`: union exposing BSD (`uh_*`) and Linux-style (`source/dest/len/check`) field names.
- UDP socket options: `UDP_CORK`, `UDP_ENCAP`, `UDP_NO_CHECK6_TX/RX`, `UDP_SEGMENT` (GSO), `UDP_GRO`.
- Encapsulation mode constants: `UDP_ENCAP_ESPINUDP*`, `UDP_ENCAP_L2TPINUDP`, `UDP_ENCAP_GTP0`, `UDP_ENCAP_GTP1U`.
- `SOL_UDP` level constant (`17`).

**Dependencies**
- `<sys/types.h>`, `<stdint.h>` only; intentionally lightweight.

**Integration role**
Used by datagram apps, tunnel endpoints, and high-throughput networking code needing UDP offload/tunnel socket configuration.

**Risks**
- Offload options (`UDP_SEGMENT`, `UDP_GRO`) are kernel-capability dependent.
- Disabling IPv6 UDP checksums (`UDP_NO_CHECK6_*`) can weaken integrity guarantees and interop.
- Encapsulation constants are protocol-specific; wrong mode selection causes silent packet handling failures.

**Study notes**
- Header is minimal by design; most behavioral semantics are kernel-side.
- Union field aliases make porting easier across BSD/Linux naming conventions.
- `SOL_UDP` and option IDs are key for syscall-level tracing and debugging.

