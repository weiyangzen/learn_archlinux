# Research: sources/base-system/glibc/sysdeps/unix/bsd/bits/sockaddr.h

Source group: `group-003049-aa4728cd322a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/bsd/bits/sockaddr.h`

### Purpose
Defines BSD-specific common socket-address layout primitives used by glibc socket structs (`sockaddr`, `sockaddr_in`, `sockaddr_un`, etc.), especially the shared leading fields and fixed sizing constants.

### Important Symbols / Configuration
- `typedef unsigned char sa_family_t;`
  - BSD variant uses 1-byte family type here (not the wider type seen on some other platforms).
- `__SOCKADDR_COMMON(sa_prefix)`
  - Macro to inject common prefix fields:
  - `sa_prefix##len` (length byte)
  - `sa_prefix##family` (address family)
- `__SOCKADDR_COMMON_SIZE`
  - Defined as `2 * sizeof(unsigned char)`; encodes the common prefix size.
- `_HAVE_SA_LEN`
  - Set to `1`, signaling this ABI includes `sa_len`.
- `_SS_SIZE`
  - `128`, canonical size for `struct sockaddr_storage`.

### Dependencies
- Intended include path: via `<sys/socket.h>` only (explicitly warned not to include directly).
- Relies on BSD socket ABI expectations in adjacent sysdeps headers/struct definitions.
- Guarded by `_BITS_SOCKADDR_H`.

### Integration Role
This header is a low-level ABI contract point used by higher socket headers and structure declarations. The macroized common prefix helps keep multiple sockaddr-family structs layout-consistent with BSD kernel/userspace conventions.

### Risks
- ABI sensitivity: changing type widths or prefix order would break binary compatibility.
- Portability trap: code assuming non-BSD `sa_family_t` width or no `sa_len` can misbehave.
- Macro coupling: downstream structs depend on exact `__SOCKADDR_COMMON` expansion.

### Study Notes
- This is a `bits/` internal header: treat as implementation detail, not public API entry point.
- Key BSD distinction to remember: explicit `sa_len` field presence (`_HAVE_SA_LEN=1`) and 1-byte `sa_family_t`.
- `_SS_SIZE=128` is a foundational constant for generic socket address storage sizing.

