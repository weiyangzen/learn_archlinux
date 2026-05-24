# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netrose/rose.h

Source group: `group-003135-46e6645bfa69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/netrose/rose.h`

### Purpose
Defines the userspace ABI surface for Linux ROSE (packet radio) sockets in glibc: protocol/socket constants, ioctl request numbers, cause codes, and wire-facing address/route/facility structs used with AF_ROSE-style operations.

### Important symbols and configuration
- Socket/protocol level:
  - `SOL_ROSE = 260`
- Protocol limits:
  - `ROSE_MTU = 251`
  - `ROSE_MAX_DIGIS = 6`
- Socket option IDs:
  - `ROSE_DEFER`, `ROSE_T1`, `ROSE_T2`, `ROSE_T3`, `ROSE_IDLE`, `ROSE_QBITINCL`, `ROSE_HOLDBACK`
- ROSE ioctl commands (`SIOCPROTOPRIVATE`-relative):
  - `SIOCRSGCAUSE`, `SIOCRSSCAUSE`, `SIOCRSL2CALL`, `SIOCRSSL2CALL` (alias value), `SIOCRSACCEPT`, `SIOCRSCLRRT`, `SIOCRSGL2CALL`, `SIOCRSGFACILITIES`
- Cause codes for disconnect/failure reporting:
  - e.g. `ROSE_NUMBER_BUSY`, `ROSE_NETWORK_CONGESTION`, `ROSE_ACCESS_BARRED`, etc.
- Core data types:
  - `rose_address` (5-byte ROSE address)
  - `sockaddr_rose`, `full_sockaddr_rose`
  - `rose_route_struct`, `rose_cause_struct`, `rose_facilities_struct`

### Dependencies
- `#include <sys/socket.h>` for `sa_family_t` and socket ABI basics.
- `#include <netax25/ax25.h>` for `ax25_address` and `AX25_MAX_DIGIS`.
- Tightly coupled to Linux kernel ROSE/AX.25 definitions (comment notes origin from historical `<linux/rose.h>`).

### Integration role
- Acts as a compatibility header in glibc sysdeps for Linux, enabling C programs to compile against ROSE socket/ioctl APIs without pulling kernel headers directly.
- Bridges ROSE addressing with AX.25 callsigns/digipeater metadata in shared structs used by socket/ioctl interfaces.

### Risks / gotchas
- Legacy provenance (“copied from 2.1.93”) suggests aging API; behavior may be niche or under-tested in modern systems.
- ABI sensitivity: struct layout/padding (`int` vs `unsigned int`, fixed-size arrays, `device[16]`) must match kernel expectations.
- `sockaddr_rose` contains a single `srose_digi` field, while `full_sockaddr_rose` supports `srose_digis[ROSE_MAX_DIGIS]`; choosing the wrong struct can truncate route/digi info.
- Ioctl aliasing (`SIOCRSL2CALL` and `SIOCRSSL2CALL` same numeric value) can confuse tooling/readability.
- Endianness/packing assumptions around small integral fields (`unsigned char`, `unsigned short`) matter for binary interfaces.

### Study notes
- Read alongside `netax25/ax25.h` first; many semantics come from AX.25 types/constants.
- Treat this as ABI contract documentation rather than protocol tutorial; protocol behavior likely lives in kernel docs/source.
- For consumers, validate struct sizes and field expectations against running kernel headers when debugging ioctl/socket interop.

