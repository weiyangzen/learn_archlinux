# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netiucv/iucv.h

Source group: `group-003132-b18e6d7338cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/netiucv/iucv.h`

### Purpose
Defines glibc user-space ABI pieces for Linux `netiucv` sockets: the IUCV socket address structure and related socket/control-message constants. It is a thin interface header, not an implementation file.

### Important symbols / configuration
- `struct sockaddr_iucv`
  - Uses `__SOCKADDR_COMMON(siucv_)` for family/length-compatible socket header fields.
  - Fields:
    - `siucv_port` (`unsigned short`) — marked reserved.
    - `siucv_addr` (`unsigned int`) — marked reserved.
    - `siucv_nodeid[8]` — reserved.
    - `siucv_user_id[8]` — guest user ID.
    - `siucv_name[8]` — application name.
- `SOL_IUCV = 277`
  - Socket option level for `setsockopt`/`getsockopt`.
- Socket options at `SOL_IUCV`:
  - `SO_IPRMDATA_MSG = 0x0080` (IPRM_DATA message mode)
  - `SO_MSGLIMIT = 0x1000` (get/set message limit)
  - `SO_MSGSIZE = 0x0800` (query max message size)
- Ancillary/control message type:
  - `SCM_IUCV_TRGCLS = 0x0001`

### Dependencies
- `<features.h>` for glibc feature/ABI macros.
- `<bits/sockaddr.h>` for `__SOCKADDR_COMMON`.
- `__BEGIN_DECLS`/`__END_DECLS` for C++ compatibility.
- GNU extension attribute macro `__attribute_struct_may_alias__` affects aliasing semantics of the sockaddr struct.

### Integration role
- Exposes constants and struct layout needed by applications/libraries interacting with Linux IUCV sockets via standard socket APIs.
- Sits in glibc `sysdeps/.../linux/netiucv`, indicating Linux- and subsystem-specific ABI surface.

### Risks / gotchas
- ABI/layout sensitivity: fixed-size 8-byte identifiers and reserved fields must match kernel expectations exactly.
- “Reserved” fields imply forward-compatibility constraints; user code should avoid assuming semantics beyond documented ones.
- Option values are domain-specific; misuse at wrong socket level/type will fail at runtime.
- `may_alias` indicates potential strict-aliasing edge behavior if code casts aggressively.

### Study notes
- Treat this as a contract header: primary value is constant values + struct wire layout.
- To understand behavior, pair with:
  - kernel `netiucv` docs/UAPI headers,
  - call sites using `setsockopt(..., SOL_IUCV, ...)`,
  - ancillary data handling paths for `SCM_IUCV_TRGCLS`.

