# Research: sources/base-system/glibc/sysdeps/gnu/net/if.h

Source group: `group-002692-6e3541c9b34e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/gnu/net/if.h`

**Purpose**
- GNU libc public header for network-interface query/control types and APIs.
- Defines interface naming/index conventions, ioctl payload structs, flag constants, and name-index conversion/listing functions.

**Important Symbols and Configuration**
- `IF_NAMESIZE` (`16`) and alias `IFNAMSIZ`: fixed interface-name buffer size used across structs/APIs.
- `struct if_nameindex`: `(if_index, if_name)` pair for interface enumeration.
- `__USE_MISC` gate: exposes legacy/Linux-style networking control data (`IFF_*`, `ifreq`, `ifconf`, `ifmap`, `ifaddr`) only when miscellaneous feature set is enabled.
- `enum IFF_*`: interface state/capability bit flags (`IFF_UP`, `IFF_RUNNING`, `IFF_PROMISC`, `IFF_MULTICAST`, etc.).
- `struct ifreq`: central ioctl argument carrier with unions and macro field aliases (`ifr_addr`, `ifr_mtu`, `ifr_flags`, `ifr_ifindex`, etc.).
- `struct ifconf`: buffer/array wrapper for `SIOCGIFCONF`.
- Exported functions:
  - `if_nametoindex(const char*)`
  - `if_indextoname(unsigned int, char[IF_NAMESIZE])`
  - `if_nameindex(void)`
  - `if_freenameindex(struct if_nameindex*)`

**Dependencies**
- Always includes `<features.h>`.
- Under `__USE_MISC`, includes `<sys/types.h>` and `<sys/socket.h>` for socket/address and libc typedefs (`__caddr_t`, `struct sockaddr`).
- Uses libc declaration macros/attributes: `__BEGIN_DECLS`, `__END_DECLS`, `__THROW`, `__attr_access`.

**Integration Role**
- Acts as ABI-facing contract between user space networking tools and libc/kernel ioctl interface conventions.
- Shared foundation for utilities that map interface names/indices and inspect interface configuration.

**Risks / Gotchas**
- Fixed-size name buffers (`16`) can truncate assumptions; callers must honor `IF_NAMESIZE`.
- `ifreq` union reuse is context-sensitive; using wrong member for an ioctl command is a common bug source.
- `__USE_MISC` feature gating means symbol visibility depends on feature-test macro setup at compile time.
- Several fields/macros are historical/legacy (`ifr_metric`, some comments indicate unsupported semantics), so behavior can be platform-specific.
- Structure layout is ABI-critical; any mismatch with expected kernel/ioctl layout breaks interoperability.

**Study Notes**
- Treat this header as an interface-definition layer, not behavior logic.
- To understand runtime behavior, pair with:
  - ioctl constants/usage sites (`SIOCGIF*`, `SIOCSIF*`) in kernel/uapi and libc callers.
  - glibc implementations of `if_nameindex` family for allocation and error semantics.
- Pay attention to macro aliases on `ifreq`/`ifconf`; they define the practical API surface developers use.

