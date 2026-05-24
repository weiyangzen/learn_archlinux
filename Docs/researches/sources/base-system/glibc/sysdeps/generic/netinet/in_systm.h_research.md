# Research: sources/base-system/glibc/sysdeps/generic/netinet/in_systm.h

Source group: `group-002686-af81d3ac6a87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/generic/netinet/if_ether.h`

- **Purpose**: Defines the canonical Ethernet MAC address length and a packed C struct representation for a 48-bit Ethernet address.
- **Important symbols/configuration**:
  - `ETH_ALEN` = `6` bytes.
  - `struct ether_addr { uint8_t ether_addr_octet[ETH_ALEN]; } __attribute__((__packed__))`.
- **Dependencies**:
  - Includes `<sys/types.h>` and `<stdint.h>` for fixed-width integer types.
- **Integration role**:
  - Low-level networking header used by code that parses/builds Ethernet-layer addresses in a libc-compatible way.
- **Risks/quirks**:
  - `__packed__` can affect alignment and performance on some architectures.
  - Strictly encodes 48-bit Ethernet addressing; not suitable for non-Ethernet L2 addressing schemes.
- **Study notes**:
  - This file is intentionally minimal and ABI-oriented: one constant + one layout-critical struct.

## FILE: `sources/base-system/glibc/sysdeps/generic/netinet/in_systm.h`

- **Purpose**: Provides historical BSD-style “network order” typedefs for protocol code.
- **Important symbols/configuration**:
  - `typedef uint16_t n_short;`
  - `typedef uint32_t n_long;`
  - `typedef uint32_t n_time;`
  - Wrapped in `__BEGIN_DECLS` / `__END_DECLS` for C++ compatibility.
- **Dependencies**:
  - `<sys/types.h>`, `<stdint.h>`.
- **Integration role**:
  - Compatibility layer for older networking APIs/protocol code expecting BSD names.
- **Risks/quirks**:
  - Comments explicitly warn that BSD assumptions about native `short`/`long` sizes do not universally hold; these typedefs are fixed-width aliases, not native-size mirrors.
- **Study notes**:
  - Useful mostly for legacy/protocol-structure readability; modern code often uses explicit `uint*_t` directly.

## FILE: `sources/base-system/glibc/sysdeps/generic/netinet/ip.h`

- **Purpose**: Core IPv4 header definitions, option/tos/dscp macros, and protocol constants used across socket/raw-packet code.
- **Important symbols/configuration**:
  - Structs: `struct timestamp`, `struct iphdr`, and (under `__USE_MISC`) BSD-style `struct ip`, `struct ip_timestamp`.
  - Endianness-sensitive bitfields guarded by `__BYTE_ORDER` with compile-time `#error` fallback.
  - Key constants/macros:
    - Version/size: `IPVERSION`, `IP_MAXPACKET`, `MAX_IPOPTLEN`.
    - ECN/DSCP/class extraction and values (`IPTOS_ECN_*`, `IPTOS_DSCP_*`, `IPTOS_CLASS_*`).
    - Fragment flags/masks (`IP_RF`, `IP_DF`, `IP_MF`, `IP_OFFMASK`).
    - Option parsing (`IPOPT_*`) and timestamp/security option codes.
    - TTL/MSS defaults (`MAXTTL`, `IPDEFTTL`, `IP_MSS`).
- **Dependencies**:
  - `<features.h>`, `<sys/types.h>`, `<netinet/in.h>` (for `in_addr` etc.).
- **Integration role**:
  - Shared ABI header for IPv4 packet layout interpretation and socket option/tos-related constants; foundational for user-space packet tooling and protocol stacks.
- **Risks/quirks**:
  - Bitfield layout is compiler/ABI sensitive; correctness depends on endianness branches.
  - Contains both modern DSCP/ECN and deprecated ToS/precedence macros; misuse can cause policy confusion.
  - Header exposes historical BSD interfaces only when `__USE_MISC` is enabled (feature-test-macro dependent API surface).
- **Study notes**:
  - Distinguish Linux-style `iphdr` vs BSD-style `ip`; both exist for compatibility.
  - Many values are protocol constants from RFCs; understanding macro families helps avoid mixing semantic layers (ECN vs DSCP vs legacy ToS).

## FILE: `sources/base-system/glibc/sysdeps/generic/netinet/tcp.h`

- **Purpose**: Defines TCP header layout, TCP flag bits, option codes, and basic socket-level TCP constants.
- **Important symbols/configuration**:
  - `typedef unsigned int tcp_seq;`
  - `struct tcphdr` with endian-dependent `th_off`/`th_x2` bitfields.
  - Flag macros: `TH_FIN`, `TH_SYN`, `TH_RST`, `TH_PUSH`, `TH_ACK`, `TH_URG`.
  - TCP option constants: `TCPOPT_*`, `TCPOLEN_*`, `TCPOPT_TSTAMP_HDR`.
  - Defaults/limits: `TCP_MSS`, `TCP_MAXWIN`, `TCP_MAX_WINSHIFT`.
  - Socket options/level: `TCP_NODELAY`, `TCP_MAXSEG`, `SOL_TCP`.
- **Dependencies**:
  - `<sys/cdefs.h>` for declaration/feature macros (`__BEGIN_DECLS`/`__END_DECLS`), plus endianness macros from included system headers.
- **Integration role**:
  - Public libc networking header used by raw packet parsing and `setsockopt` TCP tuning in user applications.
- **Risks/quirks**:
  - Endian-conditioned bitfields require careful interpretation when serializing/deserializing manually.
  - `TCP_MSS` here is a historical default constant, not negotiated runtime MSS.
  - Experimental labels on SACK-related option comments are historical wording; do not infer current protocol support from comments alone.
- **Study notes**:
  - Separate wire-format fields (`struct tcphdr`) from socket API constants (`TCP_NODELAY`, `TCP_MAXSEG`) when reasoning about code paths.

