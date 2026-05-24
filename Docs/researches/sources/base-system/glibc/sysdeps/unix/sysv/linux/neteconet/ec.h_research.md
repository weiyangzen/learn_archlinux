# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/neteconet/ec.h

Source group: `group-003129-d5b466718354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/neteconet/ec.h`

### Purpose
Defines GNU libc user-space ABI types and constants for Linux `AF_ECONET` sockets (Acorn Econet), so applications can build socket addresses and interpret Econet event/status messages consistently with kernel expectations.

### Important symbols / configuration
- `struct ec_addr`
  - `station` (`unsigned char`): Econet station number.
  - `net` (`unsigned char`): Econet network number.
- `struct sockaddr_ec`
  - Uses `__SOCKADDR_COMMON(sec_)` from `<bits/sockaddr.h>` for common sockaddr fields (including family + length/padding conventions via glibc macros).
  - Econet-specific fields:
    - `port`, `cb` (control/flag), `type`
    - `addr` (`struct ec_addr`)
    - `cookie` (`unsigned long`) for extra per-message/status data.
  - Marked `__attribute_struct_may_alias__` to avoid strict-aliasing issues when casting among socket address types.
- Message/event type constants:
  - `ECTYPE_PACKET_RECEIVED` = `0`
  - `ECTYPE_TRANSMIT_STATUS` = `0x10`
- Transmit status result constants:
  - `ECTYPE_TRANSMIT_OK` = `1`
  - `..._NOT_LISTENING` = `2`
  - `..._NET_ERROR` = `3`
  - `..._NO_CLOCK` = `4`
  - `..._LINE_JAMMED` = `5`
  - `..._NOT_PRESENT` = `6`

### Dependencies
- `<features.h>`: glibc feature/attribute macros (`__attribute_struct_may_alias__`).
- `<bits/sockaddr.h>`: socket-address layout macros (`__SOCKADDR_COMMON`).
- Depends on Linux kernel Econet socket ABI staying aligned with these layouts/constants.

### Integration role
Acts as the libc-facing contract between applications and Linux kernel networking for `AF_ECONET`. It is a low-level compatibility header used by network code that opens/binds/sends/receives Econet sockets and interprets transmit completion/error statuses.

### Risks / caveats
- ABI sensitivity: field order/types must match kernel ABI exactly; any mismatch can break binary compatibility.
- `cookie` uses `unsigned long`, so size differs by architecture (32/64-bit), which is acceptable only if kernel ABI expects native word size.
- Very niche/legacy protocol (`AF_ECONET`): less test coverage likely, higher risk of unnoticed regressions.
- Strict aliasing and sockaddr casting are subtle; removing aliasing attribute could introduce UB in optimized builds.

### Study notes
- Compare this header with corresponding Linux UAPI Econet definitions to confirm structural parity.
- Track where `sockaddr_ec.type` and `ECTYPE_*` are consumed in send/recv paths to understand event lifecycle.
- Review how `__SOCKADDR_COMMON` expands on each target ABI to validate final struct layout/alignment.

