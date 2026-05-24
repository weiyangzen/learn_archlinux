# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/include/netinet/in.h

Source group: `group-004068-e99c2510b3e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/include/netinet/in.h`

### Purpose
Minimal `netinet/in.h` compatibility header used by the shared `libnm-systemd-shared` code to expose core IPv4/IPv6 networking constants and types without depending on a full libc `netinet/in.h` implementation.

### Important symbols / configuration
- `INET_ADDRSTRLEN 16`
- `INET6_ADDRSTRLEN 46`  
  Standard buffer sizes for textual IPv4/IPv6 addresses.
- `extern const struct in6_addr in6addr_any;`
- `extern const struct in6_addr in6addr_loopback;`  
  External declarations for `::` and `::1`.
- `IN6ADDR_ANY_INIT`
- `IN6ADDR_LOOPBACK_INIT`  
  Static initializer macros for IPv6 any/loopback addresses.
- `typedef uint32_t in_addr_t;`  
  Defines IPv4 address scalar type.

### Dependencies
Direct includes:
- `<linux/in.h>`
- `<linux/in6.h>`
- `<linux/ipv6.h>`
- `<sys/socket.h>`
- `<stddef.h>`, `<stdint.h>`

This indicates reliance on Linux UAPI headers plus socket-family definitions.

### Integration role
Acts as a foundational networking include in the local “basic” portability layer. It standardizes a small, expected subset of netinet symbols used by upstream/shared code paths in NetworkManager’s vendored systemd-style utility layer.

### Risks / caveats
- Potential ABI/API drift vs system libc headers if kernel UAPI or libc behavior differs.
- Redefinition/conflict risk if included alongside platform `netinet/in.h` in mixed include paths.
- Only a subset is defined; code expecting broader POSIX `netinet/in.h` surface may fail.

### Study notes
- Check where `in6addr_any` / `in6addr_loopback` are actually defined in this tree to confirm linkage source.
- Review include-order policy in this portability layer to avoid duplicate symbol/type definitions.
- Compare this shim with target-platform libc header when debugging cross-distro build issues.

