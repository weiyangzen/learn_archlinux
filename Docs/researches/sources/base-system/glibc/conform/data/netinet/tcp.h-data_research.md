# Research: sources/base-system/glibc/conform/data/netinet/tcp.h-data

Source group: `group-002266-328bdaec27d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/conform/data/netinet/in.h-data`

- **Purpose**: Declarative conformance spec for `netinet/in.h` in glibc’s conformance suite. It defines what API surface must be visible in this feature-profile branch.
- **Configuration gate**: Active only when **none** of `ISO`, `ISO99`, `ISO11`, `ISO23`, `POSIX`, `XPG4` are defined. This indicates a non-strict / broader namespace expectation.
- **Important symbols**:
  - Required types: `in_port_t`, `in_addr_t`, `sa_family_t`, `struct in_addr`, `struct sockaddr_in`, `struct in6_addr`, `struct sockaddr_in6`, `struct ipv6_mreq`.
  - Required struct members (IPv4 + IPv6 socket address layouts).
  - Required globals/macros: `in6addr_any`, `IN6ADDR_ANY_INIT`, `in6addr_loopback`, `IN6ADDR_LOOPBACK_INIT`.
  - Required protocol/address macros: `IPPROTO_*`, `INADDR_*`, `IPV6_*`, `IN6_IS_ADDR_*`.
  - Required constants/functions: `INET_ADDRSTRLEN == 16`, `INET6_ADDRSTRLEN == 46`, `htonl/htons/ntohl/ntohs`.
- **Dependencies**:
  - Explicitly allows inclusion of `inttypes.h` and `sys/socket.h`.
  - Relies on fixed-width integer types (`uint8_t`, `uint16_t`, `uint32_t`) and socket-family types.
- **Integration role**: Acts as an assertion file consumed by conformance tests to verify header exports, member names, and macro availability for this macro configuration.
- **Risks**:
  - Feature-test macro drift can expose/hide symbols unexpectedly.
  - Struct/member or macro renames in headers would break conformance checks quickly.
  - Constant/value assumptions are partially presence-based here; semantic correctness still needs runtime/functional tests.
- **Study notes**:
  - Treat this as an API contract, not implementation.
  - Cross-check with glibc `netinet/in.h` conditional blocks when investigating failures.
  - Pay attention to the `allow` wildcard namespace rules (`IN_*`, `IP_*`, `SOCK_*`, etc.), which intentionally permit extra symbols.

### FILE: `sources/base-system/glibc/conform/data/netinet/tcp.h-data`

- **Purpose**: Minimal conformance spec for `netinet/tcp.h` under newer POSIX/XOPEN profiles.
- **Configuration gate**: Active when any of `XOPEN2K`, `POSIX2008`, `POSIX2024`, `XOPEN2K8`, `XOPEN2K24` is defined.
- **Important symbols**:
  - Requires `TCP_NODELAY`.
  - Allows additional `TCP_*` macros.
- **Dependencies**: Implicit dependency on `netinet/tcp.h` feature-test macro handling for standard profiles.
- **Integration role**: Ensures at least the core portable TCP option macro is visible in modern standards modes while allowing implementation extensions.
- **Risks**:
  - If feature gating in headers changes, `TCP_NODELAY` visibility may regress for one profile.
  - Broad `allow TCP_*` can hide accidental extra exports, so it is permissive by design.
- **Study notes**:
  - This file is intentionally small; it validates availability, not option semantics.
  - For behavior issues, pair with runtime socket option tests (`setsockopt`/`getsockopt`) outside conformance-data checks.

